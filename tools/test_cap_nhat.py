import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cap_nhat  # noqa: E402

U = "https://github.com/tsumind-org/a-b/releases/download/v{0}/a-b_{0}.exe"
GOC = json.dumps({"version": "1.0", "architecture": {"64bit": {"url": [U.format("1.0"), U.format("1.0") + "#/x.exe"],
                 "hash": ["a" * 64, "b" * 64]}}, "bin": "x.exe"})
MOI = {"ten": "a-b", "tu": "1.0", "den": "1.1", "hash": ["c" * 64, "d" * 64]}


class CapNhat(unittest.TestCase):
    def test_ap(self):
        m = json.loads(cap_nhat.ap_vao(GOC, MOI))
        x64 = m["architecture"]["64bit"]
        self.assertEqual((m["version"], x64["hash"], m["bin"]), ("1.1", MOI["hash"], "x.exe"))
        self.assertEqual(x64["url"][0], U.format("1.1"))

    def test_tu_choi(self):
        for sua in ({"tu": "0.9"}, {"den": '1.1", "pre_install": "x'}, {"den": "../1"}, {"hash": ["c" * 64]}, {"hash": ["c" * 64, "z"]},
                    {"hash": "c" * 64}, {"ten": "../x"}, {"pre_install": "calc"}):
            with self.subTest(sua), self.assertRaises(SystemExit):
                cap_nhat.ap_vao(GOC, {**MOI, **sua})


if __name__ == "__main__":
    unittest.main()
