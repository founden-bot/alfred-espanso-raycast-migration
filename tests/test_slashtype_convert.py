import json
import plistlib
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

CLI = Path(__file__).resolve().parent.parent / "bin" / "slashtype-convert"


def run_cli(*args, stdin_bytes=None):
    return subprocess.run(
        ["python3", str(CLI), *args],
        input=stdin_bytes,
        capture_output=True,
        check=False,
    )


class TestSlashtypeConvert(unittest.TestCase):
    def test_list_packs(self):
        res = run_cli("--list-packs")
        self.assertEqual(res.returncode, 0, res.stderr.decode())
        out = res.stdout.decode()
        for slug in ("customer-support-macros", "clinicians-soap-notes", "technical-recruiter", "developer-git-terminal", "sql-data-analytics"):
            self.assertIn(slug, out)

    def test_pack_export_all_formats_and_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            for fmt in ("slashtype", "raycast", "espanso", "textexpander", "atext", "macos", "alfred"):
                out_file = td / f"clinical.{ 'alfredsnippets' if fmt == 'alfred' else 'plist' if fmt == 'macos' else 'yml' if fmt == 'espanso' else 'csv' if fmt in ('textexpander', 'atext') else 'json' }"
                res = run_cli("--pack", "clinical", "--to", fmt, "-o", str(out_file), "--seats", "10")
                self.assertEqual(res.returncode, 0, f"{fmt}: {res.stderr.decode()}")
                self.assertTrue(out_file.exists())
                # Round-trip back to slashtype JSON and assert 20 snippets survive!
                rt = run_cli(str(out_file), "--to", "slashtype", "--quiet")
                self.assertEqual(rt.returncode, 0, f"roundtrip {fmt}: {rt.stderr.decode()}")
                rows = json.loads(rt.stdout.decode())
                self.assertEqual(len(rows), 20, f"{fmt} lost rows: got {len(rows)}")
                soap = next(r for r in rows if r["keyword"] == "/soap")
                self.assertIn("Subjective:", soap["text"])
                self.assertIn("[interval update]", soap["text"])
                self.assertIn("\n", soap["text"])

    def test_textexpander_csv_placeholders_and_multiline(self):
        sample = 'abbreviation,snippet,label\n;ack,"Hi %|,\nDate: %Y-%m-%d\nLink: %clipboard",Ack\n;dup,"dup",Dup\n;dup,"dup2",Dup2\n,"missing kw",NoKw\n'
        res = run_cli("-", "--from", "textexpander", "--to", "slashtype", "--audit-json", stdin_bytes=sample.encode())
        self.assertEqual(res.returncode, 0, res.stderr.decode())
        audit = json.loads(res.stdout.decode())
        self.assertEqual(audit["snippets"], 2)
        self.assertEqual(audit["duplicates"], 1)
        self.assertEqual(audit["no_keyword"], 1)
        self.assertEqual(audit["placeholders_converted"], 3)

        conv = run_cli("-", "--from", "textexpander", "--to", "slashtype", "--quiet", stdin_bytes=sample.encode())
        rows = json.loads(conv.stdout.decode())
        self.assertIn("{cursor}", rows[0]["text"])
        self.assertIn("{date}", rows[0]["text"])
        self.assertIn("{clipboard}", rows[0]["text"])

    def test_textexpander_xml_plist(self):
        payload = {
            "snippetsTE2": [
                {"abbreviation": ";sig", "plainText": "Best,\n%clipboard", "label": "Sig", "snippetType": 0},
                {"abbreviation": ";js", "plainText": "console.log(1)", "label": "Script", "snippetType": 3},
            ]
        }
        raw = plistlib.dumps(payload)
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "group.textexpander"
            p.write_bytes(raw)
            res = run_cli(str(p), "--to", "slashtype", "--quiet")
            self.assertEqual(res.returncode, 0, res.stderr.decode())
            rows = json.loads(res.stdout.decode())
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["keyword"], ";sig")
            self.assertIn("{clipboard}", rows[0]["text"])

    def test_macos_plist_with_slash(self):
        raw = plistlib.dumps([{"shortcut": "addr", "phrase": "123 Main St"}])
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "Text Substitutions.plist"
            p.write_bytes(raw)
            res = run_cli(str(p), "--slash", "--to", "slashtype", "--quiet")
            self.assertEqual(res.returncode, 0, res.stderr.decode())
            rows = json.loads(res.stdout.decode())
            self.assertEqual(rows[0]["keyword"], "/addr")

    def test_textblaze_export(self):
        snippets = [
            {"name": "Hello", "shortcut": "/hello", "type": "html", "text": "Hi {formtext: name=first name; default=Sam}, by {time: MMMM D, YYYY; shift=2W}. {clipboard}{cursor}", "html": "<p>Hi</p>"},
            {"name": "Menu", "shortcut": "/menu", "type": "text", "text": "{formmenu: Low; default=High} {=1+1} {time: MMMM Do} {time: YYYY; at=2026-01-01}"},
            {"name": "None", "shortcut": "", "type": "text", "text": "x"},
        ]
        raw = json.dumps({"version": 7, "folders": [{"name": "Work", "app": "TEXT", "snippets": snippets}, {"name": "Empty"}]}).encode()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "text-blaze.json"
            path.write_bytes(raw)
            audit = json.loads(run_cli(str(path), "--audit-json").stdout.decode())
            self.assertEqual((audit["source"], audit["snippets"], audit["no_keyword"], audit["placeholders_converted"]), ("textblaze", 2, 1, 3))
            rows = json.loads(run_cli(str(path), "--to", "raycast", "--quiet").stdout.decode())
        self.assertEqual(rows[0]["text"], 'Hi [first name], by {date format="MMMM d, yyyy" offset="+2w"}. {clipboard}{cursor}')
        self.assertEqual(rows[1]["text"], snippets[1]["text"])

    def test_alfred_prefix_suffix(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "team.alfredsnippets"
            with zipfile.ZipFile(p, "w") as zf:
                zf.writestr("info.plist", plistlib.dumps({"snippetkeywordprefix": ";", "snippetkeywordsuffix": "!"}))
                zf.writestr("one [UID1].json", json.dumps({"alfredsnippet": {"keyword": "hi", "name": "Greeting", "snippet": "Hello [name]"}}))
            res = run_cli(str(p), "--to", "slashtype", "--quiet")
            self.assertEqual(res.returncode, 0, res.stderr.decode())
            rows = json.loads(res.stdout.decode())
            self.assertEqual(rows[0]["keyword"], ";hi!")
            self.assertEqual(rows[0]["text"], "Hello [name]")


if __name__ == "__main__":
    unittest.main(verbosity=2)
