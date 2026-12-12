# Funded Case V2 — local build

Dense prop firm comparison marketplace. Static HTML/CSS/vanilla JS, generator-driven.

## Run locally
```bash
cd ~/workspace/funded-case-v2
python3 build.py
python3 -m http.server 8000
# open http://localhost:8000/
```

## Test
```bash
python3 tests/check_links.py   # every internal link/asset, old V1 URLs
node tests/unit.test.js        # calculator unit tests
node tests/screenshots.js      # headless Chromium screenshots + smoke tests
# (screenshots.js expects playwright-core in /tmp/pw and the cached Chromium)
```

## Status
Local only. Not pushed, not deployed. Current client site (V1) is untouched.
Full details: `FUNDED_CASE_V2_FINAL_MASTER_HANDOVER.md`.
Demo data is fictional/browser-local; real-brand profiles are unverified shells.
