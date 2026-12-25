import csv,json,datetime as dt,collections,pathlib
P=pathlib.Path(__file__).parent
raw=json.loads((P/'concepts_raw.json').read_text())
def group(i):
    for limit, name in [(25,'Évasion et paysages'),(50,'Gastronomie et lifestyle'),(75,'Expériences et activités'),(95,'Hébergement et art de vivre'),(120,'Guides et bons plans'),(145,'Communauté et nostalgie'),(170,'Culture et patrimoine'),(185,'Nature et environnement'),(205,'Infos utiles et actualités'),(240,'Formats interactifs')]:
        if i<=limit: return name
def format_primary(i,f):
    f=f.lower()
    if 'story' in f:return 'Story'
    if f=='photo':return 'Photo'
    if f in ('carrousel','guide','carte','infographie','comparatif','checklist','itinéraire','quiz'):return 'Carrousel'
    if any(w in f for w in ('reel','vidéo','interview','reportage','asmr','témoignage','portrait')):return 'Reel'
    return 'Reel' if i in (121,122,124,131,139,143,150,156,165,220,223,225,228,229,233,234,235,236,237) else 'Carrousel'
groups=list(dict.fromkeys(group(i) for i in range(1,241)))
# Tous les sujets restent dans le référentiel ; adaptation possible du format uniquement si le brief le justifie.
photoadapt={1,4,8,12,14,18,20,21,23,26,30,31,34,37,40,42,45,48,59,60,66,68,71,73,76,77,78,82,85,91,93,94,95,126,131,138,140,146,147,148,149,150,151,154,158,159,160,161,162,164,165,169,170,171,172,174,175,177,178,180,182,183,184,185,201,220,224,227,235,239}
sensitive={38:'Ramadan : dates locales à confirmer; ne jamais publier à date figée.',109:'Vent/conditions et sécurité actualisés; aucune recommandation de baignade non vérifiée.',119:'Numéros officiels vérifiés avant publication.',150:'Vérifier droits de la fresque et du photographe.',154:'Horaires, accès, respect du lieu et contexte sourcés.',155:'UNESCO : bien en série, pas toute l’île indistinctement.',186:'Météo vérifiée et horodatée.',187:'Prévision actualisée.',188:'Source température mer vérifiée, sinon omettre.',189:'Vent et sécurité actualisés.',190:'Annonce compagnie/aéroport officielle requise.',191:'Programme commercial officiel vérifié.',192:'Tarif disponible, date/conditions, jamais garantir.',195:'Agenda sourcé, vérifié le jour même.',196:'Dates officielles confirmées.',199:'Garde confirmée auprès source officielle/date/heure; sinon ne pas afficher.',200:'Sources publiques et horaires vérifiés; aucun contournement.',203:'Calcul local documenté ou source officielle.',204:'Taux horodaté et source officielle.',211:'Ticket/menu autorisé, prix daté.',214:'Prix réels datés, contingences et limites budget.',223:'À réserver à décembre; ne pas déclencher avant.',230:'Adresses et tarifs vérifiés.',238:'Consentement représentants légaux, pas de données enfant.'}
dynamic=set(range(186,206))|{29,32,33,38,47,49,52,55,56,57,62,63,64,65,69,72,77,79,80,82,83,86,89,90,93,96,97,98,99,100,101,102,103,104,105,106,108,109,110,111,112,113,114,115,116,117,118,119,120,142,146,154,155,181,193,201,211,214,219,221,230,233}
templates={
groups[0]:'Pure Photography / Cinematic Island',groups[1]:'Food & Lifestyle',groups[2]:'Travel Diary / Cinematic Island',groups[3]:'Luxury Editorial / Travel Diary',groups[4]:'Island Guide',groups[5]:'Island Memories / Humans of Djerba',groups[6]:'Island Guide / Humans of Djerba',groups[7]:'Cinematic Island / Pure Photography',groups[8]:'Island Live',groups[9]:'This or That / Travel Diary'}
aud={groups[0]:['voyageurs français','diaspora','couples','amateurs photo'],groups[1]:['habitants','diaspora tunisienne','gastronomes','voyageurs internationaux'],groups[2]:['familles','couples','groupes d’amis','voyageurs solo'],groups[3]:['voyageurs premium','couples','familles','voyageurs autonomes'],groups[4]:['première visite','familles','petits budgets','seniors'],groups[5]:['diaspora djerbienne','habitants','anciens visiteurs','diaspora tunisienne'],groups[6]:['amateurs culture','habitants','voyageurs internationaux','familles'],groups[7]:['amateurs nature','amateurs photo','familles','voyageurs responsables'],groups[8]:['habitants','voyageurs sur place','diaspora','futurs visiteurs'],groups[9]:['habitants','anciens visiteurs','amis','futurs visiteurs']}
angles={
groups[0]:['moment immersif : un plan d’ouverture et une sensation réelle, sans superlatif','repérage d’un lieu distinct, avec heure et lumière observées','contraste de saison ou de moment, mêmes conditions seulement si documentées','un détail naturel et un contexte local que l’image seule ne raconte pas','récit visuel à hauteur de visiteur, sans artifices'],
groups[1]:['du geste à la dégustation, avec vrai savoir-faire','portrait d’une personne consentante et ce qu’elle fait différemment','focus sur un ingrédient ou une technique, source locale','choix pratique : prix/horaires seulement s’ils sont datés','souvenir authentiquement raconté, zéro anecdote inventée'],
groups[2]:['montrer la vraie expérience et ses conditions d’accès','une demi-journée réaliste, durée et sécurité confirmées','point de vue d’un participant consentant, pas une publicité','alternative calme ou météo, explicitement vérifiée','comparaison de deux façons de vivre l’activité, sans classement inventé'],
groups[3]:['l’ambiance et le détail architectural d’un lieu autorisé','une journée vécue plutôt qu’une fiche commerciale','comparaison selon le profil, prix et services datés','le côté pratique : distance, accès et conditions vérifiées','instant de calme, laisser respirer le visuel'],
groups[4]:['itinéraire concret avec carte, étapes, temps, alternatives et sources','comparatif par besoin réel avec critères vérifiables','checklist actionnable et exceptions expliquées','erreur fréquente + solution, informations datées','guide adapté à une contrainte précise : accès, météo, budget ou fatigue'],
groups[5]:['souvenir apporté et authentifié par un abonné, consentement écrit','photo ou archive commentée avec date/lieu établis','conversation sincère et réponse utile aux contributions','mini-portrait vivant d’une personne réelle, pas de stéréotype','un retour sur les réponses de la communauté, chiffres réels uniquement'],
groups[6]:['objet ou geste expliqué par une source locale','visite contextualisée, une information peu connue vérifiée','avant/après seulement avec dates, lieux et droits prouvés','itinéraire de découverte respectueux des accès et pratiques','portrait d’un détenteur de savoir-faire avec accord'],
groups[7]:['observation à distance, contexte saisonnier sans promesse de présence','une séquence sonore authentique, aucun dérangement','une espèce ou pratique expliquée via une source crédible','évolution du paysage documentée sur deux dates','un geste de tourisme responsable, sans moralisation'],
groups[8]:['information actionnable, horodatage et lien officiel','vérifier le changement depuis la dernière édition, ne rien inventer','conseil de terrain et alternative seulement si confirmés','édition du week-end : utile aujourd’hui ou reportée','mise à jour courte, une source et validité explicite'],
groups[9]:['choix réellement distinct et résultat rendu ensuite à la communauté','jeu de reconnaissance avec réponse sourcée, pas engagement bait','petit défi accessible et sans faux témoignage','comparatif documenté lié à une situation concrète','question dont les réponses orientent un futur sujet réel']}
months2027=['Djerba hors saison','Escapades à deux','Printemps et traditions','Préparer les vacances','Premières baignades, si conditions adaptées','Avant la haute saison','Été vécu sur l’île','Retour de la diaspora','Prolonger l’été','Patrimoine et gastronomie','Savoir-faire et récoltes','Souvenirs de l’année']
months2028=['Une île à vivre toute l’année','Expériences en duo','Gastronomie et rencontres','Secrets partagés par les habitants','Plein air et nature','Plages et activités','Vacances entre amis','Djerba en famille','Loin de la foule','Villages autrement','Portraits et traditions','Retour sur les découvertes de 2028']
# Bias saisonnier : il n'est pas une prédiction d'actualité ni une promesse de présence d'une espèce.
monthly=[(4,5,6),(0,3,5),(1,6,7),(4,2,6),(0,2,7),(0,2,3),(0,1,2),(5,1,4),(0,7,3),(6,1,4),(6,7,1),(5,6,1)]
def family(g,f,idx):
    if f=='Photo':return 'Pure Photography' if idx%3 else ('Island Memories' if g==groups[5] else 'Luxury Editorial')
    if f=='Story':return 'Island Live' if g==groups[8] else 'This or That'
    if f=='Carrousel':return {'Évasion et paysages':'Island Guide','Gastronomie et lifestyle':'Food & Lifestyle','Expériences et activités':'Island Guide','Hébergement et art de vivre':'Luxury Editorial','Guides et bons plans':'Island Guide','Communauté et nostalgie':'Island Memories','Culture et patrimoine':'Island Guide','Nature et environnement':'Island Guide','Infos utiles et actualités':'Island Live','Formats interactifs':'This or That'}[g]
    return {groups[0]:'Cinematic Island',groups[1]:'Food & Lifestyle',groups[2]:'Travel Diary',groups[3]:'Luxury Editorial',groups[4]:'Travel Diary',groups[5]:'Humans of Djerba',groups[6]:'Humans of Djerba',groups[7]:'Cinematic Island',groups[8]:'Island Live',groups[9]:'This or That'}[g]
