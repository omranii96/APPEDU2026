#!/usr/bin/env python3
"""Assemble le calendrier écrit à la main (textes/*.txt), le contrôle et l'exporte.
Aucune idée n'est fabriquée ici : le script date, vérifie et met en page.
Usage : python3 construire.py   (code de sortie 1 si un contrôle échoue)

textes/AAAA-MM.txt : une ligne « # lundi » puis 7 lignes, du lundi au dimanche, 11 champs séparés par | :
concept|titre|brief interne|image|mots sur l'image|légende|public|famille|lieu|à filmer|à vérifier
Carrousel : les mots de chaque slide sont séparés par « / », les autres slides restent sans texte."""
import csv, re, sys, glob, unicodedata, datetime as D
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

ICI = Path(__file__).resolve().parent; PACK = ICI.parent/'pack'; T = ICI/'textes'
# plafonds fixés par le propriétaire
MAX_PHOTO, MAX_SLIDE, MAX_REEL, MAX_LEGENDE, MAX_PRATIQUE_PAR_MOIS, MAX_STORY = 5, 15, 7, 150, 1, 15
# publications qui donnent une information utile (toutes les autres font envie, c'est tout)
PRATIQUES = {'2027-01-12','2027-04-27','2027-06-10','2027-07-24'}
def lire(p):
    with open(p, encoding='utf-8-sig') as f: return list(csv.DictReader(f, delimiter=';'))
PUB = dict(vf='voyageurs français', dj='diaspora djerbienne', dt='diaspora tunisienne', co='couples', ph='amateurs photo',
  ha='habitants', ga='gastronomes', vi='voyageurs internationaux', fa='familles', am="groupes d'amis", so='voyageurs solo',
  pr='voyageurs premium', va='voyageurs autonomes', pv='première visite', pb='petits budgets', se='seniors',
  av='anciens visiteurs', cu='amateurs culture', na='amateurs nature', vr='voyageurs responsables',
  vs='voyageurs sur place', fv='futurs visiteurs')
FAM = dict(LE='Luxury Editorial', PP='Pure Photography', IG='Island Guide', FL='Food & Lifestyle', IM='Island Memories',
  IL='Island Live', TD='Travel Diary', HD='Humans of Djerba', TT='This or That', CI='Cinematic Island')
JOURS = 'lun mar mer jeu ven sam dim'.split()
FORMATS = ['Reel','Carrousel','Reel','Photo','Reel','Carrousel','Reel']
LARGE = re.compile(r"île entière|à choisir|hors île|vu d'avion", re.I)  # pas un point précis : hors règle des lieux
VILLAGES = ['houmt souk','midoun','guellala','erriadh','ajim','el may','sedouikech','mahboubine','cedghiane','mellita',
  'aghir','sidi mahrez','séguia','sidi jmour','borj jilij','ras rmel','lagune','el kantara','robbana','taguermess']
RAMADAN = [(D.date(2027,2,8), D.date(2027,3,9)), (D.date(2028,1,28), D.date(2028,2,25))]  # estimations
FETES = {'2027-02-06','2027-02-10','2027-02-17','2027-02-14','2027-02-21','2027-03-03','2027-03-10','2027-05-19','2027-08-11','2028-01-26',
  '2028-02-02','2028-02-09','2028-02-16','2028-02-23','2028-02-24','2028-02-26','2028-02-27','2028-08-02'}
saison = lambda d: 'h' if d.month in (12,1,2) else 'p' if d.month<6 else 'e' if d.month<9 else 'a'
ramadan = lambda d: any(a<=d<=b for a,b in RAMADAN)
HORS_SAISON = {r'\bcigales\b':'e', r'coquelicot':'p', r'canicule':'e', r'cueillette':'ahp', r'amandier':'hp', r'pastèque':'e',
  r'parasol':'pea', r'grenade':'a', r'transats?\b':'pea', r'piscine':'pea', r'figues? de barbarie':'pe', r'flamants?\b':'ha'}
