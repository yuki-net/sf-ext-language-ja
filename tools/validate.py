"""日本語言語パックの manifest と翻訳データを検証する。

検証対象はリポジトリ直下の `extension.json` と `contributions.json`。
Rust や外部ライブラリには依存しない（標準ライブラリのみ）。
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_ID = "snowfairy.language.ja"
LOCALE = "ja-JP"
TARGET = "snowfairy.core"
CONTRACTS = {"snowfairy.extension", "snowfairy.extension.contributions"}
VERSION_PATTERN = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")


class ValidationError(ValueError):
    pass


def _load(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ValidationError(f"ファイルがありません: {path.name}") from error
    except json.JSONDecodeError as error:
        raise ValidationError(f"JSON として読めません: {path.name}: {error}") from error


def validate_manifest(manifest: object) -> str:
    """manifest を検証し、拡張の version を返す。"""
    if not isinstance(manifest, dict):
        raise ValidationError("extension.json がオブジェクトではありません")
    if manifest.get("id") != PACKAGE_ID:
        raise ValidationError(f"id は {PACKAGE_ID} である必要があります: {manifest.get('id')!r}")
    version = manifest.get("version")
    if not isinstance(version, str) or not VERSION_PATTERN.match(version):
        raise ValidationError(f"version は X.Y.Z 形式である必要があります: {version!r}")
    requires = manifest.get("requires")
    if not isinstance(requires, list):
        raise ValidationError("requires が配列ではありません")
    contracts = set()
    for item in requires:
        if not isinstance(item, dict):
            raise ValidationError("requires の要素がオブジェクトではありません")
        contracts.add(item.get("contract"))
        if item.get("minimum") != "1.0.0" or item.get("maximum") != "1.0.0":
            raise ValidationError(f"契約の版範囲が想定外です: {item!r}")
    if contracts != CONTRACTS:
        raise ValidationError(f"requires の契約が一致しません: {sorted(contracts)}")
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        raise ValidationError("files が空、または配列ではありません")
    for name in files:
        if not isinstance(name, str) or "/" in name or "\\" in name or name in ("", ".", ".."):
            raise ValidationError(f"files の path が不正です: {name!r}")
        if not (ROOT / name).is_file():
            raise ValidationError(f"files に列挙されたファイルがありません: {name}")
    return version


def validate_contributions(document: object) -> int:
    """contributions を検証し、翻訳メッセージの件数を返す。"""
    if not isinstance(document, dict) or document.get("schema") != 1:
        raise ValidationError("contributions.json の schema は 1 である必要があります")
    translations = document.get("translations")
    if not isinstance(translations, list) or len(translations) != 1:
        raise ValidationError("translations は 1 件の配列である必要があります")
    translation = translations[0]
    if translation.get("target") != TARGET or translation.get("locale") != LOCALE:
        raise ValidationError(f"target / locale が想定と異なります: {translation.get('target')!r}, {translation.get('locale')!r}")
    messages = translation.get("messages")
    if not isinstance(messages, dict) or not messages:
        raise ValidationError("messages が空、またはオブジェクトではありません")
    for key, value in messages.items():
        if not isinstance(key, str) or not key:
            raise ValidationError("messages のキーが空です")
        if not isinstance(value, str) or not value.strip():
            raise ValidationError(f"messages の値が空です: {key}")
    return len(messages)


def validate(root: Path = ROOT) -> tuple[str, int]:
    global ROOT
    previous, ROOT = ROOT, root
    try:
        version = validate_manifest(_load(root / "extension.json"))
        count = validate_contributions(_load(root / "contributions.json"))
        return version, count
    finally:
        ROOT = previous


def main() -> int:
    try:
        version, count = validate()
    except ValidationError as error:
        print(f"検証に失敗しました: {error}", file=sys.stderr)
        return 1
    print(f"OK: {PACKAGE_ID} {version} ({count} messages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
