// Memes regles que envois.py (test_automate.py compare les deux). Aucun appel ici : que du texte.
export const COMPTE = "17841425193223119", NOM = "visitedjerba";
export const MERCI = ["C'est envoyé, regarde tes messages 📩", "C'est parti, regarde tes messages 🌴", "Voilà, c'est dans tes messages ☀️"];
export const ECRIT = ["On t'a écrit, regarde tes messages 📩", "Regarde tes messages, on t'explique 🌴", "C'est dans tes messages ☀️"];
export const A_CONFIRMER = "Ton guide {mot} est prêt, il est réservé aux abonnés de @visitedjerba 😊 Pour le recevoir, touche le bouton ou écris-nous {mot}";
export const PAS_ABONNE = "Ce guide est réservé aux abonnés 😊 Abonne-toi à @visitedjerba, puis touche le bouton ou écris-nous {mot}, et on te l'envoie";
export const TOUJOURS_PAS = "On ne voit pas encore ton abonnement. Ouvre le profil @visitedjerba, touche Suivre, puis le bouton ici ou écris-nous {mot}";
export const PATIENTE = "Instagram ne nous dit pas encore si tu es abonné·e à @visitedjerba 😊 Vérifie que c'est bien le cas, puis écris-nous {mot} en tapant le mot toi-même, et on regarde à nouveau";
export const DOUTE = "Regarde tes messages. Si tu n'as rien reçu, envoie-nous {mot} en message privé.";
export const REFUS = "On n'arrive pas à t'écrire. Envoie-nous {mot} en message privé et tu le reçois.";
export const PERIME = "Ce programme est terminé, les dates sont passées. À la place, voici Djerba en 24 réponses : taxi, plage, budget, météo, papiers. Et pour les sorties du moment, regarde nos stories.";
export const TON_PDF = "Ton PDF : ", OUVRIR = "Ouvrir mon guide", LE_VOICI = "Voici ton guide {mot} 🌴";
const E = s => new Set(s.split(" "));
const POLI = E("bonjour bonsoir salut hello coucou slt bjr bsr svp stp s il te vous plait merci beaucoup oui ok moi je veux voudrais j aimerais le la les l votre ton guide programme pdf envoie envoyez envoyer mot please visit djerba visitedjerba");
const OUI = E("oui ouii ouiii ouiiii yes ouais ok okay volontiers daccord");
const AVEC_OUI = new Set([...POLI, ...OUI, ...E("d accord avec plaisir bien sur en pdf")]);
const FAIT = new Set([...AVEC_OUI, ...E("c est fait bon abonne abonnee suis viens de m deja maintenant y voila")]);
const DIT_FAIT = new Set([...OUI, ...E("fait bon abonne abonnee voila")]);
export const dit = (texte, g) => texte.replaceAll("{mot}", g.mot);
export const mots = t => (t || "").toLowerCase().replaceAll("œ", "oe").replaceAll("’", "'").normalize("NFD").replace(/[^\x00-\x7f]/g, "").match(/[a-z0-9]+/g) || [];
export function proche(a, b) {   // une seule faute, jamais sur un mot court
  if (a === b) return true;
  if (Math.min(a.length, b.length) < 5 || Math.abs(a.length - b.length) > 1) return false;
  let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++;
  const x = a.slice(i), y = b.slice(i);
  return x.slice(1) === y.slice(1) || x.slice(1) === y || x === y.slice(1) || (x.slice(2) === y.slice(2) && x.slice(0, 2) === [...y.slice(0, 2)].reverse().join(""));
}
/** donnees.json -> { mot normalise : guide } ; un programme date, passe sa fin, donne la FAQ a la place. */
export function guides(L, jour) {
  const G = Object.fromEntries(L.map(g => [g.cle, g]));
  for (const g of L) if (g.fin && g.fin < jour) G[g.cle] = { ...G.faq, cle: g.cle, mot: g.mot, reponse: PERIME };
  return G;
}
const a = (G, m) => Object.hasOwn(G, m);
const cherche = (L, G) => { for (const m of L) if (a(G, m)) return G[m]; for (const m of L) for (const k in G) if (proche(m, k)) return G[k]; return null; };
export function annonce(legende, G) {
  const L = mots(legende);
  for (let i = 0; i < L.length; i++) if (L[i] === "commente" || L[i] === "commentez") {
    let s = L.slice(i + 1, i + 4); s = s[0] === "le" && s[1] === "mot" ? s.slice(2) : s.slice(0, 1);
    if (s.length && a(G, s[0])) return G[s[0]];
  }
  return null;
}
const colle = (L, G) => { const R = []; for (const m of L) if (R.length && a(G, R.at(-1) + m)) R[R.length - 1] += m; else R.push(m); return R; };
/** Le mot du guide et au plus des mots de politesse. Une vraie phrase rend null : une personne y repond. */
export function seul(texte, G) {
  const L = colle(mots(texte), G), reste = L.filter(m => !POLI.has(m) || a(G, m));
  return L.length > 9 || new Set(reste).size !== 1 ? null : cherche(reste, G);
}
export const demande = (texte, g, G) => colle(mots(texte), G).some(m => proche(m, g.cle) && (m === g.cle || !a(G, m))) ? g : seul(texte, G);
export const ditOui = t => { const L = mots(t); return L.length > 0 && L.length <= 6 && L.some(m => OUI.has(m)) && L.every(m => AVEC_OUI.has(m)); };
export const nous = o => (o.from || {}).id === COMPTE || o.username === NOM || (o.from || {}).username === NOM;
export function invitation(m, G) {
  const t = m.message || "", x = t.match(/écris-nous ([^\s,]+)/), k = x && mots(x[1]).join("");
  return x && t.includes("@visitedjerba") && a(G, k) ? G[k] : null;
}
/** Conversation triee -> { g, avecTexte } si sa fin ne demande qu'un guide, sinon null. */
export function analyse(C, G) {
  const i = C.findLastIndex(nous), eux = C.slice(i + 1);
  if (!eux.length || eux.some(m => !(m.message || "").trim())) return null;
  const t = eux.map(m => m.message).join(" "), L = mots(t);
  const debut = (m, g) => nous(m) && mots(m.message).join(" ").startsWith(mots(g.reponse).join(" ").slice(0, 80));
  if (i >= 0) {
    const g = invitation(C[i], G);
    if (g && L.length && L.length <= 9 && L.every(m => FAIT.has(m)) && L.some(m => DIT_FAIT.has(m))) return { g, avecTexte: true };
  }
  const s = seul(t, G);
  if (ditOui(t) && !s) { const g = i >= 0 && Object.values(G).find(g => debut(C[i], g)); return g ? { g, avecTexte: false } : null; }
  if (!s) return null;
  const j = C.findLastIndex(m => debut(m, s));
  if (j < 0) return { g: s, avecTexte: true };
  return C.slice(j).some(m => nous(m) && (m.attachments || (m.message || "").startsWith(TON_PDF))) ? null : { g: s, avecTexte: false };
}
