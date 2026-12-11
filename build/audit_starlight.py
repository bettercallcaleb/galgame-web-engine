import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/"examples/starlight"
story=json.loads((ROOT/"story.json").read_text())
nodes=story["nodes"]
assets=json.loads((ROOT/"assets/provenance.json").read_text())["assets"]
images={a["name"] for a in assets}
assert len(images)==len(assets)==14
assert {p.stem for p in (ROOT/"assets").glob("*.webp")}==images
for a in assets:
    f=ROOT/"assets"/(a["name"]+".webp")
    assert hashlib.sha256(f.read_bytes()).hexdigest()==a["sha256"],f
    assert (a["width"],a["height"])==(1152,640)
for node in nodes.values():
    if "bg" in node: assert node["bg"] in images
    for key in ("next","else"):
        if key in node: assert node[key] in nodes
    for key in ("choice","branches"):
        for item in node.get(key,[]): assert item["next"] in nodes
for c in story["meta"]["characters"]: assert c["portrait"] in images
assert {n["bg"] for n in nodes.values() if "bg" in n}==images
results=[]
def evaluate(expr,state):
    for term in expr.split(" && "):
        m=re.fullmatch(r"([a-z_]+) >= (\d+)",term)
        assert m,expr
        if state.get(m[1],0)<int(m[2]): return False
    return True
def walk(key,state,visited,words,decisions):
    assert key not in visited,key
    node=nodes[key]
    visited=visited|{key}
    words+=len(node.get("text","").split())
    if node.get("type")=="ending":
        results.append((node["title"],words,decisions,visited))
    elif "choice" in node:
        for i,c in enumerate(node["choice"]):
            new=dict(state)
            for k,v in c["effects"].items(): new[k]=new.get(k,0)+v
            walk(c["next"],new,visited,words+len(c["text"].split()),decisions+(i,))
    elif "branches" in node:
        target=next((b["next"] for b in node["branches"] if evaluate(b["when"],state)),node["else"])
        walk(target,state,visited,words,decisions)
    else:
        walk(node["next"],state,visited,words,decisions)
walk(story["meta"]["start"],{},set(),0,())
assert len(results)==96
assert set.union(*(r[3] for r in results))==set(nodes)
for ending,words,decisions,_ in results:
    a,b,c,d,e,f=decisions
    expected=("A Sky We Share","The Next Table","An Unwritten Chapter")[d] if e==0 else "The Lanterns of Bellweather" if b==0 and c==0 and f==0 else "The Last Train Home"
    assert ending==expected,(decisions,ending,expected)
    assert words>=3000
summary={"nodes":len(nodes),"paths":len(results),"endings":dict(Counter(r[0] for r in results)),"min_words":min(r[1] for r in results),"max_words":max(r[1] for r in results),"total_dialogue_words":sum(len(n.get("text","").split()) for n in nodes.values()),"images":len(images)}
print(json.dumps(summary,indent=2))
