import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "build-site.py"


class PublishTests(unittest.TestCase):
    def test_static_output_and_private_source_exclusion(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary)
            subprocess.run(["git", "init", "-q", str(source)], check=True)
            (source / "Letters").mkdir()
            (source / "Letters" / "A & B.md").write_text("# example")
            (source / "Manual.PDF").write_bytes(b"%PDF-1.4")
            (source / "Letter.eml").write_text(
                "From: a@example.com\nTo: b@example.com\nSubject: Example\n\nHello\n"
            )
            (source / "private.txt").write_text("not published")
            (source / ".hidden").mkdir()
            (source / ".hidden" / "private.md").write_text("not published")
            subprocess.run(["git", "-C", str(source), "add", "."], check=True)
            (source / "Untracked.md").write_text("not published")
            (source / "public").mkdir()
            (source / "public" / "old.html").write_text("stale")
            subprocess.run([sys.executable, str(SCRIPT)], cwd=source, check=True)
            output = source / "public"
            self.assertEqual((output / "Manual.PDF").read_bytes(), b"%PDF-1.4")
            self.assertEqual((output / "Letters" / "A & B.md").read_text(), "# example")
            self.assertIn("A%20%26%20B.md", (output / "Letters" / "index.html").read_text())
            self.assertIn("Letters/", (output / "index.html").read_text())
            self.assertIn("../", (output / "Letters" / "index.html").read_text())
            self.assertIn("letter/", (output / "index.html").read_text())
            self.assertIn("Hello", (output / "letter" / "index.html").read_text())
            self.assertTrue((output / "_mail" / "index.html").is_file())
            self.assertFalse(list(output.rglob("*.eml")))
            for name in ["private.txt", ".hidden", "Untracked.md", "old.html"]:
                self.assertFalse((output / name).exists())
            headers = (output / "_headers").read_text()
            self.assertIn("/_mail/attachments/*", headers)
            self.assertIn("Content-Disposition: attachment", headers)
            self.assertIn("/Letters/A%20%26%20B.md", headers)


if __name__ == "__main__":
    unittest.main()
