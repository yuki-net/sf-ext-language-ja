# sf-ext-language-ja

Japanese (`ja-JP`) language pack for SnowFairy. Data only: no code, no build
step.

## Shape

- `extension.json` — package id `snowfairy.language.ja`, requiring the
  `snowfairy.extension` and `snowfairy.extension.contributions` contracts.
- `contributions.json` — the translation the Client applies.
- Release asset `snowfairy.language.ja.zip` — the extension directory itself,
  with `extension.json` and every file listed in `files` at the archive root.
  Unsigned; the host repository signs the copy it bundles.

## Status

The manifest and contributions exist in the host repository under
`external-extensions/language-ja/` and have not been moved here yet.

Until the Host stops carrying its own `ja-JP` bundle, an installed SnowFairy
still shows Japanese without this pack. Losing that fallback is the point of the
split: with the pack removed, `ja-JP` should disappear from the language list and
the UI should fall back to English.
