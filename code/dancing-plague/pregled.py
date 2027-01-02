import json
from tekst import T,ORD
R=json.load(open("takes/info.json"))
for i in ORD:
    for n,v in enumerate(R.get(str(i),[])):
        w=len(T[i][1].split());print(f"{i}:{n} q{v['q']:.2f} r{v['r']:.0f} f{v['f']:.0f} {v['d']:.1f}s {w/v['d']:.1f}w/s",("" if v['q']>=.985 else "| "+v['h']))
print([i for i in ORD if str(i) not in R],sum(R[i][-1]['d'] for i in R))