entries=[]
for a,t,f in raw:
    i=int(a);g=group(i);p=format_primary(i,f)
    options={p}
    if p=='Reel' and i not in (5,35,121,124,125,133,145,185,209,211):options.add('Carrousel')
    if p=='Carrousel' and i not in (102,103,109,114,119,120,191,204):options.add('Reel')
    if i in photoadapt:options.add('Photo')
    entries.append(dict(id=i,title=t,original=f,primary=p,options=options,g=g))
def write(name,rows,fields):
    with (P/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter=';');w.writeheader();w.writerows(rows)
write('02_Referentiel_240_concepts.csv',[{'concept_id':f'VD-{e["id"]:03}','pilier':e['g'],'concept':e['title'],'format_historique':e['original'],'formats_possibles':' / '.join(sorted(e['options'])),'famille_DA':templates[e['g']],'publics_possibles':' / '.join(aud[e['g']]),'valeur_attendue':angles[e['g']][0],'verification':sensitive.get(e['id'],'Faits, lieu, droits et autorisations avant rendu.' if e['id'] not in dynamic else 'Données évolutives à vérifier avant diffusion.'),'statut':'CONCEPT_A_QUALIFIER'} for e in entries],['concept_id','pilier','concept','format_historique','formats_possibles','famille_DA','publics_possibles','valeur_attendue','verification','statut'])
start=dt.date(2027,1,1);end=dt.date(2028,12,31);days=[start+dt.timedelta(days=i) for i in range((end-start).days+1)]
assert len(days)==731
freq=collections.Counter();gcount=collections.Counter();last={};feed=[];day_main={}
target=dict(zip(groups,[.18,.12,.15,.04,.15,.07,.10,.07,.08,.04]))
# 104 semaines complètes du lundi 4 janvier 2027 au dimanche 31 décembre 2028.
weekly=['Reel','Carrousel','Reel','Photo','Reel','Carrousel','Reel']
weekday_targets=[{groups[0],groups[7]},{groups[4],groups[6]},{groups[1],groups[3]},{groups[0],groups[6],groups[7],groups[5]},{groups[2],groups[3]},{groups[4],groups[5],groups[9],groups[8]},{groups[5],groups[0],groups[9]}]
for di,d in enumerate(days[3:]):
    f=weekly[d.weekday()]
    preferred=weekday_targets[d.weekday()]
    season={groups[k] for k in monthly[d.month-1]}
    if d.year==2028 and d.month in (3,4,7,8,10,11):season |= {groups[(d.month+1)%10]}
    theme=(months2027 if d.year==2027 else months2028)[d.month-1]
    pool=[e for e in entries if f in e['options'] and e['id']!=38 and (e['id']!=223 or d.month==12) and (e['id']!=176 or d.month in (3,4,5)) and (e['id']!=175 or d.month in (10,11,12,1)) and (e['id']!=183 or d.month in (9,10,11)) and (e['id']!=200)] 
    def cost(e):
        i=e['id'];g=e['g'];since=di-last.get(i,-999)
        return freq[i]*13+.85*(gcount[g]-target[g]*di)+(22 if since<45 else 0)+(8 if g not in preferred else 0)+(3 if g not in season else 0)+(2 if e['primary']!=f else 0)+((i*73+di*17)%97)/97
    e=min(pool,key=cost);i=e['id'];g=e['g'];n=freq[i];freq[i]+=1;gcount[g]+=1;last[i]=di
    a=angles[g][n%len(angles[g])]
    if n>=len(angles[g]):a+=' ; épisode inédit à faire valider, sujet bloqué si valeur nouvelle non démontrée'
    desc=f'{e["title"]} | {a}'
    row={'date':d.isoformat(),'jour':['lun','mar','mer','jeu','ven','sam','dim'][d.weekday()],'id':f'F-{d:%Y%m%d}','format':f,'concept_id':f'VD-{i:03}','concept':e['title'],'angle_de_brief':desc,'pilier':g,'axe_mensuel':theme,'public':aud[g][(n+di)%len(aud[g])],'famille':family(g,f,di),'media_requis':{'Reel':'Rushs vidéo réels Djerba, son autorisé; storyboard avant recherche','Photo':'Photographie authentique nouvelle, adaptée à la composition','Carrousel':'Sources vérifiées, carte/infographies originales ou médias distincts'}[f],'verification':sensitive.get(i,'Actualiser les données dynamiques; droits et localisation.' if i in dynamic else 'Sources et droits; preuve locale.'),'statut':'IDEE_A_BRIEFER','publication':'NON_AUTORISEE'}
    feed.append(row);day_main[d]=row
