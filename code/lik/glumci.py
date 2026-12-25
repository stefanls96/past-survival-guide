"""cast of the other four videos"""
from lik3 import *
_t=dict(top="toga",sandal=1)
ROM=[folk(S3,hx("5a3a24"),hx("f6efe0"),hat="laurel",boot=S3,leg=S3,sash=hx("b5434a"),fr=FR2,**_t),folk(S4,hx("2a2020"),hx("efe6f2"),hat="short",boot=S4,leg=S4,sash=hx("7a5aa0"),beard=hx("33282a"),**_t),folk(S2,hx("c9c2b8"),hx("f4ead4"),hat="short",boot=S2,leg=S2,sash=hx("4f8a64"),bulb=1,fat=1.12,w=1.05,**_t),folk(hx("9a6440"),hx("241a1a"),hx("e8eef0"),hat="curls",boot=hx("9a6440"),leg=hx("9a6440"),sash=hx("d09a34"),iris=hx("5a3a22"),**_t),folk(S1,hx("8a5a34"),hx("f6e8e0"),hat="short",boot=S1,leg=S1,sash=hx("4a76a8"),beard=hx("94623a"),freck=1,**_t)]
DIGGER=folk(S1,hx("a8602a"),hx("e2d2a4"),top="shirt",hat="fedora",hcol=hx("d8c08a"),band=hx("7a5230"),trous=1,leg=hx("a08458"),boot=hx("6a4228"),must=hx("a8602a"),mw=1.2,glass=1)
JUAN=folk(S1,hx("2e2422"),hx("4f6a9c"),top="suit",hat="fedora",hcol=hx("7a563c"),must=hx("2e2422"),glass=1,trous=1,leg=hx("48608e"),boot=hx("5a3626"),iris=hx("6a4a2a"),prug=1)
BRIT=folk(S1,hx("a8602a"),hx("c09a5c"),top="uniform",hat="peaked",hcol=hx("c09a5c"),band=hx("a8322e"),must=hx("a8602a"),mw=1.5,trous=1,leg=hx("ac8850"),boot=hx("5a3826"),fat=1.04)
GERM=folk(S3,hx("dcc078"),hx("8a9684"),top="uniform",hat="peaked",hcol=hx("8a9684"),band=hx("3e4a42"),trous=1,leg=hx("727e6e"),boot=hx("33303a"),iris=hx("5a8ab0"),fat=1.06)
SCOT=[folk((S1,S3,S2)[j],(hx("c0562f"),hx("d98a4a"),hx("b84a28"))[j],(hx("6a7a9a"),hx("8a6a52"),hx("5f8a68"))[j],top="shirt",kilt=1,hat="cap",hcol=hx("3a5a8a"),beard=hx(("c0562f","","b84a28")[j]) if j!=1 else None,must=hx("d98a4a") if j==1 else None,mw=1.5,leg=(S1,S3,S2)[j],boot=hx("3a2a24"),bulb=j==2) for j in range(3)]
HS=hx("9a6844")
HENRY=folk(HS,hx("2c2020"),hx("4a8088"),top="vest",shirt=hx("f3ead8"),hat="curls",trous=1,leg=hx("6a5546"),boot=hx("40302a"),iris=hx("5a3420"))
WIFE=folk(hx("a06c48"),hx("2c2020"),hx("c0674a"),top="dress",hat="coif",hcol=hx("ecca6c"),sal=hx("f3e6cc"),fem=1,w=.94,iris=hx("5a3420"),boot=hx("40302a"))
KID=[folk(hx(s_),hx("2c2020"),hx(cc),top="tunic",hat="curls",fem=fm,leg=hx("6a5546"),boot=hx("40302a"),iris=hx("5a3420")) for s_,cc,fm in(("9a6844","6f9660",0),("a87450","dcae52",1),("9a6844","8674ac",0))]
RADN=[folk((S1,S4,S3)[j],hx(("7a4a2a","3a2a24","b0683a")[j]),hx(("7f98b4","b8845e","8a9c68")[j]),top="shirt",hat="flat",hcol=hx(("565668","80603e","486452")[j]),beard=hx(("7a4a2a","3a2a24","b0683a")[j]) if j!=1 else None,must=hx("3a2a24") if j==1 else None,mw=1.3,trous=1,leg=hx(("5a5048","4c4c5a","6a5644")[j]),boot=hx("3a2a24"),fat=1.06,bulb=j==1) for j in range(3)]
GOSP=[folk(S1,hx("c4beb6"),hx("44507a"),top="suit",hat="tophat",hcol=hx("34303e"),beard=hx("c4beb6"),trous=1,leg=hx("3a4260"),boot=hx("2a2228"),tie=hx("a83a34"),glass=1,prug=1),folk(HS,hx("2a2022"),hx("6e4a5c"),top="suit",hat="tophat",hcol=hx("34303e"),must=hx("2a2022"),trous=1,leg=hx("5a3e4c"),boot=hx("2a2228"),tie=hx("d0a040"),iris=hx("5a3420"))]
KAPT=folk(S1,hx("e0b058"),hx("f4f0e6"),top="uniform",hat="peaked",hcol=hx("f6f2ea"),band=hx("2a3560"),beard=hx("e0b058"),trous=1,leg=hx("ece6da"),boot=hx("5a4a44"),iris=hx("4a88b8"),fat=1.04,rem=0)
MORN=[folk((S1,S3,S4,S2)[j],hx(("6a4a2f","c0682e","2a2024","d8a850")[j]),hx("f2eee4"),top="shirt",hat="sailor",hcol=hx("f8f4ec"),band=hx("2a3560"),trous=1,leg=hx("3a4a7c"),boot=hx("33303c"),freck=j==1,bulb=j==2) for j in range(4)]
