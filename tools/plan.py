"""Freeze decisions from drawings, then generate independent jobs from observations."""
import argparse
import re
from pathlib import Path
import sys
from prepare import CASE, read, write, digest, check, run_path

ROLES = ("body", "head", "hair", "outfit", "gear")

def need(cond, reason):
    if not cond:
        raise ValueError(reason)

def fields(row, names):
    for k in names.split():
        need(isinstance(row.get(k), str) and row[k].strip(), f"Missing {k} in {row.get('id','record')}")

def order(graph):
    done = set()
    while len(done) < len(graph):
        wave = {n for n,d in graph.items() if n not in done and set(d) <= done}
        need(wave, f"Cyclic or missing inputs: {sorted(set(graph)-done)}")
        done.update(wave)

def rows(run):
    parts = read(run/"plan.json")["parts"]
    need(isinstance(parts,list) and parts, "Classify the original drawings first")
    ids = set()
    for row in parts:
        fields(row,"id kind image evidence reason")
        i = row["id"]
        need(re.fullmatch("[a-z][a-z0-9_]{0,46}",i) and i not in ids, f"Invalid or duplicate ID: {i}")
        ids.add(i)
        need(row["image"] in ("front.png","pose.png"), "Only the two original images can support a decision")
        need(row["kind"] in ("mesh","paint"), "Split combined features into separate mesh and paint rows")
        keys = {"image","id","kind","evidence","reason"}
        if row["kind"]=="mesh":
            fields(row,"owner")
            need(row["owner"] in ROLES, f"Unknown geometry role: {i}")
            keys.add("owner")
        else:
            fields(row,"surface")
            keys.add("surface")
        need(set(row)==keys, f"Unexpected fields: {i} {set(row)-keys}")
    mesh = {r["id"]:r for r in parts if r["kind"]=="mesh"}
    need(mesh and len(mesh)<len(parts), "Provide a surface breakdown with geometry and painted details")
    need(all(r["surface"] in mesh for r in parts if r["kind"]=="paint"), "A painted detail requires a real mesh surface")
    return parts,mesh

def freeze(run):
    parts,mesh=rows(run)
    for im in ("front.png","pose.png"):
        check(run/"brief"/im, read(CASE/"manifest.json")["concept/"+im]["sha256"])
    need(not (run/"classification.json").exists() and not (run/"observe.json").exists(), "Already frozen")
    write(run/"classification.json",{"plan":digest(run/"plan.json"),"parts":parts})
    write(run/"observe.json",{"scale_axes":"","landmarks":"","observations":{
        i:dict(files=[],structure="",rebuild="",interfaces="",gap="") for i in mesh}})
    print(f"Frozen: {len(mesh)} meshes, {len(parts)-len(mesh)} paint features. Now examine the matching references.")

def validate(run):
    parts,mesh=rows(run)
    frozen=read(run/"classification.json")
    need(frozen["parts"]==parts and frozen["plan"]==digest(run/"plan.json"),"Drawing decisions changed. Create a new revision.")
    obs=read(run/"observe.json")
    fields(obs,"scale_axes landmarks")
    desc=obs["observations"]
    need(set(desc)==set(mesh),"Observe geometry IDs only. Each mesh needs a structural analysis.")
    manifest=read(CASE/"manifest.json")
    for i,row in desc.items():
        fields(row,"structure rebuild interfaces")
        files=row["files"]
        need(isinstance(files,list) and len(files)==len(set(files)), f"Invalid references in {i}")
        if not any(f.startswith('tripo/') for f in files):
            fields(row,"gap")
        for f in files:
            need(f in manifest and f.startswith(('tripo/','views/')), f"Unexpected reference: {f}")
            check(CASE/f,manifest[f]["sha256"])
    return parts,mesh,obs

def graph_for(parts,mesh,obs):
    roles=sorted({v["owner"] for v in mesh.values()})
    graph={}
    def job(name,deps,kind,**payload):
        graph[name]=dict(id=name,after=sorted(set(deps)),output=kind,**payload)
    job("layout",[],"blend",landmarks=obs["landmarks"],scale_axes=obs["scale_axes"])
    job("palette",[],"data",decisions=parts)
    job("rig",[],"blend",source="rig/Quinn-review.blend",scale_axes=obs["scale_axes"])
    parents={"body":[],"head":[],"hair":["head"],"outfit":["body"],"gear":[]}
    painted=[]
    for role in roles:
        ids=[i for i,v in mesh.items() if v["owner"]==role]
        deps=["layout"]+[v for v in parents[role] if v in roles]
        job(role,deps,"blend",geometry={i:{"drawing":mesh[i],**obs["observations"][i]} for i in ids})
        art="paint_"+role
        job(art,[role,"palette"],"blend",surfaces=ids,details=[v for v in parts if v.get("surface") in ids])
        painted.append(art)
    job("assembly",painted+["rig"],"blend")
    for check_name in ("form","surface","motion"):
        job("audit_"+check_name,["assembly"],"data")
    job("delivery",["audit_form","audit_surface","audit_motion"],"blend")
    order({k:v["after"] for k,v in graph.items()})
    return graph

def dispatch(run):
    parts,mesh,obs=validate(run)
    graph=graph_for(parts,mesh,obs)
    dest=run/"jobs"
    need(not dest.exists(),"Job packets already exist")
    dest.mkdir()
    hashes={}
    for name,task in graph.items():
        folder=dest/name
        folder.mkdir()
        write(folder/"job.json",task)
        hashes[name]=digest(folder/"job.json")
    write(run/"jobs.json",{"packets":hashes,"inputs":{f:digest(run/f) for f in
          ("brief/front.png","brief/pose.png","plan.json","classification.json","observe.json")}})
    print(f"Prepared {len(graph)} jobs. Start layout, palette and rig independently.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run")
    parser.add_argument("action",choices=["freeze","dispatch"])
    args=parser.parse_args()
    try:
        (freeze if args.action=="freeze" else dispatch)(run_path(args.run))
    except (TypeError,OSError,ValueError,KeyError) as exc:
        sys.exit(f"Blocked: {exc}")
