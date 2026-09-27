#!/usr/bin/env python3
"""Tests for hummbl-governance-intelligence site build and JSON CDN schemas."""

import json
import os
import subprocess
import sys
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PUBLIC_DIR = os.path.join(REPO_ROOT, "public")


class TestIntelligenceSiteBuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cmd = [sys.executable, os.path.join(REPO_ROOT, "tools", "build_site.py")]
        res = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True)
        assert res.returncode == 0, f"build_site.py failed: {res.stderr}"

    def test_public_html_exists_and_valid(self):
        index_file = os.path.join(PUBLIC_DIR, "index.html")
        self.assertTrue(os.path.isfile(index_file), "public/index.html must exist")
        with open(index_file, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("HUMMBL GOVERNANCE INTELLIGENCE", content)
        self.assertIn("Retroactive Tracers", content)
        self.assertIn("SHA-Pinned Dependencies", content)
        self.assertNotIn("https://cdn.", content)
        self.assertNotIn("unpkg.com", content)

    def test_json_cdn_endpoints(self):
        api_dir = os.path.join(PUBLIC_DIR, "api")
        self.assertTrue(os.path.isdir(api_dir))
        for filename in ["data.json", "tracers.json", "dependencies.json", "patterns.json"]:
            path = os.path.join(api_dir, filename)
            self.assertTrue(os.path.isfile(path), f"{filename} must exist")
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.assertTrue(isinstance(data, (dict, list)))

    def test_headers_and_manifest(self):
        headers_file = os.path.join(PUBLIC_DIR, "_headers")
        manifest_file = os.path.join(PUBLIC_DIR, "manifest.json")
        self.assertTrue(os.path.isfile(headers_file))
        self.assertTrue(os.path.isfile(manifest_file))
        with open(headers_file, "r", encoding="utf-8") as f:
            h = f.read()
            self.assertIn("Content-Security-Policy", h)
        with open(manifest_file, "r", encoding="utf-8") as f:
            m = json.load(f)
            self.assertEqual(m.get("short_name"), "Intelligence")


if __name__ == "__main__":
    unittest.main()
