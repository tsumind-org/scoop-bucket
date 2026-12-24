import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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
        for sua in ({"tu": "0.9"}, {"den": '1.1", "pre_install": "x'}, {"den": "../1"}, {"den": "1.0"}, {"den": "0.9"}, {"hash": ["c" * 64]}, {"hash": ["c" * 64, "z"]},
                    {"hash": "c" * 64}, {"ten": "../x"}, {"pre_install": "calc"}):
            with self.subTest(sua), self.assertRaises(SystemExit):
                cap_nhat.ap_vao(GOC, {**MOI, **sua})

    def test_xuat_bo_qua_goi_la(self):
        """Goi doi ca duong dan kho thi bi bo qua, goi con lai van duoc nang."""
        with tempfile.TemporaryDirectory() as d:
            b = Path(d) / "bucket"
            b.mkdir()
            for ten in ("a-b", "la", "yen"):
                (b / f"{ten}.json").write_text(GOC, encoding="utf-8")
            for lenh in (["init", "-q"], ["add", "."], ["-c", "user.name=t", "-c", "user.email=t@t", "-c", "core.hooksPath=/dev/null", "commit", "-qm", "x"]):
                subprocess.run(["git", *lenh], cwd=d, check=True)
            nang = cap_nhat.ap_vao(GOC, MOI)
            (b / "a-b.json").write_text(json.dumps(json.loads(nang), indent=4), encoding="utf-8", newline="\r\n")
            (b / "la.json").write_text(nang.replace("tsumind-org", "nguoi-la"), encoding="utf-8")
            with mock.patch.object(cap_nhat.catalog, "GOC", Path(d)):
                self.assertEqual(cap_nhat.xuat(), ([MOI], ["la"]))


if __name__ == "__main__":
    unittest.main()
