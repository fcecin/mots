#!/usr/bin/env python3
"""Offline unit tests for the mots skill, blind_pair helper, and installer."""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "mots"
SKILL_MD = SKILL_DIR / "SKILL.md"
INSTALL_PY = SKILL_DIR / "scripts" / "install.py"
BLIND_PY = SKILL_DIR / "scripts" / "blind_pair.py"


class SkillMetadataTests(unittest.TestCase):
    def test_skill_frontmatter_and_relative_links(self) -> None:
        text = SKILL_MD.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
        parts = text.split("---\n", 2)
        self.assertGreaterEqual(len(parts), 3, "SKILL.md frontmatter must be closed")
        frontmatter = parts[1]
        self.assertRegex(frontmatter, r"(?m)^name:\s*mots\s*$")
        self.assertRegex(frontmatter, r"(?m)^description:\s*")

        # Verify every local relative markdown link resolves to an existing file.
        for match in re.finditer(r"\[[^\]]+\]\((\./[^)#]+)\)", text):
            rel = match.group(1)
            target = (SKILL_DIR / rel).resolve()
            self.assertTrue(target.exists(), f"Broken link in SKILL.md: {rel}")

    def test_readme_links_resolve(self) -> None:
        readme = REPO_ROOT / "README.md"
        if not readme.exists():
            self.skipTest("README.md not yet created")
        text = readme.read_text(encoding="utf-8")
        for match in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", text):
            href = match.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            href_no_anchor = href.split("#", 1)[0]
            if not href_no_anchor:
                continue
            target = (REPO_ROOT / href_no_anchor).resolve()
            self.assertTrue(target.exists(), f"Broken link in README.md: {href}")


class BlindPairTests(unittest.TestCase):
    def test_blind_pair_hides_names_and_maps_roles(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            inc = root / "winner_old_v1_12345.jpg"
            chal = root / "fresh_challenger_v9_99999.png"
            inc.write_bytes(b"incumbent-bytes")
            chal.write_bytes(b"challenger-bytes")
            out_dir = root / "scratch"

            proc = subprocess.run(
                [
                    sys.executable,
                    str(BLIND_PY),
                    "--round",
                    "3",
                    "--out-dir",
                    str(out_dir),
                    "--incumbent",
                    str(inc),
                    "--challenger",
                    str(chal),
                    "--order",
                    "alternate",
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            data = json.loads(proc.stdout)
            self.assertEqual(data["round"], 3)
            # Odd round in alternate mode puts challenger in Image 1, incumbent in Image 2.
            self.assertEqual(data["slot_to_role"]["Image 1"], "challenger")
            self.assertEqual(data["slot_to_role"]["Image 2"], "incumbent")

            img1 = Path(data["blinded_paths"]["Image 1"])
            img2 = Path(data["blinded_paths"]["Image 2"])
            self.assertEqual(img1.name, "r3_img1.png")
            self.assertEqual(img2.name, "r3_img2.jpg")
            self.assertEqual(img1.read_bytes(), b"challenger-bytes")
            self.assertEqual(img2.read_bytes(), b"incumbent-bytes")
            self.assertTrue(Path(data["manifest_path"]).is_file())

    def test_blind_pair_rejects_identical_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            img = root / "same.jpg"
            img.write_bytes(b"same")
            proc = subprocess.run(
                [
                    sys.executable,
                    str(BLIND_PY),
                    "--round",
                    "1",
                    "--out-dir",
                    str(root / "scratch"),
                    "--incumbent",
                    str(img),
                    "--challenger",
                    str(img),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(proc.returncode, 0)


class InstallerTests(unittest.TestCase):
    def test_install_status_idempotent_and_uninstall(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skills_dir = Path(tmp) / "skills"
            env_args = ["--agents-skills-dir", str(skills_dir)]

            # Install
            r1 = subprocess.run(
                [sys.executable, str(INSTALL_PY), "install", *env_args],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("linked", r1.stdout)
            link = skills_dir / "mots"
            self.assertTrue(link.is_symlink())
            self.assertEqual(link.resolve(), SKILL_DIR.resolve())

            # Idempotent re-install
            r2 = subprocess.run(
                [sys.executable, str(INSTALL_PY), "install", *env_args],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("already linked", r2.stdout)

            # Status
            st = subprocess.run(
                [sys.executable, str(INSTALL_PY), "status", *env_args],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("linked", st.stdout)

            # Uninstall
            un = subprocess.run(
                [sys.executable, str(INSTALL_PY), "uninstall", *env_args],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("removed", un.stdout)
            self.assertFalse(link.exists())

    def test_installer_refuses_conflict(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skills_dir = Path(tmp) / "skills"
            conflict = skills_dir / "mots"
            conflict.mkdir(parents=True)
            proc = subprocess.run(
                [sys.executable, str(INSTALL_PY), "install", "--agents-skills-dir", str(skills_dir)],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("Refusing", proc.stderr)


if __name__ == "__main__":
    unittest.main()
