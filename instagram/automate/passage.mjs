// Un passage : lit les commentaires et les messages, envoie les guides demandes. Jamais a une personne qu'Instagram dit non abonnee.
// memoire : { lit(k), ecrit(k, v), oublie(k) } ; appel : fetch ; rien de personnel n'est affiche ni garde (identifiants de messages seulement).
import * as R from "./regles.mjs";
const API = "https://graph.facebook.com/v26.0", H = 3600e3;
export const JAUGE_MAX = 60;   // % du quota horaire de l'application : au-dela, plus d'envoi ici, le reste est garde pour les publications (meme quota)
export const PLAFOND_APPELS = 40;   // offre gratuite : 50 appels par passage
export const RESERVE = 14;   // appels gardes aux commentaires quand une foule ecrit en message
export const DOUBLON = 5 * 60e3;   // meme personne, meme mot, dans les 5 minutes : une seule reponse. Ensuite, chaque nouveau commentaire a la sienne
class Arret extends Error {} class Refuse extends Error { constructor(c) { super(`code ${c}`); this.code = c; } } class Incertain extends Error {} class Plein extends Error {}
const LIMITE = c => [4, 17, 32, 190, 341, 368, 613].includes(c) || (c >= 80000 && c < 80100);
const quand = s => Date.parse(s.replace(/\+0000$/, "Z")), choix = (L, id) => L[[...id].reduce((n, c) => (n * 31 + c.charCodeAt(0)) >>> 0, 7) % L.length];
export async function passage({ jeton, donnees, memoire, appel, actif, associations = {}, mesurer = false, maintenant = Date.now() }) {
  let appels = 0, jauge = 0, plafond = PLAFOND_APPELS; const journal = [], dire = (...x) => journal.push(x.join(" ").trim());
  const compte = { demandes: 0, guides: 0, invitations: 0, refus230: 0, pannes: 0, clics: 0, clics_lus: 0, clics_230: 0 };   // une demande y entre une seule fois, meme si elle est relue
  const G = R.guides(donnees, new Date(maintenant + H).toISOString().slice(0, 10));
  async function meta(chemin, params, post = false) {
    if (++appels > plafond) throw new Plein("suite au prochain passage");
    const p = new URLSearchParams(params); let r, d;
    try { r = await appel(`${API}/${chemin}${post ? "" : "?" + p}`, { method: post ? "POST" : "GET", headers: { Authorization: `Bearer ${jeton}` }, ...(post ? { body: p } : {}) }); d = await r.json(); }
    catch (x) { throw new Incertain(x.name || "reseau"); }
    for (const h of ["x-app-usage", "x-business-use-case-usage"]) for (const n of (r.headers?.get(h) || "").matchAll(/"(?:call_count|total_cputime|total_time)":(\d+)/g)) jauge = Math.max(jauge, +n[1]);
    if (r.ok) return d;
    const c = d?.error?.code || 0;
    if (LIMITE(c) || r.status === 429) throw new Arret(`code ${c}`);
    if (r.status >= 500 || c === 1 || c === 2) throw new Incertain(`code ${c}`);
    throw new Refuse(c);
  }
  const message = (dest, m) => meta(`${R.COMPTE}/messages`, { recipient: JSON.stringify(dest), message: JSON.stringify(m) }, true);
  // true, false, "muet" (Instagram refuse de le dire, code 230) ou null (panne). Decision du proprietaire, 27/12/2026, 21 h 21 : « Abonnés sûrs seulement » (elle annule celle de 21 h 08). Seul un oui clair donne le guide.
  const abonne = async id => {
    try { const v = (await meta(id, { fields: "is_user_follow_business" })).is_user_follow_business; return typeof v === "boolean" ? v : null; }
    catch (x) { if (x instanceof Arret || x instanceof Plein) throw x; return x.code === 230 ? "muet" : null; }
  };
  // Panne (null) ou, en message, abonnement non dit (« muet ») : verification silencieuse, rien n'est ecrit a la personne (proprietaire, 27/12/2026, 21 h 18). On relit de moins en moins souvent : 20 s au debut, 1 h au plus.
  const pause = age => Math.min(H, Math.max(15e3, age / 3));
  const enPause = async (id, cree) => maintenant - (await memoire.lit(`fait:g${id}`) || 0) < pause(maintenant - cree);
  async function garder(id, cree, ou, mot, ab) {
    if (!actif) return dire("SIMULATION", ou, mot, "en attente");
    if (!await memoire.lit(`fait:g${id}`)) { compte.demandes++; compte[ab === "muet" ? "refus230" : "pannes"]++; dire(ab === "muet" ? "ABONNEMENT NON DIT" : "PANNE", ou, mot, ": rien d'écrit, on relit en silence"); }
    await memoire.ecrit(`fait:g${id}`, maintenant);
    if (maintenant - cree > H / 6 && !await memoire.lit(`fait:a${id}`)) { await memoire.ecrit(`fait:a${id}`, maintenant); dire("ALERTE", ou, mot, ": abonnement toujours illisible, le propriétaire peut vérifier le profil et répondre lui-même"); }
  }
  async function compter(id, ab, parti) { if (!await memoire.lit(`fait:g${id}`)) { compte.demandes++; if (ab === "muet") compte.refus230++; } if (parti) compte[ab === true ? "guides" : "invitations"]++; }
  const phrase = (g, id) => g.phrase ? `${g.phrase} ${choix(R.T.emojis, id)}` : g.reponse;
  // Reponse publique : jamais une des 20 dernieres sous cette publication, jamais deux fois de suite le meme emoji.
  async function tirer(L, g, pub, id) {
    const cle = `dits:${pub}`, V = await memoire.lit(cle) || [], autre = L.filter(t => R.emoji(t) !== R.emoji(V.at(-1))), P = autre.filter(t => !V.includes(t));
    const t = P.length ? choix(P, id) : autre.sort((a, b) => V.lastIndexOf(a) - V.lastIndexOf(b))[0];
    await memoire.ecrit(cle, [...V, t].slice(-20)); return R.dit(t, g);
  }
  let verifiee = false;
  const compteur = async () => { verifiee = true; await meta("app", { fields: "id" }); };
  const place = async n => {
    if (!verifiee && actif) await compteur();   // seul appel de lecture qui rend X-App-Usage ; bloque, il arrete le passage avant tout envoi
    if (jauge >= JAUGE_MAX) throw new Plein(`quota à ${jauge} %, on ralentit`); if (appels + n > plafond) throw new Plein("suite au prochain passage"); };   // jamais un envoi coupe en deux
  async function inviter(dest, texte, g) {
    const text = R.dit(texte, g);
    try { return await message(dest, { text, quick_replies: [{ content_type: "text", title: g.mot, payload: g.mot }] }); }
    catch (x) { if (!(x instanceof Refuse)) throw x; dire("BOUTON REFUSÉ", dest.comment_id ? "en réponse à un commentaire" : "en message", x.message); return message(dest, { text }); }
  }
  // Un seul message, texte et bouton : un PDF joint epuise vite le temps qu'Instagram accorde par heure (27 controles = 125 %, le 27/12/2026).
  async function donner(dest, text, g) {
    try { return await message(dest, { attachment: { type: "template", payload: { template_type: "button", text, buttons: [{ type: "web_url", url: g.url, title: R.OUVRIR }] } } }); }
    catch (x) { if (!(x instanceof Refuse)) throw x; dire("bouton refusé, lien à la place", g.mot, x.message); return message(dest, { text: `${text}\n\n${R.TON_PDF}${g.url}` }); }
  }
  async function pages(chemin, garder, maxi, params) {
    let L = [], p = params;
    for (let n = 0; n < maxi; n++) {
      const r = await meta(chemin, p).catch(x => { if (x instanceof Incertain) return meta(chemin, p); throw x; }), D = r.data || [], after = r.paging?.cursors?.after; L = L.concat(D);
      if (!D.length || !after || !r.paging.next || !garder(D)) break;
      p = { ...params, after };
    }
    return L;
  }
  async function commentaires() {
    const vieux = 30 * 24 * H, delai = (6 * 24 + 20) * H, qui = c => c.from?.id || c.username;
    const P = await pages(`${R.COMPTE}/media`, D => maintenant - quand(D.at(-1).timestamp) < vieux, 3, { fields: "id,caption,timestamp,comments_count", limit: 50 });
    for (const p of P) {
      const lie = associations[p.id], g = lie ? Object.hasOwn(G, lie) ? G[lie] : null : R.annonce(p.caption, G), libre = !!lie || R.ouvert(p.caption);   // D1 d'abord ; la legende ne sert plus qu'aux anciennes publications
      if (lie && !g) dire("ALERTE publication associée à un guide inconnu :", lie);
      if (!g || maintenant - quand(p.timestamp) > vieux || !p.comments_count) continue;
      const vu = await memoire.lit(`lus:${p.id}`); if (vu?.n === p.comments_count && vu.fini && !(vu.reprendre <= maintenant)) continue;
      const C = await pages(`${p.id}/comments`, D => D.some(c => maintenant - quand(c.timestamp) < delai), 6, { fields: "id,text,timestamp,from,username,replies.limit(50){id,username,from}", limit: 50 });
      const repondu = c => (c.replies?.data || []).some(R.nous), servis = []; let simule = false, reprendre;
      for (const c of C) if (repondu(c) || await memoire.lit(`fait:c${c.id}`)) servis.push(c);
      // Un commentaire libre (sans le mot) ne compte qu'une fois par personne et par publication : elle peut ensuite discuter sans recevoir le guide a chaque phrase.
      const double = (c, d) => servis.some(s => s.id === c.id || qui(s) === qui(c) && !R.demande(c.text, g, G) || qui(s) === qui(c) && Math.abs(quand(s.timestamp) - quand(c.timestamp)) < DOUBLON && R.demande(s.text, g, G, libre)?.cle === d.cle);
      for (const c of C.sort((x, y) => quand(x.timestamp) - quand(y.timestamp))) {
        if (R.nous(c) || !qui(c) || servis.some(s => s.id === c.id) || maintenant - quand(c.timestamp) > delai) continue;
        if (R.robot(c.text) || libre && (R.fache(c.text) || R.plainte(c.text))) { if (!await memoire.lit(`fait:l${c.id}`)) { await memoire.ecrit(`fait:l${c.id}`, maintenant); dire("À LIRE commentaire", ": une personne doit répondre"); } continue; }
        const d = R.demande(c.text, g, G, libre); if (!d || double(c, d)) continue;
        servis.push(c); const cree = quand(c.timestamp), revoir = () => { const q = maintenant + pause(maintenant - cree); reprendre = Math.min(reprendre ?? q, q); };
        if (await enPause("c" + c.id, cree)) { revoir(); continue; }
        await place(4); const ab = c.from?.id ? await abonne(c.from.id) : null;
        if (ab === null) { await garder("c" + c.id, cree, "commentaire", d.mot, ab); revoir(); if (!actif) simule = true; continue; }
        const ok = ab === true, dest = { comment_id: c.id };
        if (!actif) { dire("SIMULATION commentaire", d.mot, ok ? "guide" : "invitation"); simule = true; continue; }
        let L = ok ? R.T.envoye : R.T.ecrit, parti = true; await memoire.ecrit(`fait:c${c.id}`, maintenant);
        try { if (ok) await message(dest, { text: `${phrase(d, c.id)}\n\n${R.TON_PDF}${d.url}` }); else await inviter(dest, choix(ab === "muet" ? R.T.confirmer : R.T.inviter, c.id), d); dire("ENVOYÉ commentaire", d.mot, ok ? "guide" : "invitation", ab === "muet" ? "(abonnement non dit)" : ""); }
        catch (x) {
          if (x instanceof Arret) { await memoire.oublie(`fait:c${c.id}`); throw x; }
          L = R.T.rate; parti = false; dire(x instanceof Refuse ? "REFUSÉ" : "INCERTAIN", "commentaire", d.mot, x.message);
        }
        await compter("c" + c.id, ab, parti);
        try { await meta(`${c.id}/replies`, { message: await tirer(L, d, p.id, c.id) }, true); } catch (x) { dire("réponse publique non posée", x.message); if (x instanceof Arret) throw x; }
        if (libre && /\?/.test(c.text || "")) dire("À LIRE commentaire", ": une question sous un guide, une personne peut compléter");
      }
      // Instagram compte parfois un commentaire avant de le montrer : on relit pendant 2 minutes avant de tenir la publication pour lue
      if (!simule) { const depuis = vu?.n === p.comments_count ? vu.depuis : maintenant; await memoire.ecrit(`lus:${p.id}`, { n: p.comments_count, depuis, fini: maintenant - depuis >= 120e3, reprendre }); }
    }
  }
  async function livrer(C, g, retour) {
    const der = C.at(-1), id = der.from.id, cle = `fait:${retour ? "r" : "d"}${der.id}`, cree = quand(der.created_time); if (await memoire.lit(cle) || await enPause("d" + der.id, cree)) return;
    await place(4); const ab = await abonne(id), prec = C.findLast(R.nous)?.message || "";
    // Mesure : apres un clic sur la reponse rapide (ou le mot tape juste apres l'invitation), l'abonnement devient-il lisible ?
    if (ab !== null && R.parmi(prec, g, "inviter", "toujours_pas", "confirmer") && !await memoire.lit(`fait:k${der.id}`)) { await memoire.ecrit(`fait:k${der.id}`, maintenant); compte.clics++; compte[ab === "muet" ? "clics_230" : "clics_lus"]++; dire("APRÈS CLIC", g.mot, ": abonnement", ab === "muet" ? "toujours non dit (230)" : "lisible"); }
    if (ab !== true && ab !== false) return garder("d" + der.id, cree, "message", g.mot, ab);
    if (!actif) { dire("SIMULATION message", g.mot, ab ? "guide" : "invitation"); return; }
    await memoire.ecrit(cle, maintenant);
    try {
      if (ab !== true) {
        await inviter({ id }, choix((R.parmi(prec, g, "inviter", "toujours_pas") ? R.T.toujours_pas : R.T.inviter).filter(t => R.dit(t, g) !== prec), der.id), g); await compter("d" + der.id, ab, true); dire("INVITATION", g.mot); return;
      }
      await donner({ id }, phrase(g, der.id), g); await compter("d" + der.id, ab, true);
      dire("ENVOYÉ message", g.mot);
    } catch (x) {
      if (x instanceof Arret) await memoire.oublie(cle); else await compter("d" + der.id, ab, false);
      dire("PAS PARTI", g.mot, x.constructor.name, x.message); if (x instanceof Arret) throw x;
    }
  }
  async function messages() {
    const L = await pages(`${R.COMPTE}/conversations`, D => D.at(-1).updated_time && maintenant - quand(D.at(-1).updated_time) < 24 * H, 8, { platform: "instagram", fields: "id,updated_time,messages.limit(12){id,created_time,from,message,attachments}", limit: 12 });
    for (const c of L) {
      const C = (c.messages?.data || []).sort((x, y) => quand(x.created_time) - quand(y.created_time)), retour = R.nous(C.at(-1) || {}) && Object.values(G).some(g => R.parmi(C.at(-1).message, g, "patienter")); if (retour) C.pop();
      const der = C.at(-1); if (!der || R.nous(der) || maintenant - quand(der.created_time) > 23.5 * H) continue;
      const r = R.analyse(C, G); if (r) await livrer(C, r.g, retour);
    }
  }
  let erreur = "";
  async function etape(f) { try { await f(); } catch (x) { if (!(x instanceof Plein) || jauge >= JAUGE_MAX) throw x; dire("SUITE au prochain passage"); } }
  try { if (mesurer) await compteur(); plafond = PLAFOND_APPELS - RESERVE; await etape(messages); plafond = PLAFOND_APPELS; appels = Math.min(appels, plafond - RESERVE); await etape(commentaires); }
  catch (x) { erreur = `${x.constructor.name} ${x instanceof Arret || x instanceof Refuse || x instanceof Incertain || x instanceof Plein ? x.message : ""}`.trim(); dire("ARRÊT DU PASSAGE", erreur); }
  return { journal, erreur, limite: erreur.startsWith("Arret"), ralentir: jauge >= JAUGE_MAX, jauge, appels, compte };
}
