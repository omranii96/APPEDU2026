// Automate des guides @visitedjerba, chez Cloudflare (offre gratuite) : un passage toutes les 20 secondes, jour et nuit (moins souvent si le quota monte), et un reveil toutes les 2 minutes en secours, sans IA.
// Secret : JETON_META. Variable : ACTIF ("oui" pour envoyer, sinon simulation). Page d'accueil : etat, sans rien de personnel.
import { DurableObject } from "cloudflare:workers";
import { passage } from "./passage.mjs";
import { essai } from "./essai.mjs";
const DONNEES = "https://raw.githubusercontent.com/omranii96/APPEDU2026/claude/optimistic-goodall-tpvlyd/instagram/automate/donnees.json";
export class Automate extends DurableObject {
  async alarm() { let d = 120e3; try { d = await this.tour() || d; } finally { await this.ctx.storage.setAlarm(Date.now() + d); } }
  async reveil() { if (!await this.ctx.storage.getAlarm()) await this.ctx.storage.setAlarm(Date.now()); }
  /** Rend l'attente avant le passage suivant. */
  async tour() {
    if (this.occupe) return; this.occupe = true;
    const S = this.ctx.storage, maintenant = Date.now(), etat = (await S.get("etat")) || { total: {}, journal: [] };
    try {
      if ((etat.attendre || 0) > maintenant) return etat.attendre - maintenant + 1e3;
      if (!this.env.JETON_META) { etat.erreur = "clé Meta absente"; return; }
      if (this.env.JETON_ESSAI && !etat.essai) { etat.essayee = maintenant; etat.essai = await essai({ ancien: this.env.JETON_META, nouveau: this.env.JETON_ESSAI, appel: (u, o) => fetch(u, o) }); return 5e3; }
      if (!this.donnees || maintenant - this.lues > 600e3) { const r = await fetch(DONNEES); if (r.ok) { this.donnees = await r.json(); this.lues = maintenant; await S.put("donnees", this.donnees); } else this.donnees ||= await S.get("donnees"); }
      if (!this.donnees) { etat.erreur = "guides illisibles"; return; }
      try { if (this.env.DB) { this.liens = Object.fromEntries((await this.env.DB.prepare("SELECT publication, guide FROM publications").all()).results.map(r => [r.publication, r.guide])); await S.put("liens", this.liens); etat.d1 = Object.keys(this.liens).length; } }
      catch { etat.d1 = "illisible, dernière liste connue"; }
      const memoire = { lit: k => S.get(k), ecrit: (k, v) => S.put(k, v), oublie: k => S.delete(k) };
      const r = await passage({ jeton: this.env.JETON_META, donnees: this.donnees, memoire, associations: this.liens || await S.get("liens") || {}, appel: (u, o) => fetch(u, o), actif: this.env.ACTIF === "oui", mesurer: maintenant - (etat.mesure || 0) > 300e3 });
      if (maintenant - (etat.mesure || 0) > 300e3) { etat.mesure = maintenant; etat.jauge = 0; }   // le vrai compteur est relu toutes les 5 minutes
      etat.erreur = r.erreur; etat.attendre = r.limite ? maintenant + 900e3 : r.ralentir ? maintenant + 600e3 : 0; etat.jauge = Math.max(r.jauge, etat.jauge || 0); etat.appels = r.appels;
      etat.compte ||= { depuis: new Date(maintenant).toISOString() }; for (const k in r.compte) etat.compte[k] = (etat.compte[k] || 0) + r.compte[k];
      for (const l of r.journal) { const k = l.split(" ").slice(0, 2).join(" "); etat.total[k] = (etat.total[k] || 0) + 1; }
      etat.journal = [...r.journal.map(l => new Date(maintenant).toISOString().slice(0, 16) + " " + l), ...etat.journal].slice(0, 30);
      etat.cadence = etat.jauge < 30 ? 20 : etat.jauge < 45 ? 60 : 120; return etat.attendre ? etat.attendre - maintenant + 1e3 : etat.cadence * 1e3;
    } catch (x) { etat.erreur = "panne " + x.name; }
    finally {
      etat.dernier = new Date(maintenant).toISOString(); await S.put("etat", etat); this.occupe = false;
      if (maintenant - (etat.menage || 0) > 864e5) { etat.menage = maintenant; await S.put("etat", etat); for (const [k, v] of await S.list({ prefix: "fait:", limit: 5000 })) if (maintenant - v > 10 * 864e5) await S.delete(k); }
    }
  }
  async lire() { return (await this.ctx.storage.get("etat")) || {}; }
}
const objet = env => env.AUTOMATE.get(env.AUTOMATE.idFromName("visitedjerba"));
export default {
  async scheduled(_, env) { await objet(env).reveil(); },
  async fetch(_, env) { return Response.json({ actif: env.ACTIF === "oui", ...(await objet(env).lire()) }); },
};