INTERDITS = [r'—|–', r'\bsecrets?\b', r'\bparadis', r'incontournable', r'\bjoyau', r'hors du temps', r'\bmagi(e|que)\b', r'\bpépite',
  r'\bimmersion', r'\bauthentique', r'\bsublime', r'écrin']
EXPLICATIF = r"on explique|explique (pourquoi|comment|à quoi)|on compare|comparatif|l'histoire (de|du|des) |minute par minute|vrai ou faux : |réglementation|dossier"
LEG_INFO = r"\d+ ?(dt|dinars?|euros?|€|h\b|heures?|km|kilomètres)|\btarifs?\b|\bhoraires?\b|\bprix\b|\bréserv(er|ez|e)\b"

def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9 ]+', ' ', s)
VIDES = set('photo photos six images filme avec dans pour sur les des une est que qui son ses leur elle ils elles pas plus puis sans par aux entre tout tous toute deux trois meme djerba ile'.split())
toks = lambda s: {w for w in norm(s).split() if w not in VIDES and len(w)>2}
mots = lambda s: len(re.findall(r"[\wÀ-ÿ]+(?:['’-][\wÀ-ÿ]+)*", s))

def feed():
    C = {c['concept_id']: c for c in lire(PACK/'02_Referentiel_240_concepts.csv')}
    P = {r['date']: r for r in lire(PACK/'03_Calendrier_feed_2027_2028.csv')}
    R, err = [], []
    for f in sorted(glob.glob(str(T/'202*.txt'))):
        for n, l in enumerate(open(f, encoding='utf-8'), 1):
            l = l.rstrip('\n'); ou = f'{Path(f).name}:{n}'
            if not l.strip(): continue
            if l[0]=='#': d = D.date.fromisoformat(l[2:12]); continue
            p = [x.strip() for x in l.split('|')]; pk = P.get(d.isoformat())
            if len(p)!=11 or not pk or p[6] not in PUB or p[7] not in FAM: err.append(f'{ou} : {len(p)} champs, date {d}, codes {p[6:8]}'); d += D.timedelta(1); continue
            c, titre, idee, image, mi, leg, pub, fam, lieu, film, ver = p; cid = f'VD-{int(c):03d}'
            if ver=='-': ver = 'Droits des images et lieu exact'
            # une légende qui raconte une scène doit coller à ce qui a vraiment été filmé
            recit = re.search(r"\b(il|elle|ils|elles|on) (a|ont|l'a|s'est|est|avait|n'a|habite|connaît|compte|cuisine)\b", leg, re.I)
            note = f"À filmer : {film}. À vérifier : {ver}." + (' Légende à changer si la scène filmée est différente.' if recit else '')
            R.append(dict(date=d.isoformat(), jour=JOURS[d.weekday()], id=f'F-{d:%Y%m%d}', format=FORMATS[d.weekday()],
              concept_id=cid, concept=C[cid]['concept'], titre_de_travail=titre, image=image, mots_image=mi, legende=leg, idee=idee,
              public=PUB[pub], famille=FAM[fam], lieu='à choisir' if lieu.lower()=='à choisir' else lieu,
              pratique='oui' if d.isoformat() in PRATIQUES else 'non', a_filmer_ou_chercher=film, a_verifier=ver, note_interne=note,
              axe_mensuel=pk['axe_mensuel'], statut='IDEE', publication='NON_AUTORISEE', _src=ou))
            if pk['format']!=R[-1]['format'] or pk['id']!=R[-1]['id']: err.append(f'{ou} : format ou id différent du pack')
            d += D.timedelta(1)
    return R, err, C, P

