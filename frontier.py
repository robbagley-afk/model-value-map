"""Print same-version cost frontiers; refuse to substitute Index costs for evaluation costs."""
import json, math, sys
from refresh_public import jread, score, evaluation_cost
from promotions import effective_cost

d=json.load(open(sys.argv[1])); catalog=jread("benchmark_catalog.json")
def front(pts):
    pts=sorted((p for p in pts if p[3] is not None and p[3]>0 and p[4] is not None),key=lambda p:(p[3],-p[4]))
    result=[];best=-math.inf
    for p in pts:
        if p[4]>best: result.append(p);best=p[4]
    return result
for k,b in catalog["benchmarks"].items():
    if b["src"]!="aa" or b.get("archive") or b.get("lower"):continue
    basis=b["costBasis"];pts=[]
    for r in d["aa"]:
        val=score(r,k,b,d["aa_index_version"])
        if val is None:continue
        cost=evaluation_cost(r,k,b) if basis=="evaluation-only" else effective_cost(r,d.get("promotions",[]))
        pts.append((r["vendor"],r["model"],r["effort"],cost,val))
    print("\n##",b["name"],"("+basis+")")
    f=front(pts)
    if not f:print(f"  Score-only: {len(pts)} results; no verified matching cost frontier.")
    prev=None
    for p in f:
        gain="" if not prev else f" +{p[4]-prev[4]:.2f} for x{p[3]/prev[3]:.1f} cost = {(p[4]-prev[4])/math.log2(p[3]/prev[3]):.1f}/doubling"
        print(f"  {p[1]} {p[2]}: {p[4]:.2f} @ ${p[3]:.4f}{gain}");prev=p
    missing=sum(p[3] is None for p in pts)
    if missing:print(f"  {missing} score-only results omitted from cost comparison.")
