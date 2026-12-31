# Private Text Expander Migration & Shortcut Compatibility Matrix (2026–2027)

When leaving a discontinued, maintenance-mode, or subscription-locked text expander, the first question is not pricing — it is **which of your real shortcuts will keep working without breaking**.

Every rule below matches the exact parser and expansion engine used by [Slashtype](https://slashtype.co/import-snippets?utm_source=github-compat-matrix) (100% browser-local compatibility check — nothing is uploaded and no account is required).

## Check Your Own Export in Private (Zero Upload, Zero Account)

| Leaving | Status (Dec 2026) | Export / Input | Private Browser-Local Check |
|---|---|---|---|
| **Beeftext** (Windows) | Maintenance mode (v16.0, Dec 2022; no sync or Mac) | JSON backup or CSV | [Check Beeftext combos](https://slashtype.co/beeftext-alternative?utm_source=github-compat-matrix#check-snippets) |
| **OSlash** | Discontinued SaaS | CSV / JSON or paste `/kw = text` | [Check OSlash /shortcuts](https://slashtype.co/oslash-alternative-mac?utm_source=github-compat-matrix#check-snippets) |
| **Magical** | Pivoted to healthcare AI; no built-in export button | Paste `//kw = text` or CSV | [Check Magical shortcuts](https://slashtype.co/magical-alternative-mac?utm_source=github-compat-matrix#check-snippets) |
| **TextExpander** (Mac & Windows) | Subscription ($60–$120/seat/yr) | `.csv` or `.textexpander` plist | [Check TextExpander export](https://slashtype.co/textexpander-alternative?utm_source=github-compat-matrix#check-snippets) |
| **Text Blaze** | Per-seat subscription | Export all folders `.json` | [Check Text Blaze JSON](https://slashtype.co/text-blaze-alternative?utm_source=github-compat-matrix#check-snippets) |
| **AutoHotkey** (`.ahk`) | Script-based, Windows only | `.ahk` script or paste `::kw::text` | [Check AutoHotkey hotstrings](https://slashtype.co/autohotkey-hotstrings?utm_source=github-compat-matrix#check-snippets) |
| **Quicktext** (Thunderbird) | Thunderbird-only | Quicktext JSON or legacy XML | [Check Quicktext export](https://slashtype.co/quicktext-alternative?utm_source=github-compat-matrix#check-snippets) |
| **PhraseExpress** | $99.95/seat work licence; encrypted `.pexdb` | Paste from printed phrase list or CSV | [Check PhraseExpress shortcuts](https://slashtype.co/phraseexpress-alternative?utm_source=github-compat-matrix#check-snippets) |
| **aText** | Local folder sync | Headerless CSV | [Check aText CSV](https://slashtype.co/atext-alternative?utm_source=github-compat-matrix#check-snippets) |
| **Espanso** | Open source YAML | `match/base.yml` | [Check Espanso YAML](https://slashtype.co/espanso-alternative?utm_source=github-compat-matrix#check-snippets) |
| **Raycast Snippets** | Cloud sync requires Pro | Export Snippets `.json` | [Check Raycast JSON](https://slashtype.co/raycast-snippets?utm_source=github-compat-matrix#check-snippets) |
| **Alfred Snippets** | Mac-only Powerpack | `.alfredsnippets` archive | [Check Alfred collection](https://slashtype.co/alfred-snippets?utm_source=github-compat-matrix#check-snippets) |
| **macOS Text Replacements** | iCloud-only, skips some apps | `Text Substitutions.plist` | [Check Mac .plist](https://slashtype.co/mac-text-replacements?utm_source=github-compat-matrix#check-snippets) |

## Honest Per-Macro Compatibility Reference

| Source App | Auto-Converted & Ready | Flagged as Needs Review (Types Literally) | Skipped (Will Not Import) |
|---|---|---|---|
| **Beeftext** | `#{clipboard}`, `#{cursor}`, `#{date}`, `#{time}`, `#{dateTime:...}` | `#{input:...}` (1-click → `[blank]`), `#{powershell:...}`, `#{key:...}`, `#{combo:...}`, `#{envVar:...}` | Disabled combos (`enabled: false`), HTML combos (`useHtml: true`) |
| **TextExpander** | `%clipboard`, `%|`, `%Y/%m/%d` + date math `%@+1D`, `%filltext` & `%fillarea` → Tab `[blanks]` | `%fillpopup:...%` (1-click → `[blank]`), `%fillpart`, `%key:...%`, nested `%snippet:...%` | AppleScript, Shell, and JavaScript snippets (`snippetType >= 2`) |
| **Text Blaze** | `{clipboard}`, `{cursor}`, `{time: ...; shift=...}`, `{formtext}`, `{formparagraph}`, `{formdate}` → Tab `[blanks]` | `{formmenu:...}` (1-click → `[blank]`), `{if:...}`, `{=...}`, `{key:...}`, `{click}`, `{site:...}` | None (HTML snippets import as plain text) |
| **AutoHotkey** | `::kw::text`, multi-line `( ... )`, `{Enter}`, `{Tab}`, `` `n ``, trailing `{Left N}` → `{cursor}` | — | Script hotstrings (`:X:`, `{` block), key-press macros (`^v`, etc.) |
| **Quicktext** | `[[CLIPBOARD]]`, `[[CURSOR]]`, `[[DATE]]`, `[[TIME]]`, `[[TO=...]]`/`[[INPUT=...]]` → Tab `[blanks]` | `[[COUNTER]]`, `[[HEADER]]`, other `[[TAGS]]` | `[[SCRIPT=...]]`, `[[URL=...]]`, `[[FILE=...]]`, `[[IMAGE=...]]` |
| **Espanso** | `$|$` → `{cursor}`, `date`, `clipboard`, and `echo` variables | `shell`, `script`, `form`, `random` `{{variables}}` | Regex triggers (`regex:`), form/image/HTML/Markdown-only matches |
| **Raycast** | `{clipboard}`, `{cursor}`, `{date}`, `{time}`, `{day}`, `{uuid}`, plain `{argument name="..."}` → Tab `[blanks]` | Dropdown `{argument options="..."}` (1-click → `[blank]`), `{selection}` | Entries saved with no keyword |
| **Alfred** | Collection prefix + suffix applied automatically; `{date +1d}`, `{clipboard}`, `{cursor}` | Historical clipboard items like `{clipboard:1}` | Non-snippet files in archive |
| **Magical / OSlash / PhraseExpress** | Plain-text replies, `/slash` or `//` prefixes, `[blanks]`, `{date}`, `{clipboard}` | `{{Company Name}}` web-scrape variables & `{#input ...}` macros (1-click → `[blank]`) | Entries with no keyword or spaces in keyword |

## Trigger & Overlap Rules Checked Automatically

1. **Plain-word shortcuts** (e.g. `omw`, `addr`): Wait for a space, Return, or punctuation and match an initial capital (`Omw` → `On my way!`), or toggle the `/` prefix in the checker so they fire immediately on the last letter.
2. **Prefix overlaps** (e.g. `/addr` and `/addr2`): Flagged automatically — the shorter keyword waits for space, Return, or punctuation so the longer keyword can still be typed.
3. **Inline editing & selective staging**: Fix any flagged macro in your browser tab (or click **Keep ready only**), test each shortcut live in the browser box, and carry only your verified shortcuts into a free 20-snippet library or a flat-price Personal/Team library.
