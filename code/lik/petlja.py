"""start of every looping video: texts, times, exact length. Import after lik3."""
import json
from lik import setup,G
def zaj(cc=()):
    TX=json.load(open("txt.json"));setup(TX);M=G.M;END=round(M[-1]["e"]*30)/30;G.END=END+1e-6;CH=G.CH
    for q in range(len(CH)):
        if q+1<len(CH):CH[q][1]=min(CH[q][1],CH[q+1][0])
        for m in M[1:]:
            if CH[q][0]<m["s"]-.05<CH[q][1]:CH[q][1]=m["s"]-.05
    CH[-1][1]=END+.3;return M,END
