# Task for Claude: migrate the existing site, don't redesign it

Act as Zachary Jourdan Braiker's deployment engineer. This directory is the complete current website, not a design brief. Use the connected GitHub and Vercel accounts under Zach's own ownership. No site redesign, rewriting, or new project framework. Preserve the 33 exact poems, 15 original-color uncropped photos, drawings, current readings and song URLs, mobile scrolling, About links, unchanged moon-and-tongue logo, and site-designed-by Sabrina Bhattacharjya link.

## 1. Preflight and verify the real files

- Start in the directory containing vercel.json. Inspect the exact extracted project, do not invent files or regenerate it from screenshots.
- Run python3 scripts/verify_snapshot.py before modifying dist.
- Run python3 scripts/restore_assets.py (copies missing source assets only). If Python and Pillow are available, run python3 -m pip install -r requirements.txt in a virtual environment, then python3 scripts/test.py (23 tests). Run node --check src/main.js if Node is available. The prebuilt dist is authoritative for the first deploy; no build is needed.
- Do not request or paste GitHub/Vercel tokens or passwords. Use installed, authorized connectors or authenticated local CLI. Identify the authenticated GitHub owner and Vercel team/scope; if unclear ask Zach. Do not use Sabrina's or Ace's accounts.

## 2. New private GitHub repository

- In Zach's GitHub account, create a NEW **private** repository named moons-and-mother-tongues (or ask if the name is taken). Do not initialize with a conflicting README, overwrite existing repos or force push.
- Push all extracted project files including dist/media and all nested index.html files, vercel.json, editable content and source scripts. No .git history, .vercel, .venv, credentials or environment secrets. Use main as the production branch.
- If Claude's GitHub connection is read-only, don't pretend a push happened: ask Zach to open Claude Code in the extracted directory after authenticating with gh auth login, or use GitHub Desktop to publish the local folder as a private repository. A private repo is essential because the manuscript and source metadata are included.
- If a CLI is available, initialize the extracted folder: git init -b main; git add .; git commit -m "Import moons & mother tongues"; create and push only to the confirmed new private repo (e.g. gh repo create moons-and-mother-tongues --private --source=. --remote=origin --push). Verify the actual repository URL and HEAD commit.

## 3. Import the GitHub repository into Zach's Vercel

- Use Vercel's authorized project/deployment tooling if supported, otherwise guide Zach through Vercel Dashboard > Add New > Project > Import Git Repository. If the new repository is not in the list, authorize the Vercel GitHub integration for that repository only; connecting Claude to GitHub does not itself connect GitHub to Vercel.
- Confirm the project is owned by Zach, import his repo, root directory is repository root, Framework Preset Other, install command skipped, build command skipped, Output Directory dist, production branch main. Existing vercel.json declares the static deployment. No environment variables, server, database, secrets, or npm install. Do NOT create a Next.js/React project or change URLs to SPA routing.
- Deploy. The first Git import may create an initial production deployment on the generated Vercel URL. Keep search indexing disabled for prelaunch; no custom domain yet. Check status until Ready, record the real .vercel.app URL. Do not claim success without the actual URL and successful deployment.
- Retarget host metadata: python3 scripts/configure_site.py https://<actual-vercel-generated-host>.vercel.app (replace the placeholder with the actual origin). Commit only the retargeting changes and push main; confirm Vercel automatically redeploys from that commit.

## 4. QA before handoff

- On the Vercel URL, check /, /poems/, /photographs/, /about/, and all /poems/01/ through /poems/33/. Navigate to nested URLs directly and refresh, verify 404 handling, and media assets return 200. No directory HTML routes should 404. Do not add blanket SPA rewrites.
- Use phone-sized Chromium and a real phone if available: Home/Contents/Photos/About, Contents search, Previous/Next/Share on poem pages, reading links, Instagram direct fallback, song links, photo swipe/Next, full view, original colors/no crops, logo, linked Sabrina footer. Never autoplay music; only check link/embedded reading behavior, not download copyrighted songs. The three reading-to-poem mappings are still unknown. Do not invent mappings or replace song links.
- Verify the public pages have noindex/nofollow and robots.txt blocks crawlers for this prelaunch stage. This is not access control; if Zach requires a confidential preview, use Vercel deployment protection if his plan supports it. Do not expose the private source repository.
- Report repo URL, deployment URL, commit SHA, test results, any caveats and which checks required Zach's phone. Keep the existing ChatGPT-hosted site unchanged.

## 5. Domain: stop until Zach supplies the real domain

- Once Zach is satisfied with the deployed copy, have him provide the domain he owns. Do not buy a domain, guess its records, transfer registrations or touch unrelated DNS.
- From his Vercel project Settings > Domains > Add Existing, add the actual apex or subdomain. If he wants both apex and www, add both and ask which is canonical; configure a redirect from the other.
- Vercel will supply the correct DNS records for that project. At his registrar/DNS provider, add only those records (usually A or CNAME; ownership TXT if requested). Do not replace unrelated records, MX/email, existing TXT, or nameservers without explicit permission. Wait for DNS verification and working HTTPS.
- Update metadata with python3 scripts/configure_site.py https://<verified-canonical-domain> and commit/push. Verify canonical tags, social-share cards, every deep route, and HTTPS using the actual domain.
- Only after Zach explicitly approves search visibility, run python3 scripts/configure_site.py https://<verified-canonical-domain> --enable-indexing, commit, push and confirm robots.txt, sitemap.xml, canonical tags and 404 noindex. This preserves all poem content and Sabrina's real backlink. Search engines decide when to index; no ranking promise.
- Ask Zach to confirm outstanding photo/painting permissions and credits; two song pairings still use searches; three reels remain unmapped. Preserve the current published content until Zach provides changes. Do not claim all launch-gate items are resolved.

## 6. Future workflow

Keep the GitHub repository as source of truth. Make incremental changes to content/collection.json or src, rebuild, test, and use a branch/preview before merging to main. Leave word choices, casing, unusual punctuation, and line breaks exactly as supplied. Vercel serves dist, so commit both changed source and rebuilt dist. Give Zach a simple explanation of how to ask Claude to add future poems/readings, change song links, update photos, or connect the domain. Never alter source manuscript without his express request.

Official reference links:
- https://vercel.com/docs/git
- https://vercel.com/docs/builds/configure-a-build
- https://vercel.com/docs/project-configuration/vercel-json
- https://vercel.com/docs/domains/working-with-domains/add-a-domain
- https://vercel.com/docs/domains/set-up-custom-domain
