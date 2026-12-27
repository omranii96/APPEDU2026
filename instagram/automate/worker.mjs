// Automate des guides @visitedjerba, chez Cloudflare (offre gratuite) : un passage toutes les 2 minutes, jour et nuit, sans IA.
// Secret : JETON_META. Variable : ACTIF ("oui" pour envoyer, sinon simulation). Page d'accueil : etat, sans rien de personnel.
import { DurableObject } from "cloudflare:workers";
import { passage } from "./passage.mjs";
const DONNEES = "https://raw.githubusercontent.com/omranii96/APPEDU2026/claude/optimistic-goodall-tpvlyd/instagram/automate/donnees.json";
export class Automate extends DurableObject {
  async tour() {
    if (this.occupe) return; this.occupe = true;
    const S = this.ctx.storage, maintenant = Date.now(), etat = (await S.get("etat")) || { total: {}, journal: [] };
    try {
      if ((etat.attendre || 0) > maintenant) return;
      if (!this.env.JETON_META) { etat.erreur = "clé Meta absente"; return; }
      if (!this.donnees || maintenant - this.lues > 600e3) { const r = await fetch(DONNEES); if (r.ok) { this.donnees = await r.json(); this.lues = maintenant; await S.put("donnees", this.donnees); } else this.donnees ||= await S.get("donnees"); }
      if (!this.donnees) { etat.erreur = "guides illisibles"; return; }
      const memoire = { lit: k => S.get(k), ecrit: (k, v) => S.put(k, v), oublie: k => S.delete(k) };
      const r = await passage({ jeton: this.env.JETON_META, donnees: this.donnees, memoire, appel: (u, o) => fetch(u, o), actif: this.env.ACTIF === "oui" });
      etat.erreur = r.erreur; etat.attendre = r.limite ? maintenant + 900e3 : r.ralentir ? maintenant + 600e3 : 0; etat.jauge = r.jauge; etat.appels = r.appels;
      for (const l of r.journal) { const k = l.split(" ").slice(0, 2).join(" "); etat.total[k] = (etat.total[k] || 0) + 1; }
      etat.journal = [...r.journal.map(l => new Date(maintenant).toISOString().slice(0, 16) + " " + l), ...etat.journal].slice(0, 30);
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
  async scheduled(_, env) { await objet(env).tour(); },
  async fetch(_, env) { return Response.json({ actif: env.ACTIF === "oui", ...(await objet(env).lire()) }); },
};
