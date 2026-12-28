"""a word that whisper starts inside a pause really starts after the pause: python3 ../lik/tacno.py corrects vo.json"""
import numpy as np,json
def ispravi(M,v,SR=44100):
    h=SR//100;r=np.array([np.sqrt((v[i:i+h]**2).mean()) for i in range(0,len(v)-h,h)]);N=[]
    for m in M:
        for k,(a,t) in enumerate(m["w"]):
            if k==0:continue
            nx=m["w"][k+1][1] if k+1<len(m["w"]) else m["e"];i=int(t*100);j=i
            while j<min(i+16,len(r)) and r[j]>=.005:j+=1
            e=j
            while e<len(r) and r[e]<.005:e+=1
            if e-j>=9 and j<i+16 and e/100<nx+.12:
                m["w"][k]=(a,e/100-.01);N.append((a,round(t,2),round(e/100-.01,2)))
                if k+1<len(m["w"]) and m["w"][k+1][1]<=e/100+.04:m["w"][k+1]=(m["w"][k+1][0],e/100+.08)
    return N
if __name__=="__main__":M=json.load(open("vo.json"));print(ispravi(M,np.load("vo.npy")));json.dump(M,open("vo.json","w"))
