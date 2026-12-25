import json
O=json.load(open("logo.json")); _k=0
def inner(mono=None,sel=lambda o:True,recol=None):
    global _k; d=g=""
    for o in filter(sel,O):
        f=mono or (recol(o) if recol else None)
        if not f:
            if o["g"]:
                _k+=1; q=o["g"]; d+=f'<linearGradient id="g{_k}" gradientUnits="userSpaceOnUse" x1="{q["a"][0]}" y1="{q["a"][1]}" x2="{q["b"][0]}" y2="{q["b"][1]}">'+"".join(f'<stop offset="{t:.3f}" stop-color="{c}"/>' for t,c in q["s"])+"</linearGradient>"; f=f"url(#g{_k})"
            else: f=o["fill"]
        g+=f'<path fill-rule="evenodd" d="{o["d"]}" fill="{f}"/>'
    return f"<defs>{d}</defs>{g}"
BB=(min(o["bb"][0] for o in O)-14,min(o["bb"][1] for o in O)-14,max(o["bb"][2] for o in O)+14,max(o["bb"][3] for o in O)+14)
def svg(bg=None,full=False,**k):
    x0,y0,x1,y1=(0,0,1024,1024) if full else BB
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {x1-x0} {y1-y0}" role="img" aria-label="Visit Djerba, The Dream Island">'+(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{bg}"/>' if bg else "")+inner(**k)+"</svg>"
