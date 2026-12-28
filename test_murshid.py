import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from murshid import search, summarize

NOTES = Path(__file__).with_name("examples")


class ResearchTests(unittest.TestCase):
    def test_ranking(self):
        hits = search(NOTES, "EDITING workshop workshop")
        self.assertEqual(hits[0][:2], (2, "workshop.md:2"))

    def test_hindi(self):
        self.assertEqual(search(NOTES, "कैमरा कार्यशाला")[0][1], "camera.txt:3")

    def test_unknown(self):
        self.assertEqual(search(NOTES, "astronomy"), [])

    def test_blank(self):
        with self.assertRaises(ValueError):
            search(NOTES, "?!")

    def test_scope_and_limit(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "a.txt").write_text("topic\n" * 8)
            (folder / "secret.env").write_text("topic more")
            (folder / "sub").mkdir()
            (folder / "sub" / "b.md").write_text("topic more")
            hits = search(folder, "topic more")
            self.assertEqual([h[1] for h in hits], [f"a.txt:{i}" for i in range(1, 6)])

    @patch("murshid.request.build_opener")
    def test_summary_request(self, build):
        client = build.return_value
        client.open.return_value = io.BytesIO(b'{"response":"Draft"}')
        self.assertEqual(summarize("demo", "editing", search(NOTES, "editing")), "Draft")
        req = client.open.call_args.args[0]
        self.assertEqual(req.full_url, "http://127.0.0.1:11434/api/generate")
        self.assertIn("[workshop.md:2]", json.loads(req.data)["prompt"])

    @patch("murshid.request.build_opener")
    def test_empty_response(self, build):
        build.return_value.open.return_value = io.BytesIO(b'{}')
        with self.assertRaises(ValueError):
            summarize("demo", "editing", search(NOTES, "editing"))
