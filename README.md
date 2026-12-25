# Alfred, Espanso & Raycast Snippets Cross-Launcher Migration Guide (2026-2027)

Complete schema reference and open dataset for moving Mac text-expansion snippets across **Alfred** (`.alfredsnippets`), **Espanso** (`base.yml`), **Raycast** (Export Snippets JSON), **TextExpander** (CSV), **aText** (CSV), and **macOS Text Substitutions** (`.plist`).

- **Free Multi-Format Browser Converter:** [slashtype.co/snippet-converter](https://slashtype.co/snippet-converter?utm_source=github-aer-guide)

## When the two Macs have different shortcuts

Choose a Raycast JSON file and an Alfred collection, or two exports from the same app. If both use `/reply` for different messages, choose one or give the second a new shortcut. [Compare both exports locally](https://slashtype.co/merge-snippets?utm_source=github-aer-guide&utm_medium=readme&utm_campaign=two-macs) and download the merged JSON for free. Your original files stay unchanged.

### Check an export before moving it

Choose your source and try a small export. First check a shortcut you use every day. Then check one with a placeholder, such as a date or clipboard reference. Review any skipped keywords and literal placeholders before switching.

- [Alfred collections](https://slashtype.co/alfred-snippets?utm_source=github-aer-guide#check-snippets) retain collection prefixes and suffixes. A prefix of `//` and a keyword of `reply` give you `//reply`.
- [Raycast JSON](https://slashtype.co/raycast-snippets?utm_source=github-aer-guide#check-snippets) can contain entries without a keyword. Assign a keyword to each one you want to move. A prompt such as `{argument}` stays literal.
- [Espanso YAML](https://slashtype.co/espanso-alternative?utm_source=github-aer-guide#check-snippets) can have several triggers per match. Each becomes a separate shortcut. The `$|$` cursor marker becomes `{cursor}`. Shell variables stay literal.

## Format Compatibility Matrix

| Source App | Export File | Sync between Macs | Direct Slashtype Import |
|---|---|---|---|
| **Alfred** | `.alfredsnippets` (zip) | Sync folder with Powerpack | Yes (preserves prefix/suffix) |
| **Raycast** | `.json` | Raycast Pro ($96/yr) | Yes (plus Raycast Store extension) |
| **Espanso** | `base.yml` (YAML) | Manual Git / iCloud | Yes (supports multi-triggers) |
| **TextExpander** | `.csv` or `.textexpander` | Pro $60 or Business $120 per user per year | Yes (header or headerless CSV) |
| **aText** | `.csv` | Cloud folder | Yes |
| **macOS Text Replacements** | `Text Substitutions.plist` | iCloud | Yes (auto-offers leading `/` prefix) |

Full JSON schema dataset: [`data/snippet-format-matrix-2027.json`](data/snippet-format-matrix-2027.json).

## Pricing After Migration
- **Slashtype Free**: 20 snippets on 1 Mac (native Swift menu-bar app, Apple Developer ID notarized).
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
- [Slashtype on Setapp](https://slashtype.co/setapp)
- **Localized Mac Switcher Guides:** [English](https://slashtype.co/textexpander-alternative) | [Deutsch](https://slashtype.co/de/textexpander-alternative-mac) | [Français](https://slashtype.co/fr/alternative-textexpander-mac) | [Español](https://slashtype.co/es/alternativa-textexpander-mac) | [Nederlands](https://slashtype.co/nl/textexpander-alternatief-mac) | [日本語](https://slashtype.co/ja/textexpander-mac)

## 2027 Renewal Comparison & Role Packs

- **TextExpander vs Raycast Pro vs Slashtype (3-year cost & sync comparison):** [slashtype.co/textexpander-vs-raycast-snippets](https://slashtype.co/textexpander-vs-raycast-snippets?utm_source=github-aer-guide)
- **Recruiter 20-Message Pack:** [slashtype.co/recruiting-text-expander-mac](https://slashtype.co/recruiting-text-expander-mac?utm_source=github-aer-guide)
- **Executive Assistant 20-Template Pack:** [slashtype.co/executive-assistant-text-expander-mac](https://slashtype.co/executive-assistant-text-expander-mac?utm_source=github-aer-guide)
- **Multilingual Customer Success 20-Template Pack (EN/DE/FR/ES/NL/JA):** [slashtype.co/multilingual-customer-success-text-expander-mac](https://slashtype.co/multilingual-customer-success-text-expander-mac?utm_source=github-aer-guide)
