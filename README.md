# Da Nang Rentals

A rental listing platform for expats in Da Nang, Vietnam.

## Contents

| Folder | What is in it |
|---|---|
| `app/` | The web app for the Claude platform (`index.html`). Current version: v5.3. |
| `site/` | Public demo build with sample data only (`index.html`). Deploy this folder with GitHub Pages. |
| `autopost/` | Python tool that builds designed Facebook post images and captions from listings and posts them to a Facebook Page through the official Graph API. Dry run by default. |
| `docs/` | Audits, roadmap, budget and the Facebook setup guide. |
| `tests/` | Testing plan: smoke test, functional, moderation, security and mobile tests. |
| `archive/` | Earlier versions (v1, v2) kept for reference. |

## Status

- Prototype for testing. **Not ready for public launch.**
- Read `docs/audit-v2.md` before sharing the link with anyone.
- The app runs on the Claude artifact platform. Its database rules are described in the commit notes.

## Phase 1 (planned)

Move to a real backend with enforced access rules (Supabase or similar), a public domain, anonymous rate-limited reporting, and server-side content checks. See `docs/audit-and-roadmap.md`.

## Running the autopost example

```bash
cd autopost
pip install pillow requests
python autopost.py listings.sample.json          # dry run: writes images to ./out
# To post for real (keep the token secret, never commit it):
export FB_PAGE_ID="..."
export FB_PAGE_TOKEN="..."
python autopost.py listings.sample.json --post --limit 1
```

## Security

- Never commit Facebook tokens, API keys or personal data.
- `.gitignore` excludes common secret and output files.

## Publishing

- Public demo: GitHub Pages from `main`, folder `/site`. See `docs/hosting-and-domain.md`.
- Testers: the Claude artifact link (share with Contributor access from Claude).
- Real public site: planned for Phase 1 with a domain, Cloudflare Pages and Supabase.
