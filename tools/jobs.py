"""Run independent Blender processes or accept reviewed output from isolated MCP sessions."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import json
import os
import subprocess
import sys
import time
from prepare import ROOT, CASE, blender, run_path, check, read, write, digest
from plan import need, fields, order

def load(run):
    manifest=read(run/"jobs.json")
    for n,sha in manifest["inputs"].items():
        check(run/n,sha)
    graph={}
    for name,sha in manifest["packets"].items():
        p=run/"jobs"/name/"job.json"
        check(p,sha)
        graph[name]=read(p)
    order({n:t["after"] for n,t in graph.items()})
    return graph

def proof(folder,task):
    report=read(folder/"review.json")
    fields(report,"check result")
    need(report["status"] in ("pass","fail"),"Use pass or fail")
    paths=report["evidence"]
    need(isinstance(paths,list) and paths and all(isinstance(p,str) and Path(p).as_posix()==p
         and ".." not in Path(p).parts for p in paths), "Include independent evidence using relative paths")
    need(isinstance(report["skills"],list),"List actual skill uses, or []")
    known=read(ROOT/"skills.lock.json")
    for use in report["skills"]:
        fields(use,"name use effect")
        need(use["name"] in known, "Unknown project skill "+use["name"])
    required=["review.json"]
    if report["status"]=="pass":
        required.append("result.blend" if task["output"]=="blend" else "result.json")
        if task["output"]=="data":
            need(read(folder/"result.json"),"Empty data result")
        else:
            with (folder/"result.blend").open("rb") as f:
                header=f.read(12)
            need(header.startswith((b"BLENDER",b"\x28\xb5\x2f\xfd",b"\x1f\x8b")), "Expected a Blender file")
    need(not set(required+["job.json","build.py","receipt.json"]) & set(paths),"Evidence must be separate from inputs and products")
    hashes={}
    for rel in required+paths:
        p=(folder/rel).resolve()
        need(p.is_relative_to(folder.resolve()) and not Path(rel).is_absolute() and p.is_file() and p.stat().st_size,
             f"Invalid or absent evidence/output {rel}")
        hashes[rel]=digest(p)
    return report,hashes

def states(run,graph):
    state={}
    def visit(n):
        if n in state:
            return state[n]
        parents=graph[n]["after"]
        folder=run/"jobs"/n
        rc=folder/"receipt.json"
        if any(visit(k)!="PASS" for k in parents):
            st="WAIT"
        elif (folder/".lock").exists():
            st="BUSY"
        elif not rc.exists():
            st="READY"
        else:
            st="STALE"
            try:
                record=read(rc)
                if record["parents"]==parent_hashes(run,graph[n]) and record["task"]==digest(folder/"job.json"):
                    for rel,sha in record["files"].items():
                        check(folder/rel,sha)
                    st=record["status"].upper()
            except (OSError,ValueError,KeyError):
                pass
        state[n]=st
        return st
    for n in graph:
        visit(n)
    return state

def parent_hashes(run,task):
    return {k:digest(run/"jobs"/k/"receipt.json") for k in task["after"]}

def finish(run,graph,n,before=None):
    need(n in graph, "Unknown job")
    task=graph[n]
    folder=run/"jobs"/n
    st=states(run,graph)
    need(st[n] in (("READY","FAIL","STALE") if before is None else ("BUSY",)), f"{n} is {st[n]}")
    now=parent_hashes(run,task)
    if before is not None:
        need(before==now, "An input was changed while work was running")
    report,hashes=proof(folder,task)
    rec=dict(status=report["status"],parents=now,task=digest(folder/"job.json"),files=hashes,
             recorded_at=time.time_ns())
    tmp=folder/f".receipt-{time.time_ns()}"
    write(tmp,rec)
    tmp.replace(folder/"receipt.json")
    return report["status"]=="pass"

def execute(run,graph,n):
    folder=run/"jobs"/n
    lock=folder/".lock"
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        return n,"busy"
    try:
        before=parent_hashes(run,graph[n])
        env=dict(os.environ, JOB_DIR=str(folder), RUN_DIR=str(run), PROJECT_ROOT=str(ROOT),
                 BRIEF_DIR=str(run/"brief"), PYTHONDONTWRITEBYTECODE="1")
        cmd=blender()+[str(ROOT/"tools/worker.py")]
        with (folder/"blender.log").open("x",encoding="utf8") as log:
            cp=subprocess.run(cmd,cwd=folder,env=env,stdout=log,stderr=subprocess.STDOUT)
        need(not cp.returncode,f"Blender exit {cp.returncode}, see blender.log")
        load(run)
        passed=finish(run,graph,n,before)
        return n,"PASS" if passed else "FAIL"
    except Exception as err:
        return n,str(err)
    finally:
        lock.unlink(missing_ok=True)

def summary(run,graph,state):
    table=[]
    for name,st in state.items():
        d={"job":name,"state":st}
        if st in ("PASS","FAIL"):
            d["review"]=read(run/"jobs"/name/"review.json")
            d["recorded_at_ns"]=read(run/"jobs"/name/"receipt.json")["recorded_at"]
        table.append(d)
    skills={name:[] for name in read(ROOT/"skills.lock.json")}
    for d in table:
        for use in d.get("review",{}).get("skills",[]):
            skills[use["name"]].append(d["job"])
    return {"state":"complete" if state["delivery"]=="PASS" else "incomplete",
            "jobs":table, "skill_jobs":skills, "unreported":[n for n,uses in skills.items() if not uses]}

def main(args):
    run=run_path(args.run)
    g=load(run)
    state=states(run,g)
    if args.action=="finish":
        need(len(args.names)==1,"Choose one job to record")
        if not finish(run,g,args.names[0]):
            sys.exit("Recorded FAIL. Dependent work remains blocked.")
    elif args.action=="wave":
        need(args.names and len(set(args.names))==len(args.names),"Explicit unique job IDs required")
        need(1<=args.parallel<=8,"Choose 1-8 workers")
        for n in args.names:
            need(state.get(n)=="READY", f"{n} is {state.get(n,'unknown')}")
            path=run/"jobs"/n
            need((path/"build.py").is_file(),"Missing reviewed build.py for "+n)
            need(not any((path/f).exists() for f in ("blender.log","result.blend","result.json","review.json")),
                 "Existing output. Review and record manually or archive before retry: "+n)
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            results=list(pool.map(lambda n:execute(run,g,n),args.names))
        for n,s in results:
            print(n,s)
        if any(s!="PASS" for n,s in results):
            sys.exit("Some jobs did not pass. Inspect individual logs.")
    state=states(run,g)
    if args.action=="report":
        print(json.dumps(summary(run,g,state),ensure_ascii=False,indent=2))
    else:
        for key in ("READY","BUSY","PASS","FAIL","STALE","WAIT"):
            print(key,*(n for n in g if state[n]==key))

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("run")
    ap.add_argument("action",choices=["status","finish","wave","report"])
    ap.add_argument("names",nargs="*")
    ap.add_argument("--parallel",type=int,default=2)
    try:
        main(ap.parse_args())
    except (TypeError,OSError,ValueError,KeyError,RuntimeError) as exc:
        sys.exit(str(exc))