CADRES = dict(vague='Vague', arche='Arche', couleur='Couleur', tirage='Tirage', timbre='Timbre', pellicule='Pellicule', reel='Reel'); PLEIN = 'Photo pleine'
def cadrer(R):
    """Un post sur six porte un cadre de la charte (gabarits/cadres.py). Tous les autres sont en photo ou video pleine, avec le petit logo."""
    tous = R; R = tous[2::6]
    for r in tous: r['cadre'], r['fond'] = PLEIN, 'aucun'
    SUJET = [('pellicule', r"archive|autrefois|ancienne? photo|photos? anciennes?|19[0-8]\d|grand-mère|grand-père"), ('arche', r"\bportes?\b|\barches?\b|mosquée|menzel|houch|voûte|coupole|minaret"),
             ('couleur', r"couleur|\bbleus?\b|\brose\b|\bocre\b|\bblancs?\b|turquoise"), ('timbre', r"saison|printemps|automne|carte postale|village"), ('tirage', r"\bamis\b|bande|souvenir|voyage|famille|retour")]
    TOUR = ['vague', 'tirage', 'vague', 'timbre', 'vague', 'arche']; COUL = ['chaux', 'vague', 'or', 'encre', 'corail']; t = c = 0; avant = None; suite = 0
    for r in R:
        if r['format'] == 'Reel': r['cadre'], r['fond'] = CADRES['reel'], ('vague' if int(r['date'][-2:]) % 3 == 0 else 'encre'); continue
        s = (r['titre_de_travail'] + ' ' + r['image']).lower(); k = next((k for k, m in SUJET if re.search(m, s)), None)
        if k == 'couleur' and r['format'] == 'Photo': k = None
        if not k or k == avant: k = TOUR[t % len(TOUR)]; t += 1
        if k == avant: k = TOUR[t % len(TOUR)]; t += 1
        avant = k; r['cadre'] = CADRES[k]; choix = [x for x in COUL if not (k in ('tirage', 'timbre', 'arche') and x == 'chaux')]
        r['fond'] = 'encre' if k == 'pellicule' else 'la couleur du mot' if k == 'couleur' else choix[c % len(choix)]; c += 1

