# SOP standard (Pro Drive)

## Output channels

| Channel | Format | Template / pattern |
|---------|--------|----------------------|
| Formal / publishable SOP | Word `.docx` | `assets/pro-drive-sop-template.docx` |
| Working / Assurix / ops repo | Markdown | Match `70 Policy and Procedures/**/SOP-*.md` |
| Knowledge capture | Wiki page | Second-brain schema (frontmatter + `[[wikilinks]]`) — see skill SKILL.md |

Do not invent a third structure. Pick the channel from the request.

## Required Word / formal sections

Aligned to the Pro Drive policy/SOP template:

1. **Title** + one-line summary  
2. **Metadata** — Document Owner, Version, Effective Date, Next Review, Status (Draft / Approved)  
3. **Purpose** — why it exists (1–2 sentences)  
4. **Scope** — who/systems; exclusions  
5. **Procedure** — numbered steps; NOTE callouts for risks  
6. **Roles & Responsibilities** — table  
7. **Related Documents** — links  

Use Heading 1 / Heading 2. TikTok Sans. Colours: black + `#B1FF53` accent only.

## Required Markdown SOP sections (repo)

Mirror existing Assurix/ops SOPs:

```markdown
# SOP — [Title]

**Owner:** …  
**Applies to:** …  
**Purpose:** …

---

## 1. Principle
## 2. When to …
## 3. How to … (numbered steps)
## 4. Record keeping / evidence
## 5. Related documents
```

Adjust section titles to fit the process, but keep owner/applies/purpose up top.

## Quality bar

- Steps are executable by the named role without asking the author.
- Tools named exactly (Autotask queue names, product names).
- Pass/fail or “done when” criteria are explicit.
- No client PII in examples used for Assurix evidence.
