from __future__ import annotations

import ast
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


class RepositoryIntegrityTests(unittest.TestCase):
    def test_required_desktop_files_exist(self) -> None:
        for relative_path in [
            "fractional_visualizer.py",
            "fractional_visualizer_core.py",
            "run_windows.bat",
            "README.md",
            "CHANGELOG.md",
            ".gitignore",
            ".gitattributes",
        ]:
            self.assertTrue((ROOT / relative_path).is_file(), relative_path)

    def test_browser_app_files_are_not_the_primary_app(self) -> None:
        for relative_path in [
            "index.html",
            "assets/app.js",
            "assets/styles.css",
            "tools/serve.py",
        ]:
            self.assertFalse((ROOT / relative_path).exists(), relative_path)

    def test_code_uses_standard_library_only(self) -> None:
        allowed_imports = {
            "__future__",
            "dataclasses",
            "math",
            "re",
            "tkinter",
            "fractional_visualizer_core",
        }
        for relative_path in ["fractional_visualizer.py", "fractional_visualizer_core.py"]:
            tree = ast.parse((ROOT / relative_path).read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        self.assertIn(alias.name.split(".")[0], allowed_imports)
                elif isinstance(node, ast.ImportFrom):
                    self.assertIn((node.module or "").split(".")[0], allowed_imports)


if __name__ == "__main__":
    unittest.main()