def controler(R, err, C, P):
    ok = True
    def test(nom, pb, detail=None):
        """pb = liste des problèmes ; vide = réussi"""
        nonlocal ok; ok &= not pb
        print(('ÉCHEC ' if pb else 'OK    ')+nom+(f' : {len(pb)} → {pb[:40]}' if pb else f' : {detail}' if detail is not None else ''))
    dt = lambda r: D.date.fromisoformat(r['date'])
    test('lecture des textes', err)
    test('728 créneaux sur les dates du pack', [] if len(R)==728 and {r['date'] for r in R}==set(P) else [len(R)])
    fm = Counter(r['format'] for r in R); test('416 Reels, 208 carrousels, 104 photos', [] if fm==Counter(Reel=416,Carrousel=208,Photo=104) else [fm])
    # --- plafonds de texte
    test(f'photo : aucun mot ou {MAX_PHOTO} au plus', [(r['date'],r['mots_image']) for r in R if r['format']=='Photo' and mots(r['mots_image'])>MAX_PHOTO])
    test(f'carrousel : {MAX_SLIDE} mots au plus par slide, 2 slides avec texte au plus', [(r['date'],r['mots_image']) for r in R if r['format']=='Carrousel'
      and (max(map(mots, r['mots_image'].split(' / ')))>MAX_SLIDE or len(r['mots_image'].split(' / '))>2)])
    test(f'Reel : {MAX_REEL} mots au plus', [(r['date'],r['mots_image']) for r in R if r['format']=='Reel' and mots(r['mots_image'])>MAX_REEL])
    test(f'légende : présente, {MAX_LEGENDE} signes au plus, une seule ligne', [(r['date'],len(r['legende'])) for r in R if not 3<=len(r['legende'])<=MAX_LEGENDE])
    test('légende : ni prix, ni horaire, ni chiffre pratique', [(r['date'],r['legende']) for r in R if re.search(LEG_INFO, r['legende'], re.I) and r['pratique']=='non'])
    test('légende : pas de liste (3 phrases courtes au plus)', [(r['date'],r['legende']) for r in R if len(re.findall(r'[.!?…]+(?:\s|$)', r['legende']))>4 or ';' in r['legende'] or '•' in r['legende']])
    test('légende différente du titre, du brief et des mots de l’image', [r['date'] for r in R if norm(r['legende']) in (norm(r['titre_de_travail']),norm(r['mots_image'])) or norm(r['legende']) in norm(r['idee'])])
    pm = Counter(r['date'][:7] for r in R if r['pratique']=='oui'); test(f'{MAX_PRATIQUE_PAR_MOIS} contenu pratique par mois au plus', [k for k,v in pm.items() if v>MAX_PRATIQUE_PAR_MOIS], f'{sum(pm.values())} sur 24 mois')
    test('aucun sujet explicatif', [(r['date'],m[0]) for r in R if (m:=re.search(EXPLICATIF, r['titre_de_travail']+' '+r['idee'], re.I)) and r['pratique']=='non'])
    # --- écriture
    for k in ('idee','titre_de_travail','image','legende'):
        test(f'« {k} » toutes différentes', [x for x,n in Counter(norm(r[k]) for r in R).items() if n>1], len({norm(r[k]) for r in R}))
    x = Counter(norm(r['mots_image']) for r in R if r['mots_image']); test('mots sur l’image jamais repris', [k for k,n in x.items() if n>1])
    champs = ('titre_de_travail','idee','image','mots_image','legende')
    test('aucun mot ni tiret interdit', [(r['date'],m) for r in R for m in INTERDITS if re.search(m,' '.join(r[k] for k in champs),re.I)])
    test('titres de 2 à 11 mots', [(r['date'],r['titre_de_travail']) for r in R if not 2<=mots(r['titre_de_travail'])<=11])
    test('brief d’au moins 80 signes', [r['date'] for r in R if len(r['idee'])<80])
    q = sum('?' in r['legende'] for r in R); test('moins de 20 % de légendes en question', [q] if q>145 else [], q)
    # --- identité
    F = [r for r in R if r['format']!='Reel']; test('chaque post a son cadre et son fond', [r['date'] for r in R if not r.get('cadre') or not r.get('fond')], dict(Counter(r['cadre'] for r in F)))
    test('cadres occasionnels : un post sur cinq au plus, jamais deux de suite', [R[i]['date'] for i in range(1,len(R)) if PLEIN not in (R[i]['cadre'],R[i-1]['cadre'])] or [n for n in [sum(r['cadre']!=PLEIN for r in R)] if n*5 > len(R)])
    # --- rotation
    test('jamais plus de 2 fois la même famille de suite', [R[i]['date'] for i in range(2,728) if R[i]['famille']==R[i-1]['famille']==R[i-2]['famille']])
    test('jamais 3 fois le même public de suite', [R[i]['date'] for i in range(2,len(R)) if R[i]['public']==R[i-1]['public']==R[i-2]['public']])
    lieux = lambda r: [] if LARGE.search(r['lieu']) else [v for v in VILLAGES if v in r['lieu'].lower()]
    test('jamais plus de 2 posts au même endroit en 7 jours', [(v,r['date']) for i,r in enumerate(R) for v in lieux(r)
      if sum(v in lieux(x) for x in R[max(0,i-6):i+1])>2])
    test('même concept jamais deux fois en 7 jours', [(R[i]['date'],R[j]['date'],R[i]['concept_id']) for i in range(len(R)) for j in range(i+1,min(i+7,len(R))) if R[i]['concept_id']==R[j]['concept_id'] and not (R[i]['concept_id']=='VD-166' and R[i]['date'][5:7] in ('06','07','08'))], 'sauf l’éclipse, suivie de près en juin et août')
    test('fêtes musulmanes et Ramadan : « date à confirmer »', [d for r in R for d in [r['date']] if (d in FETES or re.search(r'ramadan|\baïd\b|mouled|rupture du jeûne', (r['idee']+r['legende']).lower())) and 'confirmer' not in r['a_verifier'].lower()])
    test('lieux hors île annoncés dans le champ lieu', [r['date'] for r in R if re.search(r'sahara|désert tunisien|montréal|lyon\b|à paris', (r['idee']+r['legende']).lower()) and not re.search('hors|avion|entière', r['lieu'].lower())])
    print('À LIRE saison :', [(r['date'],m) for r in R for m,s in HORS_SAISON.items() if re.search(m,(r['titre_de_travail']+' '+r['idee']+' '+r['image']).lower()) and saison(dt(r)) not in s])
    cc = Counter(r['concept_id'] for r in R); info = {f'VD-{i:03d}' for i in range(186,206)}
    print('concepts présents dans le feed :', len(cc), 'sur 240 | absents :', ' '.join(c for c in C if c not in cc))
    # --- quasi-doublons
    for nom, champ, s1, s2 in (('briefs','idee',.35,.62),('légendes','legende',.6,.75)):
        N = [norm((r['titre_de_travail']+' ' if champ=='idee' else '')+r[champ]) for r in R]; K = [toks(n) for n in N]; pp = []
        for i in range(len(R)):
            for j in range(i+1,len(R)):
                u = K[i]|K[j]; ja = len(K[i]&K[j])/len(u) if u else 0
                if ja>.16: pp.append((round(ja,2), round(SequenceMatcher(None,N[i],N[j],autojunk=False).ratio(),2), R[i]['date'], R[j]['date']))
        pp.sort(reverse=True); test(f'{nom} : aucune paire trop proche', [x for x in pp if x[0]>s1 or x[1]>s2], 'plus proches (mots communs, lettres) '+str(pp[:6]))
    sans = Counter(r['format'] for r in R if not r['mots_image'])
    print('sans aucun mot sur l’image :', dict(sans), '| longueur moyenne des légendes :', round(sum(len(r['legende']) for r in R)/728), 'signes, max', max(len(r['legende']) for r in R))
    print('familles :', dict(Counter(r['famille'] for r in R))); print('publics :', dict(Counter(r['public'] for r in R)))
    print('lieux :', dict(Counter(r['lieu'] for r in R).most_common(12)))
    return ok

