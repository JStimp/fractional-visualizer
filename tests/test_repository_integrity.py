from __future__ import annotations

import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


class RepositoryIntegrityTests(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        for relative_path in [
            "index.html",
            "assets/app.js",
            "assets/styles.css",
            "tools/serve.py",
            "README.md",
            ".gitignore",
            ".gitattributes",
        ]:
            self.assertTrue((ROOT / relative_path).is_file(), relative_path)

    def test_static_app_uses_local_assets_only(self) -> None:
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="assets/styles.css"', html)
        self.assertIn('src="assets/app.js"', html)
        self.assertNotIn("http://", html)
        self.assertNotIn("https://", html)
        self.assertNotIn("//cdn", html.lower())

    def test_javascript_has_no_network_fetches(self) -> None:
        js = (ROOT / "assets/app.js").read_text(encoding="utf-8")
        forbidden = ["fetch(", "XMLHttpRequest", "import(", "http://", "https://"]
        for token in forbidden:
            self.assertNotIn(token, js)


if __name__ == "__main__":
    unittest.main()
