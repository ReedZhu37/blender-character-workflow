import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import prepare
import plan
import jobs

def put(p,x):
    p.write_text(json.dumps(x),encoding="utf-8")

class Workflow(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.run_dir=Path(self.tmp.name)
        d=self.run_dir/"brief"
        d.mkdir()
        for f in ("front.png","pose.png"):
            (d/f).write_bytes((prepare.CASE/"concept"/f).read_bytes())
        self.parts=[dict(id=n,owner=n,image="front.png",evidence="fixture",reason="unit test",kind="mesh")
                    for n in plan.ROLES]
        self.parts.append(dict(id="line",kind="paint",surface="body",image="pose.png",evidence="fixture",reason="unit test"))
        put(self.run_dir/"plan.json",{"parts":self.parts})

    def observed(self):
        d=self.run_dir
        plan.freeze(d)
        x=prepare.read(d/"observe.json")
        x.update(scale_axes="metres",landmarks="unit test")
        for v in x["observations"].values():
            v.update(files=["tripo/TH1.glb"],structure="fixture",interfaces="test",rebuild="test")
        put(d/"observe.json",x)
        return x

    def test_reject_prejudged_inputs(self):
        d=self.run_dir
        with self.assertRaises((OSError,ValueError)):
            plan.dispatch(d)
        self.parts[0]["image"]="another.png"
        put(d/"plan.json",{"parts":self.parts})
        with self.assertRaises(ValueError):
            plan.freeze(d)

    def test_paint_and_freeze(self):
        d=self.run_dir
        x=self.observed()
        self.assertNotIn("line",x["observations"])
        self.assertIn("line",[r["id"] for r in plan.graph_for(*plan.validate(d))["paint_body"]["details"]])
        x["observations"]["line"]=x["observations"]["body"]
        put(d/"observe.json",x)
        with self.assertRaises(ValueError):
            plan.dispatch(d)
        self.parts[0]["reason"]="modified"
        put(d/"plan.json",{"parts":self.parts})
        with self.assertRaises(ValueError):
            plan.validate(d)

    def test_independent_lanes(self):
        d=self.run_dir
        self.observed()
        plan.dispatch(d)
        g=jobs.load(d)
        self.assertEqual(g["hair"]["after"],["head","layout"])
        self.assertNotIn("head",g["outfit"]["after"])
        self.assertEqual({k for k,s in jobs.states(d,g).items() if s=="READY"},{"rig","layout","palette"})
        self.assertEqual(jobs.states(d,g)["assembly"],"WAIT")
        with self.assertRaises(ValueError):
            jobs.finish(d,g,"hair")

    def test_evidence_and_stale(self):
        d=self.run_dir
        self.observed()
        plan.dispatch(d)
        g=jobs.load(d)
        folder=d/"jobs/palette"
        data=dict(check="fixture",result="test",status="pass",skills=[],evidence=["evidence.txt"])
        put(folder/"review.json",data)
        put(folder/"result.json",{"color":"a"})
        with self.assertRaises(ValueError):
            jobs.finish(d,g,"palette")
        (folder/"evidence.txt").write_text("test")
        self.assertTrue(jobs.finish(d,g,"palette"))
        put(folder/"result.json",{"color":"b"})
        self.assertEqual(jobs.states(d,g)["palette"],"STALE")
        self.assertEqual(jobs.states(d,g)["paint_body"],"WAIT")
        (d/"observe.json").write_text("{}")
        with self.assertRaises(ValueError):
            jobs.load(d)

if __name__=="__main__":
    unittest.main()
