# sf-ext-language-ja

Japanese (`ja-JP`) language pack for SnowFairy. No Rust code and no build
step: the package is a manifest, a translation table, and a validator.

## Shape

- `extension.json` — package id `snowfairy.language.ja`, requiring the
  `snowfairy.extension` and `snowfairy.extension.contributions` contracts.
- `contributions.json` — the translation the Client applies.
- Release asset `snowfairy.language.ja.zip` — `extension.json` and every file
  listed in `files` at the archive root, plus `SHA256SUMS`. Unsigned; the host
  repository (`yuki-net/snowfairy`) signs the copy it bundles.

## Development

```sh
python tools/validate.py                 # manifest と翻訳データを検証
python -m unittest discover -s tests -v  # 単体テスト（標準ライブラリのみ）
python tools/package.py dist             # dist/snowfairy.language.ja.zip を作る
```

CI (`.github/workflows/ci.yml`) runs the three steps above on every pull request.

## Release

1. Bump `version` in `extension.json` and `contributions.json` only if the
   translation changes (the manifest version is the source of truth).
2. Push a tag `vX.Y.Z` that matches `extension.json`'s version.
3. `.github/workflows/release.yml` checks the tag, validates the pack, and
   uploads `snowfairy.language.ja.zip` and `SHA256SUMS` to that Release.

## Origin

The data was moved from `yuki-net/snowfairy` at `external-extensions/language-ja/`
(tracking issue `yuki-net/snowfairy#664`, epic `#663`). The host's own `ja-JP`
UI strings still live in `assets/locales/ja-JP/` in the host repository; this
pack is the copy that is shipped and listed as a language.