NOM = dict(S='SERVICE', E='EDITORIAL', C='COMMUNAUTE')
def stories(R):
    li = [l.rstrip('\n').split('|') for l in open(T/'stories-idees.txt', encoding='utf-8') if l.strip() and l[0]!='#']
    assert all(len(l)==7 for l in li), [l for l in li if len(l)!=7]
    dat = {}
    for l in open(T/'stories-datees.txt', encoding='utf-8'):
        if l.strip() and l[0]!='#': p = l.rstrip('\n').split('|'); assert len(p)==6, p; dat[p[0],p[1]] = p[2:]
    vu, nb, out = {}, Counter(), []; jf = {r['date']: r for r in R}
    for s in lire(PACK/'04_Calendrier_stories_2027_2028.csv'):
        d = D.date.fromisoformat(s['date']); t = {v:k for k,v in NOM.items()}[s['type']]; j = str(d.isoweekday())
        def ajoute(c, idee, inter, cond, origine):
            out.append(dict(date=s['date'], jour=JOURS[d.weekday()], slot=s['slot'], id=f"S-{d:%Y%m%d}-{s['slot']}", type=s['type'],
              concept_id=f'VD-{int(c):03d}' if c else '', idee=idee, mots_image=idee if t=='C' and c and int(c)!=138 else 'une ligne utile' if t=='S' else '',
              interaction=inter, condition=cond, axe_mensuel=s['axe_mensuel'], lien_feed=s['lien_feed'], origine=origine, statut='IDEE', publication='NON_AUTORISEE'))
        if (s['date'],s['slot']) in dat: ajoute(*dat[s['date'],s['slot']], 'date fixe'); continue
        # la communauté se repose deux ou trois jours par semaine : on ne pose pas de question pour remplir
        if t=='C' and int(j) in ((2,6) if d.isocalendar()[1]%2 else (1,4,7)):
            ajoute('', 'aucune', 'aucune', 'Rien à publier, sauf photo ou message reçu à partager', 'repos'); continue
        def va(l):
            if l[0]!=t or not (l[2]=='*' or j in l[2]): return False
            if l[1]=='r': return ramadan(d)
            if ramadan(d) and re.search(r'café|déjeun|brik|beignet|glace|matin.*mang|mangé|harissa|pain|sucré|datte|confiture|figue', l[4], re.I): return False
            return l[1]=='*' or saison(d) in l[1]
        fc = int(jf[s['date']]['concept_id'][3:]) if s['date'] in jf else 0
        cand = [(vu.get(i, D.date(2000,1,1)), nb[i], i) for i,l in enumerate(li) if va(l) and int(l[3])!=fc]
        i = min(cand)[2]; vu[i] = d; nb[i] += 1; ajoute(*li[i][3:], 'rotation')
    return out, li, dat

