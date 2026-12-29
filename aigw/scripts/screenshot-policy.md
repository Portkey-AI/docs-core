# Clean-Tenant Screenshot Policy

All documentation screenshots and screen recordings for Prisma AIRS AI Gateway MUST be captured from a dedicated, clean synthetic tenant — never from a production, staging, internal employee, or customer-shared tenant.

Redacting real customer names, credentials, or employee handles out of dirty screenshots is no longer an accepted workflow. Re-capture in the clean synthetic tenant instead.

## Policy rules

1. **Synthetic tenant only.** Capture screenshots from a dedicated docs/demo tenant seeded exclusively with fictional data.
2. **Allowed placeholder data.** Use clearly synthetic names and values:
   - Organisation / workspace names: `Acme Corp`, `Docs Demo`, `Engineering Team`, `Demo Workspace`
   - Users / emails: `alex.chen@example.com`, `demo@example.com`, `test_user`
   - Provider / integration slugs: `openai-prod`, `anthropic-dev`, `bedrock-staging`, `mcp-demo`
   - Keys, tokens, IPs, account IDs: RFC 1918 / RFC 5737 IPs (`192.0.2.1`, `198.51.100.1`), `999999999999` for AWS accounts, masked or obviously fake keys (`sk-demo-xxxx`, `Bearer $API_KEY`)
3. **Prohibited data (enforced by CI).** Screenshots MUST NOT show:
   - Customer names, org names, or customer-prefixed slugs (for example `Protego`, `Holcim`, `Tibra`, `Perficient`, `Trajector`, `linear-bain`, `linear-skydio`)
   - Live or live-shaped credentials, API keys, OAuth identity tokens (`google-oauth2|user_...`), `sec-websocket-key`, or `cf-connecting-ip` / real client IPs
   - Personal or developer-specific infrastructure: personal `ngrok-free.app` / `ngrok.io` tunnels, real cloud subscription/account IDs, or local filesystem paths (`/Users/<name>/...`)
   - Employee full names, handles, or real `@portkey.ai` / Entra email addresses in tables, footers, account chips, or Created By columns
4. **No in-place redaction of shared legacy assets.** Do not paint over legacy screenshots shared with the `Latest` docs version. Capture fresh assets in the clean tenant and replace the image (or place new Prisma AIRS captures under `images/aigw/`).

## Automated enforcement (CI gate)

Every pull request runs `.github/workflows/screenshot-ocr-check.yml`, which executes:

```bash
python3 aigw/scripts/check_screenshots.py --all
```

The scanner (`aigw/scripts/check_screenshots.py`) runs Tesseract OCR over raster images (`.png`, `.jpg`, `.jpeg`, `.webp`, `.avif`, and sampled 2x-upscaled frames of `.gif` files via `ffmpeg`) and checks extracted text against `aigw/scripts/screenshot_denylist.json`.

### How quarantine works

- Legacy failing images discovered during the initial DOCS-92 audit are recorded in `aigw/scripts/screenshot_quarantine.json` (and listed in `aigw/scripts/screenshot-quarantine.md`) with their exact SHA-256 hash and matched rules.
- **New failing images fail CI immediately.**
- **Modified quarantined images that still match the denylist fail CI** (hash mismatch), preventing silent re-introduction of leaked data.
- **Quarantine is strictly shrinking.** Once a quarantined image is re-captured cleanly or removed, CI fails with a stale-quarantine notice until its entry is deleted from `aigw/scripts/screenshot_quarantine.json`.
- **Do not add new entries to `screenshot_quarantine.json`.** Re-capture the screenshot in a clean synthetic tenant instead.

## Running locally

Requires `tesseract` (and `ffmpeg` for `.gif` / fallback decoding):

```bash
# Check specific new or modified screenshots before opening a PR
python3 aigw/scripts/check_screenshots.py images/aigw/my-new-shot.png

# Full repository scan (matches CI)
python3 aigw/scripts/check_screenshots.py

# Strict scan ignoring quarantine (shows every failing legacy image)
python3 aigw/scripts/check_screenshots.py --strict
```

## Updating the denylist

Add new patterns to `aigw/scripts/screenshot_denylist.json` under `customers`, `credentials_and_identifiers`, or `employees`, then run the test suite (`python3 -m unittest aigw/scripts/test_check_screenshots.py`) and a full scan to verify no unintended false positives.
