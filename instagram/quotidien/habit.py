"""L'habillage des stories (proprietaire, 30/12/2026 : « inspire-toi de ca pour le format, l'espacement, les decors, avec notre charte »).
Lettres fines et espacees, une colonne reguliere, un ciel de nuit qui s'ouvre sur la vraie photo. Rien n'est repris de personne : nos photos, notre logo, nos couleurs, nos polices, notre mascotte.
Rien d'important dans les 240 px du haut ni les 300 px du bas : Instagram y pose ses boutons."""
import fonds as F, style as Y
from modeles import bloc, e
N, I, J, R = Y.N, Y.I, Y.J, Y.R; PAYS = Y.V2 / "drapeaux/pays"
CSS = f"""<style>.t{{font:640 80px/1 A;font-stretch:125%;letter-spacing:.09em;margin-right:-.09em;text-transform:uppercase;white-space:nowrap;color:{J}}}.s{{font:520 26px/1.2 A;font-stretch:125%;letter-spacing:.2em;text-transform:uppercase;white-space:nowrap}}
.v{{font:640 40px/1 A;font-stretch:125%;letter-spacing:.07em;text-transform:uppercase}}.p{{background:{J};color:{N};border-radius:10px;font-weight:700;text-shadow:none!important}}.f{{border-top:1.5px solid {I}42}}.n{{font-variant-numeric:tabular-nums}}</style>"""
def decor(f, fin=1300, cadre="50% 50%"):
    """Sous le texte, la photo devient un ciel de nuit : floue et bleutee. Sous « fin », elle reprend toute sa nettete et ses couleurs. Jamais un aplat."""
    a, b = max(300, fin - 160), fin + 190; cl = F.clarte(f); o = [min(.95, x + max(0, cl - 95) / 700) for x in ((.62, .5, .42) if '/v-' in str(f) else (.76, .64, .54))]; h = lambda x: f"{round(x * 255):02X}"
    nom = str(f).rsplit('/', 1)[-1][:-4]; z = 7 if nom.startswith('v-') else 20; lieu = '<div class="a s" style="left:0;right:0;top:600px;text-align:center;font-size:19px;color:#F7F7F2">Le Sahara · In the Sahara</div>' if nom in F.SAHARA else ''   # un film doit rester lisible sous le texte
    return (Y.photo(f, cadre) + f'<div class=a style="inset:0;overflow:hidden;-webkit-mask-image:linear-gradient(#000 {a}px,#0000 {b}px)"><div class=a style="inset:-60px;background:url(file://{f}) {cadre}/cover;filter:blur({z}px) saturate(1.6)"></div></div>'
        f'<div class=a style="inset:0;background:linear-gradient({N}{h(o[0])},{N}{h(o[1])} {a // 2}px,{N}{h(o[2])} {a}px,{N}00 {b + 60}px)"></div><div class=a style="left:0;right:0;bottom:0;height:620px;background:linear-gradient({N}00,{N}99 45%,{N}B8)"></div>'
        + lieu + "<style>.g,.k,.t,.s,.v,b,span,div{text-shadow:0 1px 8px #051F2F99}</style>")
def tete(fr, en, date="", y=236):
    """Logo, titre espace, anglais, date en pastille : tout au centre."""
    z = min(88, int(930 / (.90 * len(fr))))
    return CSS + Y.logo(f"left:488px;top:{y}px", 104) + bloc(f'<div class=t style="font-size:{z}px">{e(fr)}</div><div class=s style="margin-top:16px;margin-right:-.2em">{e(en)}</div>' + (f'<div style="margin-top:22px"><span class=p style="display:inline-block;padding:7px 26px 9px;font-size:28px">{e(date)}</span></div>' if date else ""), f"left:0;right:0;top:{y + 150}px;text-align:center;color:{I}")
def pays(ville):
    """Le drapeau du pays, seulement quand la ville est connue : jamais devine."""
    c = next((c for c, V in VILLES.items() if any(ville.lower().startswith(v) for v in V)), None); return PAYS / f"{c}.svg" if c else None
def drapeau(ville, z):
    f = pays(ville); return f'<img src="file://{f}" style="width:{z}px;height:{z}px;border-radius:50%;flex:none">' if f else f'<i style="width:{z}px;flex:none"></i>'
VILLES = {"fr": "paris lyon marseille nice nantes toulouse bordeaux strasbourg lille mulhouse montpellier brest metz deauville beauvais orly toulon".split(), "tn": "tunis djerba tozeur monastir sfax enfidha hammamet gafsa tabarka gab".split(),
 "de": "berlin munich düsseldorf dusseldorf duesseldorf francfort frankfurt hambourg cologne stuttgart hanovre leipzig nuremberg brême".split(), "be": "bruxelles liège liege charleroi ostende anvers".split(), "lu": ["luxembourg"], "ch": "genève geneve zurich bâle bale basel".split(),
 "gb": "londres london manchester birmingham édimbourg gatwick".split(), "it": "rome milan bologne naples napoli palerme venise turin vérone bergame catane".split(), "es": "madrid barcelone valence malaga".split(), "pt": "lisbonne porto".split(), "nl": "amsterdam rotterdam eindhoven".split(),
 "pl": "varsovie katowice cracovie poznan wroclaw gdansk".split(), "cz": "prague ostrava brno".split(), "at": ["vienne"], "gr": ["ath"], "mt": ["malte"], "hu": ["budapest"], "ro": ["bucarest"], "rs": ["belgrade"], "tr": "istanbul antalya izmir".split(), "sa": "médine medine djeddah jeddah riyad".split(),
 "ae": "dubaï dubai abu abou".split(), "qa": ["doha"], "eg": ["le caire"], "ma": "casablanca rabat marrakech".split(), "dz": "alger oran constantine annaba".split(), "ly": "tripoli benghazi misrata mitiga sebha".split(), "jo": ["amman"], "mr": ["nouakchott"], "sn": "dakar diass".split(),
 "ci": ["abidjan"], "ne": ["niamey"], "ml": ["bamako"], "gn": ["conakry"], "ca": ["montréal", "montreal"], "ie": ["dublin"], "se": "stockholm göteborg".split(), "dk": ["copenhague"], "no": ["oslo"], "ru": ["moscou"]}
