// node --test automate/   (aucun appel reel : Instagram est simule)
import test from "node:test"; import assert from "node:assert/strict"; import fs from "node:fs";
import * as R from "./regles.mjs"; import { passage, PLAFOND_APPELS } from "./passage.mjs";
const D = ["SEMAINE", "FAMILLE", "FAQ"].map(m => ({ cle: m.toLowerCase(), mot: m, reponse: `Voici ${m} : un texte de guide assez long pour être reconnu dans la conversation, jour 1, jour 2.`, url: `https://cdn/${m}.pdf`, phrase: `Tiens, voici ${m} jour 1` }));
const dans = (L, x, g = D[0]) => assert.ok(L.map(t => R.dit(t, g)).includes(x), x), pdf = x => assert.ok(R.T.emojis.some(e => x === `${D[0].phrase} ${e}`), x);
const N = 3 * 60e3 * 9900000, t = h => new Date(N - h * 3600e3).toISOString().slice(0, 19) + "+0000";
const NOUS = { id: R.COMPTE, username: R.NOM }, U = (id = "9") => ({ id, username: "u" + id });
const msg = (id, message, from = U(), h = 1 - id / 100, x = {}) => ({ id: String(id), message, from, created_time: t(h), ...x });
const com = (id, text, u = "9", h = 1, rep) => ({ id: String(id), text, from: U(u), timestamp: t(h), ...(rep ? { replies: { data: rep } } : {}) });
function monde(o = {}) {
  const w = { suit: true, conv: [], C: [], err: () => null, posts: [], M: new Map(), n: 0, legende: "Commente SEMAINE et on t'envoie le programme", vieux: 5, actif: true, ...o };
  const rep = (status, d) => ({ ok: status < 400, status, json: async () => d, headers: new Headers(w.jauge ? { "x-app-usage": `{"call_count":3,"total_cputime":0,"total_time":${w.jauge}}` } : {}) });
  w.appel = async (u, q) => {
    w.n++; const c = new URL(u).pathname.replace("/v26.0/", ""); assert.equal(q.headers.Authorization, "Bearer J"); assert.ok(!u.includes("Bearer") && !u.includes("access_token"));
    if (q.method === "POST") { const b = Object.fromEntries(q.body); w.posts.push([c, b]); const e = w.err(JSON.stringify(b)); if (e === "coupure") throw new TypeError("x"); return e ? rep(e[0], { error: { code: e[1] } }) : rep(200, { id: "1" }); }
    if (c === "app") { w.app = (w.app || 0) + 1; return w.bloque ? rep(403, { error: { code: 4 } }) : rep(200, { id: "a" }); }
    if (c.endsWith("/media")) return rep(200, { data: [{ id: "p", caption: w.legende, timestamp: t(w.vieux), comments_count: w.C.length }] });
    if (c.endsWith("/comments")) return rep(200, { data: w.C });
    if (c.endsWith("/conversations")) return rep(200, { data: w.conv.map((m, i) => ({ id: "c" + i, updated_time: t(0), messages: { data: [...m].reverse() } })) });
    if (Array.isArray(w.suit)) return rep(w.suit[0], { error: { code: w.suit[1] } });
    return rep(200, { id: c, ...(w.suit === null ? {} : { is_user_follow_business: w.suit }) });
  };
  w.go = (x = {}) => passage({ jeton: "J", donnees: D, memoire: { lit: async k => w.M.get(k), ecrit: async (k, v) => void w.M.set(k, v), oublie: async k => void w.M.delete(k) }, appel: w.appel, actif: w.actif, maintenant: N, ...x });
  w.prives = () => w.posts.filter(p => p[0].endsWith("/messages")).map(p => JSON.parse(p[1].message)); w.publics = () => w.posts.filter(p => p[0].endsWith("/replies")).map(p => p[1].message);
  return w;
}
const secret = w => { const x = JSON.stringify(w.prives()); for (const s of [".pdf", "jour 1", "attachment", "cdn"]) assert.ok(!x.includes(s), s); };
test("abonné : texte et bouton en un message, une seule fois", async () => { const w = monde({ conv: [[msg(1, "semaine stp")]] }); await w.go(); await w.go(); const P = w.prives(); assert.equal(P.length, 1); const p = P[0].attachment.payload; pdf(p.text); assert.deepEqual(p.buttons, [{ type: "web_url", url: D[0].url, title: "Ouvrir mon guide" }]); });
test("jamais rien sans un oui clair d'Instagram", async () => {
  for (const suit of [false, null, "true", 1, [403, 230], [500, 2]]) { const w = monde({ suit, conv: [[msg(1, "SEMAINE")]], C: [com(1, "SEMAINE", "7")] }); await w.go(); assert.equal(w.prives().length, 2, String(suit)); secret(w); for (const p of w.prives()) assert.equal(p.quick_replies[0].title, "SEMAINE"); dans(R.T.ecrit, w.publics()[0]); }
});
test("clic après abonnement", async () => { for (const x of ["SEMAINE", "c’est fait", "ok"]) { const w = monde({ conv: [[msg(1, "SEMAINE"), msg(2, R.dit(R.PAS_ABONNE, D[0]), NOUS), msg(3, x)]] }); await w.go(); assert.equal(w.prives()[0]?.attachment?.payload.buttons[0].url, D[0].url, x); } });
test("clic sans s'abonner", async () => { const w = monde({ suit: false, conv: [[msg(1, "SEMAINE"), msg(2, R.dit(R.PAS_ABONNE, D[0]), NOUS), msg(3, "SEMAINE")]] }); await w.go(); await w.go(); assert.equal(w.prives().length, 1); dans(R.T.toujours_pas, w.prives()[0].text); });
test("abonnement invérifiable : on relit, on écrit une fois, puis on relit ; le guide seulement sur un oui", async () => {
  const MIN = 60e3, w = monde({ suit: [403, 230], conv: [[msg(1, "SEMAINE", U(), .5), msg(2, R.dit(R.A_CONFIRMER, D[0]), NOUS, .2), msg(3, "SEMAINE", U(), 0)]] }), go = m => w.go({ maintenant: N + m * MIN });
  await go(2); await go(8); assert.equal(w.posts.length, 0);
  await go(12); await go(14); assert.equal(w.prives().length, 1); dans(R.T.patienter, w.prives()[0].text); assert.ok(!w.prives()[0].quick_replies); secret(w);
  w.conv[0].push({ ...msg(4, w.prives()[0].text, NOUS), created_time: t(-.2) }); await go(16); assert.equal(w.posts.length, 1);
  w.conv[0].push({ ...msg(5, "semaine"), created_time: t(-.3) }); await go(20); w.n = 0; await go(22); assert.equal(w.n, 1); await go(32); assert.equal(w.posts.length, 1);
  w.suit = true; await go(44); await go(46); assert.equal(w.prives().length, 2); assert.equal(w.prives()[1].attachment.payload.buttons[0].url, D[0].url);
});
test("un oui pendant l'attente : le guide part aussitôt", async () => { const w = monde({ suit: [403, 230], conv: [[msg(2, R.dit(R.A_CONFIRMER, D[0]), NOUS, .2), msg(3, "SEMAINE", U(), 0)]] }); await w.go({ maintenant: N + 120e3 }); w.suit = true; await w.go({ maintenant: N + 240e3 }); await w.go({ maintenant: N + 360e3 }); assert.equal(w.prives().length, 1); assert.ok(w.prives()[0].attachment); });
test("commentaire d'un abonné : guide et réponse publique, une fois par personne", async () => { const w = monde({ C: [com(1, "Semaine svp !", "9", 2), com(2, "semaine")] }); await w.go(); await w.go(); assert.equal(w.prives().length, 1); assert.ok(w.prives()[0].text.endsWith("Ton PDF : " + D[0].url)); dans(R.T.envoye, w.publics()[0]); });
test("commentaires ignorés", async () => { for (const o of [{ C: [com(1, "Magnifique !")] }, { C: [com(1, "SEMAINE", "9", 1, [{ id: "r", from: NOUS }])] }, { C: [com(1, "SEMAINE", R.COMPTE)] }, { C: [com(1, "SEMAINE", "9", 24 * 8)] }, { C: [com(1, "SEMAINE")], legende: "Une semaine à Djerba" }, { C: [com(1, "SEMAINE")], vieux: 24 * 31 }]) { const w = monde(o); await w.go(); assert.equal(w.posts.length, 0, JSON.stringify(o)); } });
test("messages laissés à une personne", async () => { for (const c of [[msg(1, "On a passé une semaine")], [msg(1, "Le bac marche ?"), msg(2, "SEMAINE")], [msg(1, "SEMAINE"), msg(2, "", U(), .5, { attachments: { data: [1] } })], [msg(1, "SEMAINE"), msg(2, "Oui", NOUS)], [msg(1, "SEMAINE", U(), 23.8)], [msg(1, D[0].reponse, NOUS), msg(2, "", NOUS, .5, { attachments: { data: [1] } }), msg(3, "SEMAINE", U(), .4)]]) { const w = monde({ conv: [c] }); await w.go(); assert.equal(w.posts.length, 0, JSON.stringify(c)); } });
test("limite avant tout envoi : rien de perdu", async () => { for (const suit of [true, false]) { const w = monde({ suit, conv: [[msg(1, "SEMAINE")]], C: [com(1, "SEMAINE", "7")], err: () => [403, 4] }); const r = await w.go(); assert.ok(r.limite); w.err = () => null; w.posts = []; await w.go(); assert.equal(w.prives().length, 2); assert.equal(w.publics().length, 1); } });
test("coupure ou panne : jamais relancé", async () => { for (const e of ["coupure", [500, 2]]) { const w = monde({ C: [com(1, "SEMAINE")], err: b => b.includes("comment_id") && e }); await w.go(); await w.go(); assert.equal(w.prives().length, 1); assert.equal(w.publics().length, 1); dans(R.T.rate, w.publics()[0]); } });
test("bouton refusé : le lien, ou le texte seul", async () => { let w = monde({ conv: [[msg(1, "SEMAINE")]], err: b => b.includes("attachment") && [400, 100] }); await w.go(); { const [a, b] = w.prives().at(-1).text.split("\n\n"); pdf(a); assert.equal(b, "Ton PDF : " + D[0].url); } w = monde({ suit: false, conv: [[msg(1, "SEMAINE")]], err: b => b.includes("quick_replies") && [400, 100] }); await w.go(); assert.deepEqual(Object.keys(w.prives().at(-1)), ["text"]); dans(R.T.inviter, w.prives().at(-1).text); secret(w); });
test("simulation : rien ne part, rien n'est retenu", async () => { const w = monde({ actif: false, conv: [[msg(1, "SEMAINE")]], C: [com(1, "SEMAINE", "7")] }); const r = await w.go(); assert.equal(w.posts.length, 0); assert.equal(w.M.size, 0); assert.equal(r.journal.length, 2); });
test("affluence : jamais plus de 40 appels, tout le monde servi une fois", async () => {
  const w = monde({ C: Array.from({ length: 45 }, (_, i) => com(100 + i, "SEMAINE", String(200 + i))) });
  for (let i = 0; i < 6; i++) { w.n = 0; const r = await w.go(); assert.ok(w.n <= PLAFOND_APPELS); assert.ok(!r.limite); }
  const Q = w.posts.filter(p => p[0].endsWith("/messages")).map(p => p[1].recipient); assert.equal(Q.length, 45); assert.equal(new Set(Q).size, 45);
});
test("rien de personnel dans le journal", async () => { const w = monde({ conv: [[msg(1, "SEMAINE", U("777"))]], C: [com(1, "SEMAINE", "888")] }); const x = JSON.stringify(await w.go()); for (const s of ["777", "888", "u9"]) assert.ok(!x.includes(s)); });
test("programme périmé remplacé", () => { const G = R.guides([{ ...D[0], fin: "2026-01-01" }, D[2]], "2026-12-27"); assert.equal(G.semaine.url, D[2].url); assert.equal(G.semaine.reponse, R.PERIME); assert.equal(G.semaine.phrase, R.T.perime); });
test("données réelles", () => { const L = JSON.parse(fs.readFileSync(new URL("./donnees.json", import.meta.url))); const G = R.guides(L, "2026-12-27"); for (const g of L) { assert.match(g.url, /^https:\/\/cdn\.jsdelivr\.net\/gh\/omranii96\/APPEDU2026@[0-9a-f]{40}\//); assert.ok(g.mot.length <= 20); assert.ok(g.reponse.length <= 640, g.mot); assert.equal(R.seul(g.mot, G).cle, g.cle); assert.ok(new TextEncoder().encode(`${g.reponse}\n\n${R.TON_PDF}${g.url}`).length <= 1000, g.mot); } });
test("quota presque plein : on ralentit avant d'envoyer, puis on reprend une seule fois", async () => { const w = monde({ jauge: 65, conv: [[msg(1, "SEMAINE")]], C: [com(1, "SEMAINE", "7")] }); const r = await w.go(); assert.ok(r.ralentir && !r.limite); assert.equal(w.posts.length, 0); w.jauge = 20; await w.go(); await w.go(); assert.equal(w.prives().length, 2); });
test("blocage de 3 h : reprise une seule fois ; après 24 h, plus rien", async () => { const w = monde({ conv: [[msg(1, "SEMAINE")]], err: () => [403, 4] }); for (let i = 0; i < 36; i++) await w.go(); w.err = () => null; w.posts = []; for (let i = 0; i < 3; i++) await w.go(); assert.equal(w.posts.length, 1); const v = monde({ conv: [[msg(1, "SEMAINE", U(), 0)]], C: [com(1, "SEMAINE", "7", 0)] }); await v.go({ maintenant: N + 24 * 3600e3 }); assert.equal(v.prives().filter(p => p.attachment).length, 0); });
test("les messages passent avant les commentaires", async () => { const w = monde({ conv: [[msg(1, "SEMAINE", U("5"))]], C: [com(1, "SEMAINE", "7")] }); await w.go(); assert.deepEqual(JSON.parse(w.posts[0][1].recipient), { id: "5" }); });
test("application bloquée : aucun essai d'envoi, rien de perdu", async () => { const w = monde({ bloque: true, conv: [[msg(1, "SEMAINE")]], C: [com(1, "SEMAINE", "7")] }); const r = await w.go(); assert.ok(r.limite); assert.equal(w.posts.length, 0); assert.equal(w.app, 1); w.bloque = false; await w.go(); assert.equal(w.prives().length, 2); });
test("personne à servir : le compteur n'est pas consulté", async () => { const w = monde({ conv: [[msg(1, "Bonne journée")]] }); await w.go(); assert.equal(w.app, undefined); });
test("réponses publiques : jamais une des 20 dernières, jamais deux fois de suite le même emoji", async () => {
  for (const suit of [true, false]) { const w = monde({ suit, C: Array.from({ length: 45 }, (_, i) => com(100 + i, "SEMAINE", String(200 + i))) }); for (let i = 0; i < 7; i++) await w.go(); const P = w.publics(); assert.equal(P.length, 45);
    P.forEach((x, i) => { assert.ok(!P.slice(Math.max(0, i - 20), i).includes(x), `${i} ${x}`); if (i) assert.notEqual(R.emoji(x), R.emoji(P[i - 1])); }); }
});
test("envoi refusé : jamais « envoyé », jamais d'explication technique", async () => { const w = monde({ C: [com(1, "SEMAINE")], err: b => b.includes("comment_id") && [400, 551] }); const r = await w.go(); dans(R.T.rate, w.publics()[0]); assert.ok(r.journal.some(l => l.startsWith("REFUSÉ"))); });
test("« c'est un robot ? » : aucune réponse automatique", async () => { for (const x of ["SEMAINE, c'est un robot qui répond ?", "Tu es humain ? semaine", "SEMAINE bot ?"]) { const w = monde({ conv: [[msg(1, x)]], C: [com(1, x, "7")] }); const r = await w.go(); assert.equal(w.posts.length, 0, x); assert.ok(r.journal.some(l => l.startsWith("À LIRE"))); } });
test("nouvelles invitations reconnues au clic, sans jamais répéter la même", async () => { for (const n of ["inviter", "confirmer", "toujours_pas", "patienter"]) for (const t of R.T[n]) { let c = [msg(1, "SEMAINE"), msg(2, R.dit(t, D[0]), NOUS), msg(3, "c'est fait")], w = monde({ conv: [c] }); await w.go(); assert.ok(w.prives()[0]?.attachment, t); w = monde({ suit: false, conv: [c] }); await w.go(); assert.notEqual(w.prives()[0].text, R.dit(t, D[0])); secret(w); } });
test("anciennes données sans phrase : l'ancien texte part encore", async () => { const w = monde({ conv: [[msg(1, "SEMAINE")]] }); await w.go({ donnees: D.map(({ phrase, ...g }) => g) }); assert.equal(w.prives()[0].attachment.payload.text, D[0].reponse); });
