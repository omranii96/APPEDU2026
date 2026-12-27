// Memes regles que envois.py (test_automate.py compare les deux). Aucun appel ici : que du texte.
import T from "./textes.mjs";
export { T };
export const COMPTE = "17841425193223119", NOM = "visitedjerba";
// Anciennes invitations, encore reconnues dans les conversations, plus jamais envoyees.
export const A_CONFIRMER = "Ton guide {mot} est prêt, il est réservé aux abonnés de @visitedjerba 😊 Pour le recevoir, touche le bouton ou écris-nous {mot}";
export const PAS_ABONNE = "Ce guide est réservé aux abonnés 😊 Abonne-toi à @visitedjerba, puis touche le bouton ou écris-nous {mot}, et on te l'envoie";
export const TOUJOURS_PAS = "On ne voit pas encore ton abonnement. Ouvre le profil @visitedjerba, touche Suivre, puis le bouton ici ou écris-nous {mot}";
export const PERIME = "Ce programme est terminé, les dates sont passées. À la place, voici Djerba en 24 réponses : taxi, plage, budget, météo, papiers. Et pour les sorties du moment, regarde nos stories.";
export const TON_PDF = "Ton PDF : ", OUVRIR = "Ouvrir mon guide", FAIT_BOUTON = "C'est fait ✅";
export const PATIENTE = "Instagram ne nous dit pas encore si tu es abonné·e à @visitedjerba 😊 Vérifie que c'est bien le cas, puis écris-nous {mot} en tapant le mot toi-même, et on regarde à nouveau";
const E = s => new Set(s.split(" "));
const POLI = E("bonjour bonsoir salut hello coucou slt bjr bsr svp stp s il te vous plait merci beaucoup oui ok moi je veux voudrais j aimerais le la les l votre ton guide programme pdf envoie envoyez envoyer mot please visit djerba visitedjerba");
const OUI = E("oui ouii ouiii ouiiii yes ouais ok okay volontiers daccord");
const AVEC_OUI = new Set([...POLI, ...OUI, ...E("d accord avec plaisir bien sur en pdf")]);
const FAIT = new Set([...AVEC_OUI, ...E("c est fait bon abonne abonnee suis viens de m deja maintenant y voila")]);
const DIT_FAIT = new Set([...OUI, ...E("fait bon abonne abonnee voila")]);
const ROBOT = E("robot robots bot bots ia automatique automatiques automatise automatisee humain humaine chatgpt");
export const robot = t => mots(t).some(m => ROBOT.has(m));   // jamais de reponse automatique a cette question, jamais de dementi : une personne repond
export const dit = (texte, g) => texte.replaceAll("{mot}", g.mot);
const famille = { confirmer: [A_CONFIRMER, "Tu suis déjà @visitedjerba ? Écris-nous {mot} et on te l’envoie 😊", "Si tu suis @visitedjerba, écris-nous {mot} et c’est à toi 🌴"], patienter: [PATIENTE, "Regarde si tu suis bien @visitedjerba, puis écris-nous {mot} toi-même, sans le bouton 😊", "Vérifie que tu suis bien @visitedjerba et écris-nous {mot} à la main 🌴"], inviter: [PAS_ABONNE], toujours_pas: [TOUJOURS_PAS] };
export const parmi = (message, g, ...noms) => noms.some(n => [...famille[n], ...T[n]].some(t => message === dit(t, g)));
export const emoji = t => (t || "").match(/\p{Extended_Pictographic}/gu)?.at(-1) || "";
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
  for (const g of L) if (g.fin && g.fin < jour) G[g.cle] = { ...G.faq, cle: g.cle, mot: g.mot, reponse: PERIME, phrase: T.perime };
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
// « Commente FAMILLE, un emoji ou ce que tu veux » : sous ces publications seulement, tout commentaire vaut le mot (proprietaire, 27/12/2026). Sauf : question « robot ? » et emoji fache, qu'une personne lit.
const OUVERT = /\b(?:(?:un|n importe quel|l) emojis?|n importe quels? (?:emojis?|mots?|commentaires?)|n importe quoi|(?:tu|vous) (?:veux|voulez))\b/;
export const ouvert = legende => { const L = mots(legende); return L.some((m, i) => (m === "commente" || m === "commentez") && OUVERT.test(L.slice(i + 1, i + 14).join(" "))); };
export const queEmojis = t => /\p{So}/u.test(t || "") && !/[\p{L}\p{N}]/u.test(t);
export const fache = t => queEmojis(t) && /[😠😡🤬👎🤮🤢💩🖕]/u.test(t);   // une personne lit, rien ne part
// Reclamation sous une publication ouverte a tout commentaire : une personne repond, jamais l'automate.
const PLAINTE = /\b(?:arnaques?|arnaqueurs?|escrocs?|escroqueries?|scam|spam|menteurs?|mensonges?|voleurs?|rembours\w*|plaintes?|reclamations?|honte|honteux|(?<!pas )decue?s?|(?:pas|rien|jamais)(?: \w+)? recu|(?:marche|fonctionne|ouvre|repond\w*) (?:pas|plus|jamais)|est nul)\b/;
export const plainte = t => PLAINTE.test(mots(t).join(" "));
export const demande = (texte, g, G, libre = false) => robot(texte) || fache(texte) || libre && plainte(texte) ? null : (colle(mots(texte), G).some(m => proche(m, g.cle) && (m === g.cle || !a(G, m))) ? g : seul(texte, G)) || (libre ? g : null);
export const ditOui = t => { const L = mots(t); return L.length > 0 && L.length <= 6 && L.some(m => OUI.has(m)) && L.every(m => AVEC_OUI.has(m)); };
export const nous = o => (o.from || {}).id === COMPTE || o.username === NOM || (o.from || {}).username === NOM;
export function invitation(m, G) {
  const t = m.message || "", x = t.match(/[éÉ]cris-nous ([^\s,]+)/), k = x && mots(x[1]).join("");
  return x && t.includes("@visitedjerba") && a(G, k) ? G[k] : null;
}
const debute = (m, g) => nous(m) && [g.reponse, g.phrase].some(p => p && mots(m.message).join(" ").startsWith(mots(p).join(" ").slice(0, 80)));
/** Deja invitee a s'abonner, ou deja servie : on la croit et le guide part. Sinon, l'invitation d'abord. */
export const confiance = (C, G) => C.some(m => nous(m) && (invitation(m, G) || Object.values(G).some(g => debute(m, g))));
/** Conversation triee -> { g, avecTexte } si sa fin ne demande qu'un guide, sinon null. */
export function analyse(C, G) {
  const i = C.findLastIndex(nous), eux = C.slice(i + 1);
  if (!eux.length || eux.some(m => !(m.message || "").trim())) return null;
  const t = eux.map(m => m.message).join(" "), L = mots(t);
  if (i >= 0) {
    const g = invitation(C[i], G);
    if (g && L.length && L.length <= 9 && L.every(m => FAIT.has(m)) && L.some(m => DIT_FAIT.has(m))) return { g, avecTexte: true };
  }
  const s = seul(t, G);
  if (ditOui(t) && !s) { const g = i >= 0 && Object.values(G).find(g => debute(C[i], g)); return g ? { g, avecTexte: false } : null; }
  if (!s) return null;
  return { g: s, avecTexte: !C.some(m => debute(m, s)) };   // deja recu ou non : un abonne qui a perdu son guide peut le redemander
}