def controler_stories(S, li, dat):
    ecrites = {l[4] for l in li}|{v[1] for v in dat.values()}; util = {s['idee'] for s in S}-{'aucune'}
    print(f'\nStories : {len(S)} lignes, {len(util)} idées distinctes utilisées sur {len(ecrites)} écrites, {sum(s["idee"]=="aucune" for s in S)} créneaux « aucune »')
    pb = []
    if len(S)!=2193: pb.append('nombre de lignes')
    if max(Counter(s['date'] for s in S).values())>3: pb.append('plus de 3 par jour')
    if len(util)<150: pb.append('moins de 150 idées')
    pb += [s['mots_image'] for s in S if mots(s['mots_image'])>MAX_STORY]
    pb += [x for x in ecrites if any(re.search(m,x,re.I) for m in INTERDITS)]
    dern = {}; ec = {}
    for s in S:
        if s['idee']!='aucune' and s['origine']=='rotation':
            d = D.date.fromisoformat(s['date'])
            if s['idee'] in dern: ec.setdefault(s['type'],[]).append(((d-dern[s['idee']]).days, s['date'], s['idee'][:40]))
            dern[s['idee']] = d
    for t in NOM.values(): print('  ', t, ': écart le plus court entre deux passages', min(ec[t])); 
    if min(ec['EDITORIAL'])[0]<10 or min(ec['COMMUNAUTE'])[0]<14: pb.append('idée revenue trop vite')
    print('   jamais utilisées :', [x[:50] for x in ecrites-util]); print('ÉCHEC Stories '+str(pb[:8]) if pb else 'OK    Stories'); return not pb

def ecrire_csv(p, L):
    with open(p,'w',encoding='utf-8-sig',newline='') as f:
        w = csv.DictWriter(f, [k for k in L[0] if k[0]!='_'], delimiter=';', extrasaction='ignore'); w.writeheader(); w.writerows(L)

