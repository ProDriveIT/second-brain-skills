---
name: pro-drive-documentation
description: >
  Create Pro Drive branded documentation — SOPs, end-user guides, policies, and
  client-facing reports — using 2026 brand colours, TikTok Sans, official logos,
  and Pro Drive tone of voice. Use when writing or rewriting Pro Drive docs,
  SOPs, user guides, how-tos for clients, Word templates, or when the user asks
  for branded documentation. Prefer this over generic SOP/how-to skills when
  Pro Drive brand or templates are required.
---

# Pro Drive documentation

Produce documentation that matches **Pro Drive Branding 2026** and existing Pro Drive writing patterns. Do not invent a parallel process for wiki ingest/lint — those stay with the second-brain skills.

## When this skill applies

- SOP / policy / procedure for Pro Drive staff
- End-user or client how-to guide
- Branded Word/PDF-oriented report or letter-style doc
- User asks to “make this look Pro Drive” or apply branding

## When not to use this

- Wiki **ingest / query / lint** → `second-brain-ingest`, `second-brain-query`, `second-brain-lint`
- Generic elicitation-only SOP drafting with no brand need → can use `sop-writer`, then pass through this skill for brand packaging
- Datto component / code delivery standards → existing workspace rules

## Read first (in order)

1. `references/brand-guidelines.md` — colours, font, logos
2. `references/tone-of-voice.md`
3. `references/terminology.md`
4. Doc-type standard:
   - SOP → `references/sop-standard.md`
   - End-user guide → `references/end-user-guide-standard.md`
5. If screenshots → `references/screenshot-standard.md`

## Choose the output channel

| Audience / use | Output | How to format |
|----------------|--------|----------------|
| Internal knowledge / Assurix evidence / ops repo | Markdown | Follow existing `70 Policy and Procedures` SOP style **or** second-brain wiki page format (YAML frontmatter, `[[wikilinks]]`, kebab-case filenames). Wiki pages belong under `second-brain/wiki/` per wiki schema — do not dump branded Word chrome into the wiki. |
| Publishable SOP / policy | Word | Start from `assets/pro-drive-sop-template.docx` (or render via `scripts/render_docx.py`) |
| Publishable end-user guide | Word | `assets/pro-drive-user-guide-template.docx` |
| Quick handout in repo | Markdown | End-user guide structure; brand colours only matter if also exporting to Word/HTML |

**Rule of thumb:** Wiki and repo Markdown = structure + clarity (wiki design). Word = visual brand (logo, TikTok Sans, `#B1FF53`).

## Brand tokens (quick)

- Electric Green `#B1FF53` · Core Black `#000000` · Clear White `#FFFFFF`
- Font: **TikTok Sans**
- Logos: `assets/logo.png` (dark bg), `assets/logo-black.png` (light bg)

## Workflow

1. Confirm **doc type** (SOP vs end-user vs report) and **channel** (wiki MD / repo MD / Word).
2. Gather facts (owner, scope, tools, done-when). Ask at most 3 clarifying questions if blocked.
3. Draft to the matching standard; apply tone + terminology.
4. For Word: copy the template, replace placeholders, or run `scripts/render_docx.py`.
5. Run `scripts/validate_structure.py` on Markdown drafts when practical.
6. Redact screenshots before publish (`scripts/redact_screenshots.py`).

## Assets

| Path | Purpose |
|------|---------|
| `assets/pro-drive-sop-template.docx` | Formal SOP/policy |
| `assets/pro-drive-user-guide-template.docx` | End-user guide |
| `assets/logo*.png` | Lockups |
| `assets/document-icons/` | Optional type icons |
| `styles/pro-drive-vale/` | Optional Vale lint config |

## Relationship to workspace rules

- Complements `how-to-documentation` (structure) with Pro Drive brand + MSP examples.
- Does not replace `second-brain` wiki librarian rules.
- Source-of-truth brand files also live in SharePoint PD Branding 2026 and `Github-SupportingData/branding/2026/` when synced.
