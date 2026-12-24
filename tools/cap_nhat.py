#!/usr/bin/env python3
"""Chuyen ban nang goi tu may cai thu (KHONG co khoa) sang may day len main (co deploy key) trong excavator.yml.

May cai thu chay ma tai tu mang, nen may giu khoa chi nhan so phien ban va ma bam roi tu ap vao manifest tren main:
moi truong khac (lenh cai, script, url sang kho khac) khong the doi theo duong nay.

  python3 tools/cap_nhat.py xuat               # in JSON; loi neu checkver doi gi ngoai phien ban va ma bam
  CAP_NHAT='<JSON>' python3 tools/cap_nhat.py ap   # ap vao bucket/ va sinh lai catalog.json
"""
from __future__ import annotations

import json
import os
import subprocess
import sys

import catalog


def ds_bam(m: dict) -> list[str]:
    out = []
    for c in [m] + list(m.get("architecture", {}).values()):
        b = c.get("hash", [])
        out += [b] if isinstance(b, str) else b
    return out


def ap_vao(van_ban: str, moi: dict) -> str:
    """Van ban manifest sau khi doi phien ban va ma bam; dung neu du lieu sai khuon hoac manifest da doi."""
    if set(moi) != {"ten", "tu", "den", "hash"} or not isinstance(moi["ten"], str) or not catalog.TEN.fullmatch(moi["ten"]):
        sys.exit("du lieu cap nhat sai khuon")
    ten, tu, den, bam = moi["ten"], moi["tu"], moi["den"], moi["hash"]
    cu = json.loads(van_ban)
    if cu["version"] != tu:
        sys.exit(f"{ten}: main dang o {cu['version']}, khong phai {tu}")
    if not isinstance(den, str) or not catalog.PHIEN_BAN.fullmatch(den):
        sys.exit(f"{ten}: version sai khuon: {den!r}")
    bam_cu = ds_bam(cu)
    if not isinstance(bam, list) or len(bam) != len(bam_cu) or not all(isinstance(h, str) and catalog.MA_BAM.fullmatch(h) for h in bam):
        sys.exit(f"{ten}: ma bam sai khuon")
    ra = van_ban.replace(tu, den)
    for a, b in zip(bam_cu, bam):
        ra = ra.replace(a, b)
    catalog.kiem_manifest(ten, json.loads(ra))
    return ra


def xuat() -> list[dict]:
    out = []
    for f in sorted((catalog.GOC / "bucket").glob("*.json")):
        goc = subprocess.run(["git", "show", f"HEAD:bucket/{f.name}"], cwd=catalog.GOC, capture_output=True, check=True).stdout.decode("utf-8")
        cu, nay = json.loads(goc), json.loads(f.read_text(encoding="utf-8"))
        if cu == nay:
            continue
        moi = {"ten": f.stem, "tu": cu["version"], "den": nay["version"], "hash": ds_bam(nay)}
        if json.loads(ap_vao(goc, moi)) != nay:
            sys.exit(f"{f.stem}: checkver doi ca truong khac ngoai phien ban va ma bam - nang bang PR")
        out.append(moi)
    return out


def ap(ds: list) -> None:
    if not isinstance(ds, list) or not ds:
        sys.exit("khong co ban nang nao")
    for moi in ds:
        if not isinstance(moi, dict) or not isinstance(moi.get("ten"), str) or not catalog.TEN.fullmatch(moi["ten"]):
            sys.exit("ten goi sai khuon")
        f = catalog.GOC / "bucket" / f"{moi['ten']}.json"
        f.write_bytes(ap_vao(f.read_bytes().decode("utf-8"), moi).encode("utf-8"))
        print(f"{moi['ten']}: {moi['tu']} -> {moi['den']}")
    catalog.main()


if __name__ == "__main__":
    if sys.argv[1:] == ["xuat"]:
        print(json.dumps(xuat()))
    elif sys.argv[1:] == ["ap"]:
        ap(json.loads(os.environ["CAP_NHAT"]))
    else:
        sys.exit(__doc__)
