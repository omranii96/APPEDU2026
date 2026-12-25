"""Cherche des videos ou des sons libres sur Wikimedia Commons (gratuit, sans cle). Garde source, auteur, licence.
python3 chercher.py video.json video "Djerba" "Tunisie mer"     |   python3 chercher.py son.json audio "oud" "sea waves" """
import urllib.request,urllib.parse,urllib.error,json,time,sys,re,html
def lire(url,essais=6):
    r=urllib.request.Request(url,headers={"User-Agent":"visit-media-search/1.0"})
    for i in range(essais):
        try: return json.load(urllib.request.urlopen(r,timeout=30))
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(min(60,int(e.headers.get("retry-after") or 5)+3+4*i))
    raise SystemExit("ECHEC : le serveur refuse pour l'instant (trop de demandes). Relancer plus tard ; ce n'est pas « aucun resultat ».")
def nu(s): return html.unescape(re.sub("<[^>]+>","",s or "")).strip()
def libre(l): l=(l or "").upper(); return l.startswith(("CC0","PUBLIC","PD")) or (l.startswith("CC BY") and "SA" not in l and "NC" not in l and "ND" not in l)
def chercher(q,genre):
    d=lire("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",generator="search",gsrsearch=f"filetype:{genre} {q}",gsrnamespace=6,gsrlimit=50,prop="videoinfo",viprop="url|size|extmetadata",viextmetadatafilter="LicenseShortName|Artist|ImageDescription",format="json")))
    for p in (d.get("query") or {}).get("pages",{}).values():
        v=(p.get("videoinfo") or [{}])[0]; m=v.get("extmetadata",{}); g=lambda n:nu(m.get(n,{}).get("value"))
        yield p["title"],dict(recherche=q,l=v.get("width"),h=v.get("height"),duree=round(v.get("duration") or 0,1),licence=g("LicenseShortName"),libre=libre(g("LicenseShortName")),auteur=g("Artist"),description=g("ImageDescription")[:200],fichier=v.get("url"),page=v.get("descriptionurl"))
if __name__=="__main__":
    out,genre,qs=sys.argv[1],sys.argv[2],sys.argv[3:]; S={}
    for q in qs:
        n=0
        for t,v in chercher(q,genre): n+=t not in S; S.setdefault(t,v)
        print(q,n,flush=True); json.dump(S,open(out,"w"),ensure_ascii=False,indent=1); time.sleep(6)
