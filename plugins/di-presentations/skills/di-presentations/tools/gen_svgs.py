import os, json
from illu_src import ILLUS
THEMES = {"corporate": dict(A="#6460B5", G1="#BBBBF2", G2="#F6F6FF"),
          "retail": dict(A="#3C7398", G1="#A4C6E0", G2="#F2F8FC"),
          # on dark hero backgrounds (brand/800, navy/900): lighter accent for contrast
          "corporate-ondark": dict(A="#9E9CE1", G1="#BBBBF2", G2="#F6F6FF"),
          "retail-ondark": dict(A="#7EABCC", G1="#A4C6E0", G2="#F2F8FC")}
os.makedirs("svg", exist_ok=True)
jobs=[]
for t, c in THEMES.items():
    for n, s in ILLUS.items():
        out = s.replace("{ID}", f"g_{n}").replace("{A}", c["A"]).replace("{G1}", c["G1"]).replace("{G2}", c["G2"])
        p = f"svg/{t}-{n}.svg"; open(p, "w").write(out); jobs.append(p)
json.dump(jobs, open("jobs.json","w"))
print(len(jobs))
