import json,math
ring=json.load(open("isle_ring.json"))  # contour de Djerba, Natural Earth 1:10m (domaine public)
K=math.cos(math.radians(33.8)); X=min(p[0] for p in ring)*K; Y=max(p[1] for p in ring); F=600/(max(p[0] for p in ring)*K-X)
def xy(lon,lat): return (lon*K-X)*F,(Y-lat)*F
