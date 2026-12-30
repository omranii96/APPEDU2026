"""python3 reponses.py : banque de reponses courtes (commentaires et messages), controlee puis ecrite dans reponses.json. N'envoie rien : la session principale l'integre a l'envoi."""
import json, re
from pathlib import Path
ICI = Path(__file__).resolve().parent
# Sous le commentaire, SEULEMENT quand Instagram a confirme l'envoi
ENVOYE = """C’est dans tes messages 📩
Envoyé ! Va voir tes messages 🌴
Voilà, c’est parti ☀️
Regarde tes messages 😉
C’est chez toi 💌
Hop, dans tes messages 🙌
Tu l’as en privé 🌊
C’est envoyé, bonne lecture 📖
Va jeter un œil à tes messages 👀
Tout est dans tes messages 🧡
Je viens de te l’envoyer ✨
Bien envoyé 👍
Le guide est dans tes messages 🗺️
C’est fait, regarde en privé 😊
Et voilà, dans ta messagerie 🌺
Envoyé, tu me diras ce que tu en penses 💬
Tu as un message 💛
Il t’attend en privé 🐚
C’est tout bon, regarde tes messages 🙏
Parti ! Il est dans tes messages 🚀
Ouvre tes messages, c’est là 🎁
Envoyé avec un peu de soleil ☀️
C’est pour toi, en privé 💙
Tes messages t’attendent 😄
Et hop, envoyé 🌞
Tu devrais l’avoir dans tes messages 📬
Voilà pour toi, en message privé 🤗
Bonne lecture, c’est dans tes messages ☕
Envoyé ! Garde-le pour le voyage 🧳
Je te l’ai glissé en privé 😌""".split("\n")
# Sous le commentaire, quand on a seulement envoye l'invitation a s'abonner
ECRIT = """Je t’ai écrit en privé 😊
Regarde tes messages, je t’ai répondu 💬
Un petit message t’attend 📩
Je t’ai laissé un mot en privé 🌴
Va voir tes messages, je te dis tout 😉
Réponse en privé 💛
Je t’ai répondu dans tes messages 🌊
Passe voir tes messages ☀️
Coucou, regarde en privé 👀
Je t’attends dans tes messages 🧡
Petit mot pour toi en privé 🐚
Jette un œil à tes messages 🙌
Tu as un message de ma part 💌
La suite est en privé ✨
Je te retrouve en message 🤗
Je te dis tout en privé 🌺
Viens voir en message 💙
Regarde ta messagerie 📬
Je continue en privé 🌞
C’est par ici, dans tes messages 👉
Un mot pour toi en privé 🌸
Je t’explique en message 🙂
Ouvre tes messages 🐬
Je t’ai fait signe en privé 👋""".split("\n")
# Rien n'est parti ou on n'en est pas sur : jamais « envoye », jamais d'excuse technique ; une personne reprend ensuite
RATE = """Écris-moi {mot} en message, je te l’envoie 😊
Envoie-moi {mot} en privé 🌴
Passe en message avec le mot {mot} 📩
Je t’attends en privé, écris {mot} ☀️
Un petit {mot} en message et c’est à toi 💛
Viens en privé, écris juste {mot} 😉""".split("\n")
# Message prive a toute personne qui demande un guide : s'abonner, puis « C'est fait » (proprietaire, 28/12/2026 : confiance toujours, sans verification). Dire « je », jamais « on » ni « nous » (proprietaire, 30/12/2026). Garder « ecris-moi MOT » et « @visitedjerba » : l'envoi s'en sert pour reconnaitre l'invitation
INVITER = """Ton guide {mot} est prêt 😊 Abonne-toi à @visitedjerba, puis touche le bouton ou écris-moi {mot}
Il est gratuit pour mes abonnés 🌴 Suis @visitedjerba, puis touche le bouton ou écris-moi {mot}
Une seule chose : suis @visitedjerba 😉 Ensuite, touche le bouton ou écris-moi {mot}
Tu me suis déjà ? Parfait 🙌 Sinon, abonne-toi à @visitedjerba, puis touche le bouton ou écris-moi {mot}""".split("\n")
# CONFIRMER, TOUJOURS_PAS et PATIENTER : plus jamais envoyes, gardes pour reconnaitre les anciens messages. Ancien usage : une proposition avec le bouton du mot, jamais « tu n'es pas abonne », jamais « on verifie »
CONFIRMER = """Tu veux le guide {mot} ? 😊 Il est gratuit pour ceux qui suivent @visitedjerba, écris-nous {mot}
Envie du guide {mot} ? 🌴 Il est offert à ceux qui suivent @visitedjerba, écris-nous {mot}""".split("\n")
TOUJOURS_PAS = """On ne te voit pas encore parmi nos abonnés 🙈 Suis @visitedjerba, puis écris-nous {mot}
Il manque juste l’abonnement à @visitedjerba 😉 Ensuite, écris-nous {mot}""".split("\n")
PATIENTER = """Ce guide est pour ceux qui suivent @visitedjerba, on regarde ça et on revient vers toi 😊
On vérifie que tu suis bien @visitedjerba et on te répond ici 🌴""".split("\n")   # plus jamais envoyes (proprietaire, 27/12/2026 : verification silencieuse) : gardes pour reconnaitre les anciens messages
PERIME = "Ces dates sont passées, alors voici mes réponses utiles pour Djerba"
EMOJIS = "😊 🌴 ☀️ 🌊 💛 😉 🧡 🙌 ✨ 🤗".split()   # a la fin du message prive, un seul, jamais deux fois de suite le meme
# Avec le PDF : UNE phrase par guide, sans emoji ici
PDF = dict(x.split("|") for x in """AGENDA|Tiens, de quoi occuper tes fêtes à Djerba
SEMAINE|Voilà ta semaine, tu n’as plus qu’à faire la valise
SORTIES|Tiens, ton week-end est prêt
FAMILLE|Tiens, laisse les enfants choisir page 2
ENFANTS|Tiens, laisse les enfants choisir page 2
VOYAGE|Voilà tout Djerba, prends ton temps
BUDGET|Tiens, pour profiter sans vider ton compte
ACTIVITES|Tiens, dis-moi laquelle tu fais en premier
FLAMANTS|Tiens, et prends des jumelles
TROISJOURS|Voilà tes trois jours, bon voyage
ECLIPSE|Tiens, et surtout n’oublie pas les lunettes
PREMIER|Tiens, tout ce qu’il faut savoir avant
HIVER|Tiens, Djerba l’hiver ça se mérite, prends un pull
DORMIR|Tiens, pour choisir ton coin sans te tromper
SOIR|Tiens, choisis ton ambiance page 2
RAMADAN|Tiens, pour bien vivre le Ramadan ici
SUD|Tiens, le Sud t’attend, charge ton téléphone avant
GOURMAND|Tiens, mais ne le lis pas le ventre vide
COUPLE|Tiens, profitez bien tous les deux
PARENTS|Tiens, bon courage pour les valises des petits
TAXI|Tiens, avec ça tu te débrouilles sans voiture
FAQ|Tiens, ta réponse est sûrement dedans
PRATIQUE|Tiens, garde-le sur ton téléphone
ZERO|Tiens, et tout ça sans sortir un dinar
HOUMTSOUK|Tiens, commence par la criée
MER|Tiens, choisis ta plage et garde-moi une place
TUNISIE|Tiens, dix jours et tu voudras rester
JOURNEE|Tiens, ta journée est toute tracée
WEEKEND|Tiens, deux jours et zéro prise de tête
PHOTO|Tiens, envoie-moi ta plus belle photo
MARCHE|Tiens, et vas-y tôt
MIDOUN|Tiens, va à Midoun un vendredi si tu peux
PATRIMOINE|Tiens, bonne balade dans les vieilles pierres
AMIS|Tiens, à toi de convaincre le groupe
ARTISAN|Tiens, et rapporte-moi un bol
PLUIE|Tiens, ta journée est sauvée
SOLO|Tiens, tu ne seras pas seul longtemps ici
SPORT|Tiens, et regarde le vent avant
CALME|Tiens, lis-le sans te presser
FILM|Tiens, que la Force soit avec toi
VALISE|Tiens, et laisse un peu de place pour le retour
RETOUR|Tiens, bon retour au pays
SAISON|Tiens, alors tu viens quand
ADOS|Tiens, donne-lui le téléphone et laisse-le choisir
BEBE|Tiens, profitez bien de votre petit bout""".split("\n"))
PDF["SAISON"] += " ?"
PDF["SOLO"] = "Tiens, écris-moi si tu as une question sur place"   # ni « seul » ni « seule » a deviner
mots = {g["mot"] for f in ("guides.json", "../../guides/guides.json") for g in json.loads((ICI / f).read_text("utf-8"))}
assert not mots - set(PDF), mots - set(PDF)
T = ENVOYE + ECRIT + RATE + INVITER + CONFIRMER + TOUJOURS_PAS + PATIENTER + [PERIME] + list(PDF.values())
assert len(set(ENVOYE)) == 30 and len({re.sub(r"[\w’ ,.!?{}@-]", "", x).strip() for x in ENVOYE}) >= 25
for x in T: assert "—" not in x and len(x) <= 110 and not re.search(r"robot|automat|bot\b|erreur|bloqu|bug|système", x, re.I), x
assert all("{mot}" in x for x in RATE + INVITER + CONFIRMER + TOUJOURS_PAS) and not any("envoyé" in x.lower() for x in RATE + ECRIT)
assert len(set(ECRIT)) >= 24
for x in INVITER + CONFIRMER + TOUJOURS_PAS: assert re.search(r"[ÉéEe]cris-(?:nous|moi) \{mot\}", x) and "@visitedjerba" in x, x
# Guides en anglais (proprietaire, 28/12/2026) : memes roles. Garder « message me {mot} » et « @visitedjerba » dans inviter : l'envoi reconnait l'invitation grace a eux
EN = {k: v.split("\n") for k, v in dict(ecrit="""Check your DMs 😊
I just messaged you 💬
A little message is waiting for you 📩
Have a look at your messages 🌴
It’s in your DMs 😉
I wrote to you in private 💛
Your messages, right now 🌊
Take a peek at your DMs ☀️
Hey, look in your messages 👀
See you in the DMs 🧡
A note for you in private 🐚
You’ve got a message from me 💌
The rest is in your DMs ✨
Let’s chat in private 🤗
Go check your messages 🌺
Your inbox is calling 📬
I sent you a note 💙
Over to your DMs 👉
Private message for you 🌸
Open your messages 🐬
I said hi in private 👋
More in your messages 🙌
Meet me in the DMs 🌞
Tap your messages, I’m there 🙂""", rate="""Message me {mot} and I’ll send it over 😊
Send me {mot} in a private message 🌴
Drop {mot} in my DMs 📩
Just DM me the word {mot} ☀️
One little {mot} in my DMs and it’s yours 💛
Come say {mot} in private 😉""", inviter="""Your {mot} guide is ready 😊 Follow @visitedjerba, then tap the button or message me {mot}
It’s free for my followers 🌴 Follow @visitedjerba, then tap the button or message me {mot}
Just one thing: follow @visitedjerba 😉 Then tap the button or message me {mot}
Already following me? Perfect 🙌 If not, follow @visitedjerba, then tap the button or message me {mot}""").items()}
EN["perime"] = ["Those dates have passed, so here are my handy answers for Djerba"]
for x in sum(EN.values(), []): assert "—" not in x and len(x) <= 110 and not re.search(r"robot|automat|bot\b|error|block|bug|system", x, re.I), x
for x in EN["inviter"]: assert "essage me {mot}" in x and "@visitedjerba" in x, x
assert all("{mot}" in x for x in EN["rate"]) and len(set(EN["ecrit"])) == 24 and not any("sent it" in x.lower() for x in EN["rate"] + EN["ecrit"])
EN["perime"] = EN["perime"][0]
for x in ENVOYE + ECRIT + RATE + INVITER + [PERIME] + list(PDF.values()) + sum(([v] if isinstance(v, str) else v for v in EN.values()), []): assert not re.search(r"\b(on|nous|notre|nos|we|us|our)\b", x, re.I), x   # « je », jamais « on » (proprietaire, 30/12/2026)
REGLES = ["Sous une même publication, ne jamais reprendre une des 20 dernières réponses ni l’emoji de la précédente.", "« Envoyé » seulement après confirmation d’Instagram.", "Refus, doute ou limite : une phrase de « rate » ou rien, et une alerte au propriétaire en privé pour qu’une personne reprenne.",
 "Message privé : la phrase du guide, un emoji, le PDF. Rien d’autre.", "Une vraie question ou une phrase longue : une personne répond.", "Si quelqu’un demande si c’est un robot : ne jamais répondre automatiquement, ne jamais nier. Une personne répond."]
(ICI / "reponses.json").write_text(json.dumps(dict(regles=REGLES, envoye=ENVOYE, ecrit=ECRIT, rate=RATE, inviter=INVITER, confirmer=CONFIRMER, toujours_pas=TOUJOURS_PAS, patienter=PATIENTER, perime=PERIME, emojis=EMOJIS, pdf=PDF, en=EN), ensure_ascii=False, indent=1), "utf-8"); print(len(ENVOYE), len(ECRIT), len(RATE), len(PDF), "OK")
