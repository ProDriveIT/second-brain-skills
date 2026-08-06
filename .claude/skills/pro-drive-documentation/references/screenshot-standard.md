# Screenshot standard (Pro Drive)

## When to use screenshots

- End-user guides: yes, when a UI path is hard to describe in words.
- Internal SOPs: sparingly — prefer exact UI names and paths; screenshots age quickly.
- Wiki: describe the image in text; store binaries under agreed asset paths, not inside wiki pages.

## Capture rules

1. **Crop tightly** to the control or dialog that matters — no full desktop unless necessary.
2. **Hide PII** — names, emails, phone numbers, ticket subjects, client names, IP addresses, device IDs. Prefer demo/lab tenants.
3. **Consistent window size** — avoid random scaling between shots in the same doc.
4. **One idea per image** — don’t make the reader scan a busy full-screen grab.
5. **Callouts** — simple numbered markers or short captions; no neon arrows in six colours (brand: black + `#B1FF53` only).

## Redaction

Before publishing:

- Run `scripts/redact_screenshots.py` on a copy of the image (blur/box regions), **or**
- Re-capture from a synthetic tenant with fake data.

Never commit unredacted client screenshots to public or broadly shared repos.

## Captions

```markdown
![Microsoft Authenticator — Add passkey screen](images/authenticator-add-passkey.png)
```

Caption should say **what screen** and **what to do**, not “as shown above”.

## File naming

`kebab-case`, product + action: `entra-security-info-add-method.png`.