def classeur(R, S, nbs):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter as L
    wb = Workbook(); ws = wb.active; ws.title = 'Lisez-moi'
    tx = [('Visit Djerba : calendrier 2027 et 2028',1),('',0),
      ('La photo raconte, en grand. Un cadre de temps en temps. Le texte se fait tout petit.',1),
      ('Mots sur l’image : vide le plus souvent. Quand la case est vide, on n’écrit rien.',0),
      ('Carrousel : les mots de la première slide, puis « / » s’il y en a sur une autre. Toutes les autres slides restent sans texte.',0),
      ('Légende : prête à relire, une ou deux phrases courtes. Si la scène filmée est différente, on change la légende.',0),
      ('Brief interne et note interne : pour nous seulement. Ils ne sont jamais publiés.',0),('',0),
      ('Ce sont des idées, pas des faits',1),
      ('Rien n’a été filmé, vérifié ou publié. On ne garde que ce qui existe vraiment.',0),
      ('Ramadan, Aïd et Mouled : dates estimées, à confirmer selon la lune.',0),
      ('S’il manque une image, un droit ou un accord, on reporte. On ne remplit pas pour remplir.',0),('',0),
      ('La semaine',1),('Lundi évasion, mardi carrousel, mercredi cuisine, jeudi photo, vendredi expérience, samedi carrousel, dimanche émotion.',0),
      ('728 posts : 416 Reels, 208 carrousels, 104 photos. Un post par jour.',0),
      (f'Stories : 3 par jour au plus, {nbs} idées écrites qui tournent selon la saison et le jour. « aucune » veut dire : on se tait ce jour-là.',0),('',0),
      ('Pour changer une idée : modifier la ligne dans le dossier textes, puis relancer construire.py.',0),
      ('Tout est à IDEE et NON_AUTORISEE. Seule une validation humaine peut changer ça.',0)]
    for i,(t,g) in enumerate(tx,1):
        c = ws.cell(i,1,t); c.font = Font(name='Arial', size=16 if i==1 else 11, bold=bool(g), color='003344'); c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.column_dimensions['A'].width = 115; ws.sheet_view.showGridLines = False
    TIT = dict(date='Date',jour='Jour',id='Identifiant',format='Format',concept_id='N° concept',titre_de_travail='Titre de travail',image='Image',
      mots_image='Mots sur l’image',legende='Légende',idee='Brief interne',public='Public',famille='Famille',lieu='Lieu',note_interne='Note interne',
      pratique='Pratique',axe_mensuel='Thème du mois',statut='Statut',publication='Publication',slot='Story',type='Type',interaction='Interaction',
      condition='Condition',cadre='Cadre',fond='Couleur du cadre',lien_feed='Post du jour',origine='Origine')
    W = dict(date=12,jour=6,format=11,titre_de_travail=28,image=30,mots_image=24,legende=44,idee=52,note_interne=44,condition=42,public=18,
      famille=17,lieu=18,axe_mensuel=22,publication=17,id=15,type=15,slot=7,pratique=9)
    CO = dict(Reel='DCEBF1',Carrousel='F8EBCD',Photo='E5EFE3',SERVICE='DCEBF1',EDITORIAL='F8EBCD',COMMUNAUTE='E5EFE3')
    fin = Side(style='thin', color='D9D9D9')
    def feuille(nom, rows, cols, gel):
        w = wb.create_sheet(nom); w.append([TIT[c] for c in cols])
        for c in w[1]: c.font=Font(name='Arial',size=10,bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='003344'); c.alignment=Alignment(vertical='center',wrap_text=True)
        w.row_dimensions[1].height = 28
        f=Font(name='Arial',size=10); fb=Font(name='Arial',size=10,bold=True); g=Font(name='Arial',size=9,color='777777'); al=Alignment(wrap_text=True,vertical='top'); bo=Border(bottom=fin)
        for r in rows:
            w.append([D.date.fromisoformat(r[c]) if c=='date' else int(r[c]) if c=='slot' else r[c] for c in cols]); n=w.max_row
            for c,k in zip(w[n],cols):
                c.font = fb if k in('legende','mots_image') else g if k in('idee','note_interne') and nom!='Stories' else f; c.alignment=al; c.border=bo
                if k=='date': c.number_format='DD/MM/YYYY'
                if k in ('format','type'): c.fill=PatternFill('solid',fgColor=CO[r[k]])
            w.row_dimensions[n].height = 13.5*max(1, max(-(-len(str(r[k]))*1.15//W.get(k,14)) for k in cols if k!='date'))+4
        for i,k in enumerate(cols,1): w.column_dimensions[L(i)].width = W.get(k,14)
        w.freeze_panes = w.cell(2,gel); w.auto_filter.ref = w.dimensions
        w.page_setup.orientation='landscape'; w.page_setup.fitToHeight=0; w.sheet_properties.pageSetUpPr.fitToPage=True; w.print_title_rows='1:1'
    cf = ['date','jour','format','cadre','fond','image','mots_image','legende','lieu','titre_de_travail','idee','note_interne','public','famille','pratique','axe_mensuel','concept_id','id','statut','publication']
    for a in ('2027','2028'): feuille(a, [r for r in R if r['date'][:4]==a], cf, 4)
    feuille('Stories', S, ['date','jour','slot','type','idee','mots_image','interaction','condition','lien_feed','axe_mensuel','concept_id','origine','id','statut','publication'], 5)
    wb.save(ICI/'calendrier.xlsx')

if __name__ == '__main__':
    R, err, C, P = feed(); cadrer(R); ok = controler(R, err, C, P)
    S, li, dat = stories(R); ok2 = controler_stories(S, li, dat)
    ecrire_csv(ICI/'feed.csv', R); ecrire_csv(ICI/'stories.csv', S); classeur(R, S, len({l[4] for l in li}|{v[1] for v in dat.values()}))
    print('\nRÉSULTAT :', 'tous les contrôles passent' if ok and ok2 else 'des contrôles échouent'); sys.exit(0 if ok and ok2 else 1)
