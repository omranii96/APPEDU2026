// Essai d'une nouvelle cle Meta (secret JETON_ESSAI), en lecture seule : combien d'abonnements lit-elle de plus que la cle en service ? Rien n'est envoye, aucun identifiant n'est rendu.
import { COMPTE, nous } from "./regles.mjs";
export async function essai({ ancien, nouveau, appel }) {
  const lire = async (jeton, chemin) => {
    try { const r = await appel(`https://graph.facebook.com/v26.0/${chemin}`, { method: "GET", headers: { Authorization: `Bearer ${jeton}` } }), d = await r.json(); return r.ok ? { d } : { code: d?.error?.code || r.status }; }
    catch { return { code: "reseau" }; }
  };
  const [c, p, a] = await Promise.all([lire(ancien, `${COMPTE}/conversations?platform=instagram&fields=${encodeURIComponent("messages.limit(6){from}")}&limit=11`), lire(nouveau, "me/permissions"), lire(nouveau, "me/accounts?fields=access_token")]);
  if (!c.d) return { erreur: `conversations illisibles, code ${c.code}` };
  const Q = [...new Set((c.d.data || []).map(x => (x.messages?.data || []).find(m => !nous(m))?.from?.id).filter(Boolean))], page = a.d?.data?.[0]?.access_token;
  const statut = async (jeton, id) => { const r = await lire(jeton, `${id}?fields=is_user_follow_business`), v = r.d?.is_user_follow_business; return r.d ? (typeof v === "boolean" ? "lu" : "vide") : `code ${r.code}`; };
  const cles = { ancienne: ancien, nouvelle: nouveau, ...(page ? { page } : {}) }, R = {}, S = {};
  for (const [n, j] of Object.entries(cles)) { S[n] = await Promise.all(Q.map(id => statut(j, id))); R[n] = {}; for (const s of S[n]) R[n][s] = (R[n][s] || 0) + 1; }
  const gagne = n => S[n] ? S[n].filter((s, i) => s === "lu" && S.ancienne[i] !== "lu").length : 0;
  return { personnes: Q.length, droits: p.d ? (p.d.data || []).filter(x => x.status === "granted").map(x => x.permission) : `code ${p.code}`, pages: a.d ? (a.d.data || []).length : `code ${a.code}`, ...R, gagnes: { nouvelle: gagne("nouvelle"), page: gagne("page") } };
}
