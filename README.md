# Alfred, Espanso & Raycast Snippets Cross-Launcher Migration Guide (2026-2027)

Complete schema reference and open dataset for moving Mac text-expansion snippets across **Alfred** (`.alfredsnippets`), **Espanso** (`base.yml`), **Raycast** (Export Snippets JSON), **TextExpander** (CSV), **aText** (CSV), and **macOS Text Substitutions** (`.plist`).

- **Live on Google Workspace Marketplace (Gmail Add-on):** [Slashtype for Gmail](https://workspace.google.com/marketplace/app/slashtype_text_expander_and_canned_respo/531809974917) — 1-click canned responses in Gmail web & mobile, **compose-only permission (cannot read your mail)**, 20 free snippets with your Google account, 29 languages, synced to Mac, Windows & phones ([slashtype.co/gmail](https://slashtype.co/gmail?utm_source=github-readme)).

- **Private Shortcut Compatibility Audit (13 apps, zero upload, zero account):** Check which of your real shortcuts from **Beeftext**, **OSlash**, **Magical**, **TextExpander**, **Text Blaze**, **AutoHotkey**, **Quicktext**, **PhraseExpress**, **aText**, **Espanso**, **Raycast**, **Alfred**, or **macOS** work as-is, need review (exact unconvertible tokens named), or skip before switching — see [`COMPATIBILITY.md`](./COMPATIBILITY.md) or test live in your browser at [slashtype.co/import-snippets](https://slashtype.co/import-snippets?utm_source=github-aer-guide).
- **Free Multi-Format Browser Converter:** [slashtype.co/snippet-converter](https://slashtype.co/snippet-converter?utm_source=github-aer-guide)

## Instant CLI Converter & Vertical Packs (`slashtype-convert` v1.1.0)

Convert snippet exports **100% locally in Terminal** (zero uploads, zero dependencies) or export **8 ready-to-use vertical snippet packs (127 shortcuts)** — customer support macros, 20 zero-PHI clinical SOAP/DAP/BIRP charting templates with Tab `[blanks]`, technical recruiting replies, developer Git/CLI, SQL analytics, DevOps/Kubernetes, AI prompts, and sales SDR.

### Install via Homebrew
```bash
brew install founden-bot/slashtype/slashtype-convert
```

### Or run zero-install in one command
```bash
curl -fsSL https://raw.githubusercontent.com/founden-bot/alfred-espanso-raycast-migration/main/bin/slashtype-convert | python3 - --list-packs
```

### Examples
```bash
# Convert TextExpander CSV to Slashtype JSON (with renewal savings audit)
slashtype-convert textexpander-export.csv --to slashtype -o slashtype.json --seats 10

# Convert Raycast JSON to Espanso YAML or Alfred .alfredsnippets
slashtype-convert raycast-snippets.json --to espanso -o base.yml
slashtype-convert raycast-snippets.json --to alfred -o migrated.alfredsnippets

# Export a ready-to-use vertical pack into any expander format
slashtype-convert --pack support --to slashtype -o support-macros.json
slashtype-convert --pack clinical --to raycast -o clinical-soap-notes.json
slashtype-convert --pack devtools --to espanso -o git-cli.yml
slashtype-convert --pack sql --to textexpander -o sql-analytics.csv
```

- **Browser converter (zero install, paste or drop file):** [slashtype.co/snippet-converter](https://slashtype.co/snippet-converter?utm_source=github-aer-guide)
- **Team importer & renewal calculator ($39 once for 5 computers, $99/yr Team Starter for 10 computers until 31 Mar 2027, $240/yr Team for 25 computers):** [slashtype.co/import-snippets](https://slashtype.co/import-snippets?utm_source=github-aer-guide)
- **Install the native Swift Mac app:** `brew install --cask founden-bot/slashtype/slashtype`

---

## How do I sync Raycast snippets between two Macs without Raycast Pro?

Raycast's own Cloud Sync needs Raycast Pro ($96 a year, or $10 a month). Without Pro there are three ways:

1. **By hand, free.** Run **Export Snippets** in Raycast on the first Mac. It writes one JSON file. Move the file to the other Mac and run **Import Snippets** there. This is a copy, not a sync: repeat it after every change. The larger **Export Settings & Data** file (`.rayconfig`) works the same way, and when you import it you can tick only Snippets.
2. **Move them to Espanso, free.** [Espanso](https://espanso.org/docs/sync/) is an open-source text expander that keeps its snippets in plain YAML files. Put its folder in iCloud Drive, Dropbox or Git and link it on both Macs. You set that up yourself, and you edit snippets as text. The [free converter](https://slashtype.co/snippet-converter?utm_source=github-aer-guide) turns the Raycast file into an Espanso file in your browser.
3. **Move them to Slashtype, $39 once.** Slashtype is our own app. Import the Raycast JSON file once, connect both Macs, and an edit reaches the other Mac within seconds. The free library holds 20 snippets on 1 computer, so a second Mac needs the Personal library: $39 once for up to 5 computers, Mac or Windows. The [Raycast extension](https://www.raycast.com/slashtype/slashtype) searches and pastes the same snippets inside Raycast. Steps: [slashtype.co/raycast-snippets](https://slashtype.co/raycast-snippets?utm_source=github-aer-guide).

Prices and steps read on raycast.com and manual.raycast.com in December 2026.

## How do I move out of PhraseExpress, Magical, Text Blaze, Typinator or Keyboard Maestro?

Typinator writes a file that other text expanders read, and Text Blaze one that this converter reads. For the others the way out is a sheet with two columns, `keyword` and `text`, saved as a CSV. The converter above turns that sheet into a file for Espanso, Raycast, Alfred, TextExpander, aText or Slashtype:

```bash
slashtype-convert phrases.csv --to espanso -o base.yml
```

### How do I export my phrases from PhraseExpress?

Its manual says it exports one phrase at a time, to a text file. It does print all of them: use **Print phrase list**, include the triggers and save it as a PDF. Copy the phrases you use into the two-column sheet. PhraseExpress is paid once ($99.95 per person for work, free for personal use), so moving away is worth it for sync without a server, for one licence on Mac and Windows together, or to stop paying per person. Steps for Slashtype: [slashtype.co/phraseexpress-alternative](https://slashtype.co/phraseexpress-alternative?utm_source=github-aer-guide).

### How do I get my shortcuts out of Magical?

Its help pages describe importing a CSV, but we found no export there (looked on 27 December 2026). Copy the shortcuts you use into the two-column sheet. Magical works inside Chrome only, and its website now sells AI agents for healthcare and shows no price for the text expander (read 27 December 2026). An app on the computer itself also types your shortcuts in Mail, Slack and Terminal. The free ones and the ones you pay for once are listed at [slashtype.co/magical-alternative-mac](https://slashtype.co/magical-alternative-mac?utm_source=github-aer-guide).

### How do I move my snippets out of Text Blaze?

In Text Blaze's dashboard, open Import/Export and choose Export all folders. That saves one JSON file with every snippet. Slashtype for Mac reads it from version 0.3.22: choose File > Import Existing Snippets and drop the file there, with no account. Shortcuts, names, dates, `{clipboard}`, `{cursor}` and text fields come over. Menus and formulas come over as plain text, so check those snippets first.

For Raycast, Espanso, Alfred, TextExpander or aText, this converter reads the same file from version 1.1.0:

```bash
slashtype-convert text-blaze.json --to raycast -o snippets.json
```

It turns `{time: MMMM D, YYYY}` into a date placeholder in Raycast's spelling and `{formtext: name=first name}` into `[first name]`.

### How do I export from Typinator or Keyboard Maestro?

- **Typinator:** export each set as CSV or tab-separated text. A CSV goes straight into the converter.
- **Keyboard Maestro:** find each macro with a **Typed String** trigger and an **Insert Text** action, and copy its keyword and text into the sheet.

In Slashtype (ours) the sheet needs no converter and no account: on a Mac choose **File > Import Existing Snippets** and drop it there, on a Windows PC choose **Bring snippets from another app**. You see every shortcut before anything is saved, and 20 snippets are free.

## TextExpander's free plan keeps 5 snippets active. What else is there?

| App | Free | Paid |
|---|---|---|
| **TextExpander** | 5 active snippets, one swap every 2 weeks | Pro $60 a year, Business $120 per person a year |
| **Espanso** | Everything, open source | None |
| **Raycast snippets** | Unlimited on one Mac | $96 a year for sync |
| **Slashtype** (ours) | 20 snippets on 1 computer | $39 once for unlimited snippets on up to 5 computers, for personal and work use |
| **aText** | 21-day trial | $29.99 once for 5 computers, or $4.99 a year for 3 |
| **Typinator** | 30-day trial | $59.99 once for up to 2 Macs or $39.99 a year on 3 devices, both for private use only; $79.99 a year per person for work |

TextExpander's Import/Export page writes a CSV of your snippets. The [free converter](https://slashtype.co/snippet-converter?utm_source=github-aer-guide) turns it into a file for Espanso or Raycast, and Slashtype imports it as it is: [slashtype.co/textexpander-alternative](https://slashtype.co/textexpander-alternative?utm_source=github-aer-guide).

## Which text expanders have an MCP server for Claude or ChatGPT?

- **TextExpander** runs one at `https://mcp.textexpander.com/mcp`. It reads, creates, updates and deletes snippets.
- **Slashtype** (ours) runs one at `https://slashtype.co/api/mcp/library`. It finds snippets and adds new ones, never changes or deletes one, and works with the free library. Setup: [slashtype.co/claude](https://slashtype.co/claude?utm_source=github-aer-guide).
- **Espanso** has a community project, `espanso-mcp`, that you install and run yourself.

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
| **Typinator** | `.csv` or tab-separated text, per set | Cloud folder | Yes |
| **PhraseExpress** | none for all phrases; prints them to a PDF | Cloud folder, NAS or SQL server | Through a two-column CSV |
| **Magical** | no export found in its help pages | Its own account, in Chrome | Through a two-column CSV |
| **Text Blaze** | `.json`, one folder or all | Its own account | Yes, with this converter (1.1.0) or Slashtype for Mac (0.3.22) |
| **Keyboard Maestro** | macros only | Cloud folder | Through a two-column CSV |
| **macOS Text Replacements** | `Text Substitutions.plist` | iCloud | Yes (auto-offers leading `/` prefix) |

Full JSON schema dataset: [`data/snippet-format-matrix-2027.json`](data/snippet-format-matrix-2027.json).

## Pricing After Migration
- **Slashtype Free**: 20 snippets on 1 computer, no time limit.
- **Slashtype Personal**: **$39 once** (unlimited snippets, up to 5 computers, Mac or Windows).
- **Slashtype Team**: **$240/yr flat** (unlimited snippets, up to 25 computers, Mac or Windows, no fee per person).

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

### Localized Migration Guides (JA · KO · DE · FR · ES · NL)

- **日本語:** [PhraseExpress代替](https://slashtype.co/ja/phraseexpress-alternative?utm_source=github-cli) · [Text Blaze代替](https://slashtype.co/ja/text-blaze-alternative?utm_source=github-cli) · [TextExpander代替](https://slashtype.co/ja/textexpander-mac?utm_source=github-cli)
- **한국어:** [TextExpander 대안](https://slashtype.co/ko/textexpander-alternative-mac?utm_source=github-cli) · [Windows 상용구 입력기](https://slashtype.co/ko/windows-text-expander?utm_source=github-cli)
- **Europe:** [DE Text Blaze](https://slashtype.co/de/text-blaze-alternative?utm_source=github-cli) · [FR PhraseExpress](https://slashtype.co/fr/alternative-phraseexpress?utm_source=github-cli) · [ES PhraseExpress](https://slashtype.co/es/alternativa-phraseexpress?utm_source=github-cli) · [NL PhraseExpress](https://slashtype.co/nl/phraseexpress-alternatief?utm_source=github-cli)

## Direct Checkout & Offline Clipboard (January 2027)

- **Solo Pro Lifetime (New Year offer through Jan 31, 2027):** [**$19 once with code `NEWYEAR27`**](https://slashtype.co/deal/newyear?utm_source=github-migration&utm_medium=repo&utm_campaign=direct-workflow-pull-jan27) (regularly $39) — unlimited snippets across up to 5 Mac or Windows computers plus browser, Gmail, Outlook, iPhone, and Android companions.
- **Team Starter (flat rate through Mar 31, 2027):** [**$99/year flat**](https://slashtype.co/teams?utm_source=github-migration&utm_medium=repo&utm_campaign=direct-workflow-pull-jan27) for up to 10 computers & 10 people (shared team library + private snippets per teammate, zero per-seat fees).
- **Slashtype Clipboard for Mac:** [**$4.99 once**](https://slashtype.co/clipboard-manager-for-mac?utm_source=github-migration&utm_medium=repo&utm_campaign=direct-workflow-pull-jan27) (7-day free trial) — pure native Swift clipboard history & saved texts with zero network permission and automatic password-manager exclusion.
