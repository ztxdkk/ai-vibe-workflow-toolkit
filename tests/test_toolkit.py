from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
SKILLS = REPO / "skills"


def run_script(relative: str, *args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SKILLS / relative), *args],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    )


class ToolkitTests(unittest.TestCase):
    def test_skill_metadata_matches_directory(self) -> None:
        for skill in sorted(SKILLS.glob("portable-*")):
            text = (skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), skill)
            frontmatter = text.split("---", 2)[1]
            name = re.search(r"^name:\s*(.+)$", frontmatter, re.MULTILINE)
            description = re.search(r"^description:\s*(.+)$", frontmatter, re.MULTILINE)
            self.assertIsNotNone(name, skill)
            self.assertIsNotNone(description, skill)
            self.assertEqual(name.group(1).strip(), skill.name)
            self.assertGreater(len(description.group(1).strip()), 30)

            agent = (skill / "agents" / "openai.yaml").read_text(encoding="utf-8")
            self.assertIn(f"${skill.name}", agent)
            short = re.search(r'^\s*short_description:\s*"(.+)"$', agent, re.MULTILINE)
            self.assertIsNotNone(short, skill)
            self.assertGreaterEqual(len(short.group(1)), 25)
            self.assertLessEqual(len(short.group(1)), 64)

    def test_project_state_inventory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("# Rules\n", encoding="utf-8")
            (root / "PROJECT_STATUS.md").write_text("# Status\n", encoding="utf-8")
            (root / "pyproject.toml").write_text("[project]\nname='demo'\n", encoding="utf-8")
            result = run_script("portable-project-state/scripts/inspect_project_state.py", str(root), "--json")
            payload = json.loads(result.stdout)
            self.assertEqual(payload["project_root"], str(root.resolve()))
            self.assertEqual(len(payload["status_candidates"]), 1)
            self.assertEqual(len(payload["rule_entries"]), 1)
            self.assertIn(str((root / "pyproject.toml").resolve()), payload["manifests"])
            self.assertEqual(payload["warnings"], [])

    def test_collaboration_init_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            relative = "portable-ai-collaboration/scripts/init_collaboration.py"
            first = json.loads(run_script(relative, "init", str(root), "--json").stdout)
            self.assertEqual(len(first["created"]), 5)
            contract = root / "AI_COLLAB.md"
            contract.write_text("# Keep this exact content\n", encoding="utf-8")
            second = json.loads(run_script(relative, "init", str(root), "--json").stdout)
            self.assertEqual(second["created"], [])
            self.assertEqual(len(second["skipped_existing"]), 5)
            self.assertEqual(contract.read_text(encoding="utf-8"), "# Keep this exact content\n")

    def test_release_audit_detects_archive_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "candidate.zip"
            with zipfile.ZipFile(archive, "w") as handle:
                handle.writestr("../escape.txt", "synthetic")
            result = run_script(
                "portable-release-audit/scripts/inspect_candidate.py",
                str(archive),
                "--hash",
                "--json",
            )
            payload = json.loads(result.stdout)
            self.assertEqual(payload["kind"], "zip")
            self.assertEqual(payload["unsafe_paths"], ["../escape.txt"])
            self.assertRegex(payload["sha256"], r"^[0-9a-f]{64}$")

    def test_worklog_is_opt_in_and_external_to_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = os.environ.copy()
            env["CODEX_WORKLOG_DIR"] = tmp
            relative = "portable-worklog/scripts/worklog.py"
            run_script(
                relative,
                "add",
                "--date", "2026-01-02",
                "--project", "Synthetic Demo",
                "--summary", "Validated a portable workflow",
                "--next", "Review the evidence",
                env=env,
            )
            result = run_script(relative, "report", "--period", "day", "--date", "2026-01-02", env=env)
            self.assertIn("Synthetic Demo", result.stdout)
            self.assertTrue((Path(tmp) / "entries.jsonl").is_file())
            self.assertFalse((SKILLS / "portable-worklog" / "entries.jsonl").exists())

    def test_repository_has_no_obvious_secret_or_home_path(self) -> None:
        patterns = {
            "macOS home path": re.compile(r"/Users/[A-Za-z0-9._-]+/"),
            "Windows home path": re.compile(r"[A-Za-z]:\\\\Users\\\\[^\\\\\s]+"),
            "private key": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
            "GitHub token": re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
            "OpenAI-style key": re.compile(r"sk-[A-Za-z0-9]{20,}"),
        }
        text_suffixes = {".md", ".py", ".yaml", ".yml", ".toml", ".txt"}
        for path in REPO.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix not in text_suffixes:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for label, pattern in patterns.items():
                self.assertIsNone(pattern.search(text), f"{label} in {path.relative_to(REPO)}")


if __name__ == "__main__":
    unittest.main()
