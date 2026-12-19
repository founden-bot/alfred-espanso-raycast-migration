# Alfred, Espanso & Raycast Snippets Cross-Launcher Migration Guide (2026-2027)

Complete schema reference and open dataset for moving Mac text-expansion snippets across **Alfred** (`.alfredsnippets`), **Espanso** (`base.yml`), **Raycast** (Export Snippets JSON), **TextExpander** (CSV), **aText** (CSV), and **macOS Text Substitutions** (`.plist`).

- **Free Multi-Format Browser Converter:** [slashtype.co/snippet-converter](https://slashtype.co/snippet-converter?utm_source=github-aer-guide)
- **Alfred Multi-Mac Cloud Sync Guide:** [slashtype.co/alfred-snippets](https://slashtype.co/alfred-snippets?utm_source=github-aer-guide)
- **Espanso Native Swift Alternative:** [slashtype.co/espanso-alternative](https://slashtype.co/espanso-alternative?utm_source=github-aer-guide)
- **Raycast Snippets Sync Without $96/yr Pro:** [slashtype.co/raycast-snippets](https://slashtype.co/raycast-snippets?utm_source=github-aer-guide)

## Format Compatibility Matrix

| Source App | Export File | Native Multi-Mac Cloud Sync | Direct Slashtype Import |
|---|---|---|---|
| **Alfred** | `.alfredsnippets` (zip) | Requires Dropbox/iCloud folder | Yes (preserves prefix/suffix) |
| **Raycast** | `.json` | Raycast Pro ($96/yr) | Yes (plus Raycast Store extension) |
| **Espanso** | `base.yml` (YAML) | Manual Git / iCloud | Yes (supports multi-triggers) |
| **TextExpander** | `.csv` | $47.88-$119.52/user/yr | Yes (header or headerless CSV) |
| **aText** | `.csv` | Manual sync | Yes |
| **macOS Text Replacements** | `Text Substitutions.plist` | iCloud (often stalls) | Yes (auto-offers leading `/` prefix) |

Full JSON schema dataset: [`data/snippet-format-matrix-2027.json`](data/snippet-format-matrix-2027.json).

## Pricing After Migration
- **Slashtype Free**: 20 snippets on 1 Mac (native Swift menu-bar app, 620 KB, Apple Developer ID notarized).
- **Slashtype Personal Lifetime**: **$39 once for life** (unlimited snippets, up to 5 Macs).
- **Slashtype Team**: **$240/yr flat** (unlimited snippets, up to 25 Macs, zero per-seat fees).
## Official Slashtype Install Channels

Use the same cloud-synced snippet library across macOS, launchers, and browsers:

- **macOS App (Apple Developer ID signed & notarized)**: https://slashtype.co/download/Slashtype.dmg?utm_source=github
- **Homebrew Cask**: `brew install --cask founden-bot/slashtype/slashtype`
- **Raycast Store Extension**: https://www.raycast.com/slashtype/slashtype
- **Alfred Workflow**: https://slashtype.co/download/Slashtype.alfredworkflow?utm_source=github
- **Firefox Add-ons (Windows, Linux, macOS)**: https://addons.mozilla.org/addon/slashtype-text-expander/
- **Microsoft Edge Add-ons (Windows, Linux, macOS)**: https://microsoftedge.microsoft.com/addons/detail/lpmliicfbpblhgjpckomlainmdkkcbbp
- **Browser Extension Overview**: https://slashtype.co/browser-extension?utm_source=github
- **Free Zero-Login Snippet Converter (TextExpander, Raycast, Alfred, Espanso, aText, macOS .plist)**: https://slashtype.co/snippet-converter?utm_source=github

## Also Available On

- **Setapp (Membership & Single App):** [Slashtype on Setapp](https://go.setapp.com/stp1703?refAppID=2256)
- **Browser Extension (Windows / Linux / Edge / Firefox / Chromium):** [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/lpmliicfbpblhgjpckomlainmdkkcbbp) · [Firefox Add-ons](https://addons.mozilla.org/addon/slashtype-text-expander/) · [Open-source extension repo](https://github.com/founden-bot/slashtype-browser-extension)
- **Raycast Store:** [Slashtype on Raycast Store](https://www.raycast.com/slashtype/slashtype)

## Slashtype 0.3.3 Native Mac Desktop App & Install Options

Want built-in multi-Mac cloud sync without editing YAML files or paying $96/year for Raycast Pro? **Slashtype 0.3.3** is a native Swift macOS desktop app and menu bar companion (Apple Silicon + Intel, macOS 13+, notarized):

- **Direct DMG:** [Slashtype-0.3.3.dmg](https://slashtype.co/download/Slashtype-0.3.3.dmg)
- **Homebrew Cask:** `brew install --cask founden-bot/slashtype/slashtype`
- **Setapp (Membership & Single App):** [slashtype.co/setapp](https://slashtype.co/setapp)
- **Pricing:** Free for 20 snippets (1 Mac), **$39 once for life** (5 Macs, no subscription), or **$240/year flat** for up to 25 team Macs.
- **Localized Mac Switcher Guides:** [English](https://slashtype.co/textexpander-alternative) | [Deutsch](https://slashtype.co/de/textexpander-alternative-mac) | [Français](https://slashtype.co/fr/alternative-textexpander-mac) | [Español](https://slashtype.co/es/alternativa-textexpander-mac) | [Nederlands](https://slashtype.co/nl/textexpander-alternatief-mac) | [日本語](https://slashtype.co/ja/textexpander-mac)
