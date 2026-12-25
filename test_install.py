import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from install import BASE, FILES, STATE


class InstallerTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=BASE.parent)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "мой проект"
        self.root.mkdir()

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(BASE / "install.py"), *args],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr + result.stdout)

    def snapshot(self):
        return {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def test_new(self):
        self.cli()
        self.cli("--dry-run")
        self.cli("--check", ok=False)
        self.assertFalse(list(self.root.iterdir()))
        self.cli("--apply")
        self.cli("--check")
        before = self.snapshot()
        self.assertEqual(len(before), len(FILES) + 1)
        self.cli("--apply")
        self.cli("--rollback", "--dry-run")
        self.assertEqual(before, self.snapshot())
        self.cli("--rollback")
        self.cli("--rollback")
        self.assertFalse(list(self.root.iterdir()))

    def test_existing(self):
        rules = self.root / "CLAUDE.md"
        rules.write_text("Мои правила", encoding="utf-8")
        (self.root / "docs").mkdir()
        self.cli("--apply")
        self.cli("--check")
        product = self.root / "docs/PRODUCT.md"
        product.write_text("Мой продукт", encoding="utf-8")
        self.cli("--apply")
        self.cli("--rollback")
        self.assertEqual(self.snapshot(), {rules: "Мои правила".encode(),
                                           product: "Мой продукт".encode()})

    def test_link(self):
        (self.root / "docs").symlink_to(self.root.parent, target_is_directory=True)
        self.cli("--apply", ok=False)
        self.assertFalse((self.root / STATE).exists())

    def test_foreign_manifest(self):
        state = self.root / STATE
        state.write_text("{}", encoding="utf-8")
        self.cli("--apply", ok=False)
        self.cli("--rollback", ok=False)
        self.assertEqual(state.read_text(), "{}")

    def test_invalid_path(self):
        self.cli("--apply")
        state = self.root / STATE
        data = json.loads(state.read_text())
        data["files"]["../other"] = []
        state.write_text(json.dumps(data))
        before = self.snapshot()
        self.cli("--rollback", ok=False)
        self.assertEqual(before, self.snapshot())

    def test_skill_names(self):
        skills = list((BASE / "templates/.claude/skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 4)
        for skill in skills:
            self.assertIn(f"name: {skill.parent.name}\n", skill.read_text(encoding="utf-8"))
