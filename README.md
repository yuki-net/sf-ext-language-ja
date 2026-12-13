# sf-ext-language-ja

Japanese (`ja-JP`) language pack for SnowFairy. This is a data-only repository:
no code, no scripts, and no build step.

## Shape

- `extension.toml` — manifest: package id `snowfairy.language.ja`, its version,
  the required `extension` and `localizations` contracts, and the `ja-JP`
  localization entry.
- `ja-JP.json` — the translation table, a flat JSON object of message key to
  Japanese string.

## Package

Releases carry `snowfairy.language.ja.sfext`, a standard ZIP with
`extension.toml` and `ja-JP.json` at its root, plus `SHA256SUMS`. It is
unsigned; the host repository (`yuki-net/snowfairy`) signs the copy it bundles.

## CI

Validation belongs to `yuki-net/sf-ext-sdk`. `.github/workflows/ci.yml` calls its
`package-ci.yml` reusable workflow (pinned to `v0.2.0`), which checks
`extension.toml` and the files it declares and builds the `.sfext`.

## Release

1. Bump `version` in `extension.toml`.
2. Push a tag `vX.Y.Z` that matches that version.
3. `.github/workflows/release.yml` checks the tag, zips the two files, and
   uploads `snowfairy.language.ja.sfext` and `SHA256SUMS` to the existing
   GitHub Release for that tag.

## Origin

The data was moved from `yuki-net/snowfairy` at `external-extensions/language-ja/`
(tracking issue `yuki-net/snowfairy#664`, epic `#663`). The host's own `ja-JP`
UI strings still live in `assets/locales/ja-JP/` in the host repository; this
pack is the copy that is shipped and listed as a language.
