import sys,importlib; from base import *
import m1
try: import m2
except ModuleNotFoundError: pass
import json,re
q=lambda t:re.sub(r"(?<=\w)'(?=\w)",'’',t)
for m in META.values(): m['nom'],m['leg'],m['usage']=q(m['nom']),q(m['leg']),q(m['usage'])
T.update({k:q(v) for k,v in T.items()})
for k,v in T.items(): open(f"t_{k}.html","w").write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{v}")
json.dump(META,open("meta.json","w"),ensure_ascii=False); print(len(T))
