import json, tempfile, unittest
from datetime import datetime
from pathlib import Path
from unittest import mock
import publish as P

POSTS = json.loads((P.HERE / "calendar.json").read_text())
at = lambda s: datetime.fromisoformat(s).replace(tzinfo=P.PARIS)

class T(unittest.TestCase):
    def go(self, now, files=(), online=(), apply=True, status="FINISHED"):
        calls = []
        def call(path, **k):
            calls.append((path, k))
            if path.endswith("/media") and not k.get("post"): return {"data": [{"caption": c} for c in online]}
            if k.get("fields", "").startswith("status"): return {"status_code": status}
            return {"id": f"c{len(calls)}", "permalink": "ok"}
        with tempfile.TemporaryDirectory() as d, mock.patch.object(P, "call", call), mock.patch.object(P, "url_exists", lambda u: True):
            for f in files: (Path(d) / f).touch()
            code = P.run(POSTS, at(now), apply, "b", Path(d))
        return code, [c for c in calls if c[1].get("post")]
    def test_calendar_limits(self):
        self.assertEqual(len({p["id"] for p in POSTS}), 16)
        self.assertEqual(len({P.norm(p["caption"]) for p in POSTS}), 16)
        for p in POSTS:
            self.assertLessEqual(len(p["caption"]), 2200); self.assertLessEqual(p["caption"].count("#"), 5)
    def test_window(self):
        self.assertEqual(self.go("2027-01-04T12:29", ["01.mp4"]), (0, []))
        self.assertEqual(self.go("2027-01-04T18:30", ["01.mp4"]), (0, []))
    def test_reel(self):
        code, w = self.go("2027-01-04T12:30", ["01.mp4"])
        self.assertEqual((code, len(w)), (0, 2)); self.assertTrue(w[-1][0].endswith("media_publish"))
    def test_carousel_order(self):
        code, w = self.go("2027-01-06T12:40", ["03-10.jpg", "02-10.jpg", "02-2.jpg", "02-1.jpg"])
        self.assertEqual([x[1]["image_url"].rsplit("/")[-1] for x in w[:3]], ["02-1.jpg", "02-2.jpg", "02-10.jpg"])
    def test_no_duplicate(self):
        self.assertEqual(self.go("2027-01-04T12:30", ["01.mp4"], [POSTS[0]["caption"]]), (0, []))
    def test_missing_media(self):
        self.assertEqual(self.go("2027-01-04T12:30"), (1, []))
    def test_dry_run(self):
        self.assertEqual(self.go("2027-01-04T12:30", ["01.mp4"], apply=False), (0, []))
    def test_refused_media_not_published(self):
        code, w = self.go("2027-01-04T12:30", ["01.mp4"], status="ERROR")
        self.assertEqual((code, len(w)), (1, 1))

unittest.main()
