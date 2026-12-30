#!/usr/bin/env python3
"""UTF-8 파일명 플래그를 보장하는 ZIP 패키징 유틸.

배경: 로케일이 비어 있는 환경에서 Info-ZIP `zip` 명령은 한글 파일명에
UTF-8 플래그(0x800)를 설정하지 않아, 일부 해제 도구에서 이름이 깨진다.
이 스크립트는 python zipfile로 패키징해 플래그를 보장하고, 생성 직후
자체 검증(플래그 누락 0건)까지 수행한다.

사용: python3 pack_zip.py <출력.zip> <루트디렉터리> [-x 제외패턴 ...]
제외패턴은 fnmatch 형식(예: '*.png' '*.mp4').
"""
import sys, zipfile, fnmatch
from pathlib import Path


def pack(out_path: str, root_dir: str, excludes: list[str]) -> int:
    root = Path(root_dir)
    out = Path(out_path)
    if out.exists():
        out.unlink()
    n = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(root.rglob("*")):
            if not p.is_file():
                continue
            rel = root.name + "/" + str(p.relative_to(root))
            if any(fnmatch.fnmatch(rel, pat) or fnmatch.fnmatch(p.name, pat) for pat in excludes):
                continue
            z.write(p, rel)
            n += 1
    # 자체 검증: non-ASCII 이름 전수에 UTF-8 플래그
    z = zipfile.ZipFile(out)
    bad = [i.filename for i in z.infolist()
           if any(ord(c) > 127 for c in i.filename) and not (i.flag_bits & 0x800)]
    if bad:
        print(f"FAIL: UTF-8 플래그 누락 {len(bad)}건", file=sys.stderr)
        return 1
    print(f"OK: {out} · {n}파일 · 플래그 누락 0")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(2)
    out_p, root_p = args[0], args[1]
    exc = [a for a in args[2:] if a != "-x"]
    sys.exit(pack(out_p, root_p, exc))