assert len(feed)==728 and collections.Counter(r['format'] for r in feed)=={'Reel':416,'Carrousel':208,'Photo':104}
write('03_Calendrier_feed_2027_2028.csv',feed,list(feed[0]))
# Les stories ont un rendez-vous utile, un contenu éditorial et un moment de communauté, pas de répétition forcée.
morning=[(186,'Météo du jour, source/heure ; alternative si incertaine'),(203,'Heure de lumière utile aux visiteurs, source/calcul vérifié'),(187,'Point météo pour organiser la journée ou le week-end'),(189,'Vent : activités possibles uniquement après vérification locale'),(188,'Température de la mer si donnée fiable, sinon photo réelle de saison'),(186,'Bonjour Djerba, observation du jour ou média local autorisé'),(195,'Idée du jour, agenda uniquement si confirmé')]
community=[(129,'Demander d’où les abonnés suivent, seulement ponctuellement'),(135,'Une conversation food liée au thème, sans question forcée'),(207,'Préférence entre deux vrais petits-déjeuners, images autorisées'),(210,'Détail d’un vrai lieu, réponse sourcée'),(215,'Choix entre deux activités adaptées et réellement possibles'),(213,'Expression locale et explication par un locuteur naturel'),(237,'Invitation volontaire à une photo locale, consentement explicite'),(143,'Contribution d’abonné, droits et lieu vérifiés'),(224,'Photo et contexte provenant d’une source réelle'),(220,'Retour sur un choix réel de la communauté'),(205,'Bonne nouvelle locale vérifiée ou rien'),(128,'Clin d’œil diaspora, sans présumer que chacun voyage'),(206,'Deux manières réalistes de passer la journée'),(232,'Retour sur un contenu effectivement apprécié, données réelles')]
stories=[]
for j,d in enumerate(days):
    theme=(months2027 if d.year==2027 else months2028)[d.month-1]
    m=morning[(d.weekday()+j//7)%len(morning)]
    c=community[(j*5+j//14)%len(community)]
    main=day_main.get(d)
    if main: midday=(int(main['concept_id'][3:]),f'Complément utile indépendant à {main["concept"]} : coulisses, carte, détail inédit ou contexte ; ne pas recopier le post.')
    else: midday=(24,'Préparer le début de l’année : média original ou idée saisonnière à valider.')
    for k,(i,h) in enumerate((m,midday,c),1):
        stories.append({'date':d.isoformat(),'slot':k,'type':['SERVICE','EDITORIAL','COMMUNAUTE'][k-1],'concept_id':f'VD-{i:03}','idee':h,'axe_mensuel':theme,'lien_feed':main['id'] if k==2 and main else '', 'condition':'Actualiser juste avant; si aucune info/média fiable, suspendre ou remplacer sans quota forcé.','statut':'IDEE_A_BRIEFER','publication':'NON_AUTORISEE'})
assert len(stories)==2193 and len({(x['date'],x['slot']) for x in stories})==2193
write('04_Calendrier_stories_2027_2028.csv',stories,list(stories[0]))
print('Feed',len(feed),collections.Counter(x['format'] for x in feed),'Stories',len(stories),'Concepts',len(entries),'Concepts feed utilisés',len(freq),'Dates',days[0],days[-1])
print('max par concept',max(freq.values()),'Groupes',gcount)
