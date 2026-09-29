from __future__ import annotations

import json
import hashlib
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
            self.assertGreaterEqual(len(first["created"]), 5)
            contract = root / "AI_COLLAB.md"
            contract.write_text("# Keep this exact content\n", encoding="utf-8")
            second = json.loads(run_script(relative, "init", str(root), "--json").stdout)
            self.assertEqual(second["created"], [])
            self.assertGreaterEqual(len(second["skipped_existing"]), 5)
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

    def test_protocol_inspector_accepts_example_inbox(self) -> None:
        result = run_script(
            "portable-project-state/scripts/inspect_protocol.py",
            str(REPO / "examples" / "support-summary-assistant"),
            "--json",
        )
        payload = json.loads(result.stdout)
        self.assertEqual(payload["result"], "pass")
        self.assertEqual(len(payload["open_inbox_messages"]), 1)

    def test_protocol_inspector_rejects_missing_message_header(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            inbox = root / ".ai-collab" / "inbox" / "validator"
            inbox.mkdir(parents=True)
            (root / ".ai-collab" / "STATUS.md").write_text("- Phase: implementation\n", encoding="utf-8")
            (inbox / "bad.md").write_text("# Missing header\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SKILLS / "portable-project-state/scripts/inspect_protocol.py"), str(root), "--json"],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["result"], "fail")

    def test_protocol_inspector_rejects_overlapping_task_scopes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".ai-collab").mkdir()
            (root / ".ai-collab" / "STATUS.md").write_text("- Phase: implementation\n", encoding="utf-8")
            (root / ".ai-collab" / "TASKS.md").write_text(
                "## TASK-001 - One\n- Status: in-progress\n- Owner: implementer\n- Phase: implementation\n- Include: src/ui/\n\n"
                "## TASK-002 - Two\n- Status: ready\n- Owner: validator\n- Phase: implementation\n- Include: src/ui/dialog/\n",
                encoding="utf-8",
            )
            result = subprocess.run(
                [sys.executable, str(SKILLS / "portable-project-state/scripts/inspect_protocol.py"), str(root), "--json"],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("scope overlap", result.stdout)

    def test_protocol_inspector_rejects_illegal_phase_history(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            status = root / ".ai-collab"
            status.mkdir()
            (status / "STATUS.md").write_text(
                "- Phase: archived\n- Phase history: [discovery, archived]\n", encoding="utf-8"
            )
            result = subprocess.run(
                [sys.executable, str(SKILLS / "portable-project-state/scripts/inspect_protocol.py"), str(root), "--json"],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("illegal phase transition", result.stdout)

    def test_protocol_inspector_rejects_illegal_message_transition_and_duplicate_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            inbox = root / ".ai-collab" / "inbox" / "validator"
            inbox.mkdir(parents=True)
            header = """---
message_id: MSG-DUP
task_id: TASK-001
from: implementer
to: validator
created_at: 2026-09-27T10:00:00+08:00
priority: P1
status: verified
previous_status: open
project_phase: implementation
evidence_required: test
---
"""
            (inbox / "one.md").write_text(header, encoding="utf-8")
            (inbox / "two.md").write_text(header, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SKILLS / "portable-project-state/scripts/inspect_protocol.py"), str(root), "--json"],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("duplicate message_id", result.stdout)
            self.assertIn("illegal message transition", result.stdout)

    def test_collaboration_init_can_create_inboxes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            result = json.loads(run_script(
                "portable-ai-collaboration/scripts/init_collaboration.py",
                "init", tmp, "--create-inbox", "--json",
            ).stdout)
            self.assertIn("created_directories", result)
            self.assertTrue((Path(tmp) / ".ai-collab" / "inbox" / "validator").is_dir())

    def test_release_audit_reports_missing_candidate_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            candidate = Path(tmp) / "candidate.txt"
            candidate.write_text("candidate", encoding="utf-8")
            result = json.loads(run_script(
                "portable-release-audit/scripts/inspect_candidate.py",
                str(candidate), "--hash", "--json",
            ).stdout)
            self.assertEqual(result["evidence_status"], "not-proven")

    def test_release_audit_marks_stale_evidence_hash(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            candidate = Path(tmp) / "candidate.txt"
            candidate.write_text("candidate", encoding="utf-8")
            (Path(str(candidate) + ".evidence.json")).write_text(
                json.dumps({"candidate_id": "C-1", "version": "1", "candidate_sha256": "0" * 64, "evidence": {}}),
                encoding="utf-8",
            )
            result = json.loads(run_script(
                "portable-release-audit/scripts/inspect_candidate.py", str(candidate), "--hash", "--json",
            ).stdout)
            self.assertEqual(result["evidence_status"], "stale")

    def test_release_audit_rejects_shared_phone_tablet_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            candidate = Path(tmp) / "candidate.txt"
            candidate.write_text("candidate", encoding="utf-8")
            digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
            shared = {"kind": "visual", "candidate_id": "C-1", "version": "1", "timestamp": "2026-09-29T00:00:00Z", "device": "phone", "orientation": "landscape"}
            Path(str(candidate) + ".evidence.json").write_text(
                json.dumps({"candidate_id": "C-1", "version": "1", "candidate_sha256": digest, "evidence": [shared, shared]}),
                encoding="utf-8",
            )
            result = json.loads(run_script(
                "portable-release-audit/scripts/inspect_candidate.py", str(candidate), "--hash", "--json",
            ).stdout)
            self.assertEqual(result["evidence_status"], "blocked")

    def test_worklog_accepts_structured_protocol_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = os.environ.copy()
            env["CODEX_WORKLOG_DIR"] = tmp
            result = run_script(
                "portable-worklog/scripts/worklog.py", "add",
                "--project", "Synthetic Demo", "--summary", "Validated protocol",
                "--role", "validator", "--task-id", "TASK-001", "--phase", "static-validation",
                "--gate", "privacy-review", "--evidence", "synthetic-test",
                "--next-gate", "runtime-validation", "--date", "2026-01-03", env=env,
            )
            row = json.loads((Path(tmp) / "entries.jsonl").read_text(encoding="utf-8").splitlines()[0])
            self.assertEqual(row["role"], "validator")
            self.assertEqual(row["task_id"], "TASK-001")
            self.assertEqual(row["next_gate"], "runtime-validation")

            report = subprocess.run(
                [sys.executable, str(SKILLS / "portable-worklog/scripts/worklog.py"), "report", "--period", "day", "--date", "2026-01-03"],
                capture_output=True, text=True, env=env, check=True,
            )
            self.assertIn("validator", report.stdout)
            self.assertIn("static-validation", report.stdout)


if __name__ == "__main__":
    unittest.main()
