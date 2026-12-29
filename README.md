# moons & mother tongues — Zach's site

This is the exact static deployment published December 28, 2026, version 14,
source snapshot d3da8b7fd4e6cd52518adb32831961dbf0c2fc0e.
It is ready to deploy to Zach's own Vercel from a private GitHub repository.
No backend, database, environment variables, API key, framework or Node build
is required. See CLAUDE.md for the migration instructions.

## First deploy (no build required)

`dist/` includes all 38 HTML pages (including 404), all 33 poems and drawings,
15 photographs, author portrait, logo, CSS, JS, 34 social-share cards, and review
robots.txt. Verify the snapshot with `python3 scripts/verify_snapshot.py`.
Import the private repository to Vercel; the root `vercel.json` deploys `dist/`.
Do not upload just an HTML page or re-create the design.

## Editing the actual site

The source media are stored once in the handoff as `dist/media/`, to keep
the archive compact. Before any rebuild, run `python3 scripts/restore_assets.py`,
which restores missing source assets into `content/assets/`, without overwriting
existing ones. For future image changes, edit the source assets, then rebuild.
Commit the restored source assets and regenerated dist after the first rebuild.

- `content/collection.json`: poems, pairings, links, photo metadata, author data
- `content/source-brief.md`: authoritative original manuscript; never alter without Zach's approval
- `src/style.css` and `src/main.js`: design/interaction
- `scripts/build.py`: static generator; bundled, licensed Liberation Sans font
- `scripts/test.py`: manuscript, routes, branding, photo and layout regressions
- `dist/`: actual deployable built files, committed to Git

For edits:
```sh
python3 scripts/restore_assets.py
python3 -m venv .venv
source .venv/bin/activate # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/test.py
node --check src/main.js  # if Node is available
python -m http.server 8000 --directory dist
```
Open http://localhost:8000 to review. Commit source and generated output.
The Vercel build remains disabled because Git contains the built static site.

## Hosting origin and release

After Vercel gives an actual .vercel.app URL, update only hosting metadata:
```sh
python3 scripts/configure_site.py https://actual-project.vercel.app
```
Use the real URL, not the example. The script updates share image origins,
canonical URLs, and the content configuration; future builds preserve the host.
It leaves the prelaunch indexing block in place. When Zach connects a domain,
run the same command with the verified production domain. Only after Zach
authorizes public indexing, run:
```sh
python3 scripts/configure_site.py https://actual-custom-domain --enable-indexing
```
This enables crawling, adds a sitemap for the 37 real pages, and keeps 404
noindexed. It does not change the review-mode approval flags, manuscript or
media. Do not remove review-mode restrictions or add unconfirmed content.
Use `--disable-indexing` if a prelaunch indexing rollback is needed.

The existing launch checklist deliberately remains unresolved: three Instagram
reels are not assigned to poems, 31 song video links are present and two
are search links, artist credits/reuse permissions need owner approval, and
biographical copy/profile links require confirmation. The 88 launch-gate flags
are content-review tasks, not errors in the current static preview.
`python scripts/build.py --check-launch` reports them; do not fill with guesses.
Zach can approve a staged launch as-is; no new copy or fixes to poetry without
his approval. The original Chrome/iOS/Android physical-device media playback
must be tested. Unused/reserve source artwork and earlier drafts outside
the current served release are not bundled.

Credits: poems by Zachary Jourdan Braiker; site designed by Sabrina Bhattacharjya
(https://sabrinachandini.com/). Preserve the credit and link.
