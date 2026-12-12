"""リリース用の未署名 zip（`snowfairy.language.ja.zip`）を作る。

zip の直下に `extension.json` と manifest の `files` に列挙されたファイルだけを入れる。
署名は本体（snowfairy）側の `tools.extensions.bundle` が行う。
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import zipfile

from validate import ROOT as DEFAULT_ROOT, validate

ASSET_NAME = "snowfairy.language.ja.zip"


def build(output: Path, root: Path = DEFAULT_ROOT) -> Path:
    version, _ = validate(root)
    manifest = json.loads((root / "extension.json").read_text(encoding="utf-8"))
    output.mkdir(parents=True, exist_ok=True)
    archive_path = output / ASSET_NAME
    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.write(root / "extension.json", "extension.json")
        for name in manifest["files"]:
            archive.write(root / name, name)
    digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    (output / "SHA256SUMS").write_text(f"{digest}  {ASSET_NAME}\n", encoding="ascii")
    print(f"built {archive_path} (version {version})")
    return archive_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="出力先ディレクトリ")
    args = parser.parse_args()
    try:
        build(args.output)
    except ValueError as error:
        print(f"パッケージを作れません: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
