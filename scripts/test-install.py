#!/usr/bin/env python3
"""Exercise installation mode defaults and explicit overrides in isolation."""

import os
from pathlib import Path
import subprocess
import tempfile
import unittest


REPOSITORY = Path(__file__).resolve().parent.parent


class InstallModeTests(unittest.TestCase):
    def test_install_modes(self):
        cases = (
            ("agents", None, "copy"),
            ("templates", None, "link"),
            ("agents", "--link", "link"),
            ("templates", "--copy", "copy"),
        )
        for component, flag, expected_mode in cases:
            with self.subTest(component=component, flag=flag):
                with tempfile.TemporaryDirectory() as directory:
                    destination = Path(directory)
                    environment = dict(os.environ, CODEX_HOME=directory)
                    command = [str(REPOSITORY / "scripts/install.sh"), component]
                    if flag:
                        command.append(flag)
                    subprocess.run(command, env=environment, check=True, capture_output=True)
                    state = destination / "codex-skills-install" / component
                    self.assertEqual((state / "mode").read_text().strip(), expected_mode)
                    for entry in (state / "manifest").read_text().splitlines():
                        _, source, target, _ = entry.split("|")
                        self.assertEqual(Path(target).is_symlink(), expected_mode == "link")
                        self.assertEqual(Path(target).read_bytes(), Path(source).read_bytes())
                    subprocess.run(
                        [str(REPOSITORY / "scripts/verify.sh"), "--installed", component],
                        env=environment, check=True, capture_output=True,
                    )


if __name__ == "__main__":
    unittest.main()
