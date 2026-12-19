import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

from tools import campus as c


class Workflow(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.base = Path(td.name)
        self.plan = c.ROOT / "examples/film05.json"

    def test_case(self):
        p = c.read(self.plan)
        self.assertEqual((len(p["shots"]), p["frames"]/p["fps"]), (11, 88))
        self.assertEqual(sum(len(s["intros"]) for s in p["shots"]), 7)
        self.assertEqual(p["shots"][1]["end"], 440)

    def test_init_and_handoff(self):
        project = self.base / "film"
        c.init(project)
        p = c.read(project / "plan.json")
        c.check_lines(p, project / "lines.csv")
        c.cards(p, project / "qa/v1")
        self.assertIn(p["shots"][1]["entry"], (project / "qa/v1/S01.md").read_text(encoding="utf-8"))
        with self.assertRaises(FileExistsError):
            c.init(project)
        with self.assertRaises(FileExistsError):
            c.cards(p, project / "qa/v1")
        with self.assertRaises(ValueError):
            c.init(c.ROOT / "private")

    def test_bad_edits(self):
        for field, value in [("start", 179), ("start", 181), ("id", "S01"), ("lines", ["D01"]),
                             ("intros", ["I01"]), ("action", ""), ("end", 180)]:
            with self.subTest(field=field, value=value):
                p = c.read(self.plan)
                p["shots"][1][field] = value
                path = self.base / "bad.json"
                path.write_text(json.dumps(p), encoding="utf-8")
                with self.assertRaises(ValueError):
                    c.read(path)

    def test_missing_voice(self):
        p = c.read(c.ROOT / "templates/plan.json")
        with self.assertRaises(ValueError):
            c.check_lines(p, self.base / self.write_missing())

    def write_missing(self):
        file = self.base / "missing.csv"
        file.write_text("id,shot,speaker,voice_id,display_text,tts_input\nD01,S01,A,,x,x\n", encoding="utf-8")
        return file.name

    def test_links(self):
        for folder in (c.ROOT, c.ROOT / "docs", c.ROOT / "templates"):
            for doc in folder.glob("*.md"):
                for url in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                    if not url.startswith("https://"):
                        self.assertTrue((doc.parent / url).is_file(), (doc.name, url))

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "需要 FFmpeg")
    def test_media(self):
        p = c.read(c.ROOT / "templates/plan.json")
        p.update(width=160, height=90)
        video = self.base / "sample.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-f", "lavfi", "-i",
                        "color=s=160x90:r=30:d=8", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo:d=8",
                        "-c:v", "mpeg4", "-c:a", "aac", video], check=True)
        c.audit(p, video, self.base / "report")
        self.assertEqual(len(list((self.base / "report").glob("*.png"))), 4)
        p["frames"] += 1
        with self.assertRaises(ValueError):
            c.audit(p, video, self.base / "bad")


if __name__ == "__main__":
    unittest.main()
