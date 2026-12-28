"""Offline checks for the workflow directory and the paired Comfy example."""
import hashlib
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MODULES = ROOT / "modules"


def read(path):
    return path.read_text(encoding="utf-8-sig")


def links(page):
    return re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", read(page))


class ModuleDirectory(unittest.TestCase):
    def test_each_module_is_listed(self):
        index = set(links(MODULES / "README.md"))
        homepage = set(links(ROOT / "README.md"))
        for folder in MODULES.iterdir():
            if folder.is_dir():
                self.assertTrue((folder / "README.md").is_file(), folder)
                self.assertIn(folder.name + "/", index)
                self.assertIn("modules/" + folder.name + "/", homepage)

    def test_local_links_and_skill_coverage(self):
        linked = set()
        for page in [ROOT / "README.md", *MODULES.rglob("*.md")]:
            for link in links(page):
                url = urlsplit(link)
                if url.scheme:
                    continue
                target = (page.parent / unquote(url.path)).resolve() if url.path else page
                self.assertTrue(target.is_relative_to(ROOT) and target.exists(), (page, link))
                if target.name == "SKILL.md" and target.parent.parent == ROOT / ".agents/skills":
                    linked.add(target.parent.name)
        self.assertEqual(linked, set(json.loads(read(ROOT / "skills.lock.json"))))

    def test_prompt_book_matches_plan(self):
        plan = json.loads(read(MODULES / "01-reference/reference-plan.example.json"))
        book = json.loads(read(MODULES / "02-comfy/prompts.example.json"))
        data = json.dumps(plan, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertEqual(book["plan_sha256"], hashlib.sha256(data.encode()).hexdigest())
        self.assertEqual(set(book["shots"]), {shot["id"] for shot in plan["shots"]})
        for entry in book["shots"].values():
            self.assertTrue(entry["prompt"].strip())
