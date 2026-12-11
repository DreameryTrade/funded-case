# FUNDED CASE V2 — FINAL MASTER HANDOVER

Prepared 10 December 2026 (Asia/Dubai), updated for V2.1/V2.2 corrections. Branch feature/funded-case-v2, draft PR #1, separate noindex preview https://funded-case-v2-preview.vercel.app/ deployed from branch HEAD and verified loading. Latest code/asset SHA: 5107305de2d62183f37389e83539a6206b5eda77 (a final handover-docs commit follows it on the same branch). Current client-facing V1 site (main) not modified, no merge without owner approval. Referenced screencapture PDFs (22_43_41 / 22_44_00) were not found in workspace; design screenshots supplied as images were viewed and used.

## 1. Executive summary

Funded Case V2 is a complete local rebuild of the V1 landing-page demo into a dense, data-first prop firm comparison marketplace: dual navigation with mega menu and grouped global search, dark (default) and light themes, compact homepage with announcement banner, featured-offers panel, Firms/Challenges/Offers/Reviews tabs and a marketplace table, plus directory, market hubs, challenges, offers, firm profiles, compare, rankings/favourites, reviews, rules, spreads, payouts/leaderboard, 15 tools, matcher, categories, insights/articles, economic calendar (sample), Resolution Centre case support with all 13 stages, company/support/policy pages, proposed rewards programmes, and one-click demo portals for Trader, Partner/Firm, Support/Moderator, Admin and Super Admin.

86 HTML pages, generated reproducibly by `build.py`. Verified locally: 26/26 calculator unit tests, 7,710 internal links/assets checked with 0 errors, 38 headless-Chromium screenshots across 5 viewport sizes and both themes, 7/7 browser smoke tests, 0 console/page errors, 0 horizontal overflow on tested templates.

Data honesty is the defining constraint: the 8 real-brand profiles carry name + official domain only, every other field explicitly "not yet verified", 0 verified reviews, 0 verified offers. All V1 illustrative scores, review counts, fees, rules, quotes and case outcomes attached to real firms were removed, not copied. A separate fictional fixture dataset (30 synthetic firms / 100 synthetic plans) powers challenges, matcher, spreads/payout demos and layout stress-testing, always labelled fictional/demo and isolated from the real-brand directory (sandbox is noindex).

**Flag for owner (from master prompt §2):** the currently live V1 site still attaches illustrative scores/review counts to real firm names (labelled sample). V2 removes this. Correcting live V1 needs separate owner approval — decision pending with parent agent.

## 2. Repository details

| Item | Value |
|---|---|
| Repository | https://github.com/DreameryTrade/funded-case (existing repo only) |
| Current client preview (V1, untouched) | https://dreamerytrade.github.io/funded-case/ |
| V2 local location | `~/workspace/funded-case-v2/` |
| Feature branch | `feature/funded-case-v2` (pushed 10 Dec 2026, main untouched) |
| Latest V2.2 commit SHA | `5107305de2d62183f37389e83539a6206b5eda77` code/assets (checkpoint before V2.1/V2.2: d5965b7918ded7b894558f3f997900803bb9f815); final handover-docs commit follows on same branch |
| Base commit (main) | `844047c8c9fa05df531c06c5caf9bd0e83ae7e8d` (verified main HEAD before branching; main still at this SHA) |
| Draft PR link | https://github.com/DreameryTrade/funded-case/pull/1 (draft, do not merge without owner approval) |
| V2 preview URL (separate, noindex) | https://funded-case-v2-preview.vercel.app/ (separate Vercel preview project `funded-case-v2-preview`, deployment `dpl_Gee4yQhim2k2xmnEtmaduqxNgnoY` from branch commit `36576ac`, verified loading; `X-Robots-Tag: noindex, nofollow` via `vercel.json` + `robots.txt` disallow; current client site not overwritten) |
| Deployment config | Static HTML/CSS/JS, relative paths only (works at `/` and `/funded-case/` subpath, verified). No backend deployed. |
| Baseline recorded | V1: 19 pages, build.py generator, assets/css/style.css, assets/js/app.js, assets/data/firms.js (8 sample firms), 8 generated JPGs + transparent logo. V1 logo.png SHA-256 `8b65e6e1…`, style.css `97e05a5c…`, app.js `fc0bf3af…` at inspection. |

## 3. Architecture

- **Stack:** Static HTML/CSS/vanilla JS. No framework, no build dependency to run. `build.py` (570 lines) generates all 86 pages from shared header/footer/mega-menu/footer templates — edit the generator, not generated HTML.
- **Shared assets:** `assets/css/style.css` (design system, both themes), `assets/js/data.js` (normalized data layer), `assets/js/app.js` (search, filters, tabs, compare tray, favourites, calculators, journal, payout tracker, matcher, cases, portals, theme).
- **Data model:** Normalized firm/program entities with typed numeric values, explicit currency/dates, and per-field provenance (`status`: verified / firm claim / unverified / demo / not applicable, `sourceUrl`, `sourceType`, `checkedAt`). Real firms: name + official domain only, everything else unverified. Fixture generator is deterministic (30 firms, 100 plans).
- **State:** Browser localStorage only, keys prefixed `fc2_` (theme, favs, compare, journal, payouts, cases, demoUser, portalSession). No passwords, evidence, IDs or payment data stored. Demo sessions are simulated and labelled.
- **URLs:** Relative paths everywhere; old V1 URLs preserved (`firm.html?firm=<slug>`, `compare.html`, `legal/*.html`, etc. — enforced by link checker).
- **Future backend:** PHP + MySQL on cPanel (owner rule), specification in §14. Frontend is organized for later API connection (data layer separated from rendering).

## 4. Complete page inventory (86 pages)

Purpose/functionality per page is summarized in §6 feature inventory; source for every page is `build.py` + `assets/js/app.js` + `assets/js/data.js` unless noted. Desktop/mobile/test status: every page link-checked; unique templates screenshot-tested at 1440×900 and 390×844 (see §12).

| Page | URL path | Purpose | Source files | Test status | Real / demo / integration |
|---|---|---|---|---|---|
| `about.html` | /about.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `accessibility.html` | /accessibility.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Draft pending legal approval |
| `affiliate-program.html` | /affiliate-program.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `article.html` | /article.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `calendar.html` | /calendar.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo dataset (fictional, labelled) |
| `careers.html` | /careers.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `cases.html` | /cases.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `categories.html` | /categories.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `challenge.html` | /challenge.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo dataset (fictional, labelled) |
| `challenges.html` | /challenges.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo dataset (fictional, labelled) |
| `claim.html` | /claim.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `compare.html` | /compare.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `contact.html` | /contact.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `cookie-preferences.html` | /cookie-preferences.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `cookies.html` | /cookies.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Draft pending legal approval |
| `corrections.html` | /corrections.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `crypto.html` | /crypto.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `dashboard.html` | /dashboard.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo prototype (synthetic, noindex) |
| `demo-accounts.html` | /demo-accounts.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `demo-portals.html` | /demo-portals.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo prototype (synthetic, noindex) |
| `ea-trading.html` | /ea-trading.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `faq.html` | /faq.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `favourites.html` | /favourites.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `firm.html` | /firm.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `firms.html` | /firms.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `for-firms.html` | /for-firms.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `forex.html` | /forex.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `futures.html` | /futures.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `guides.html` | /guides.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `how-it-works.html` | /how-it-works.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `index.html` | /index.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `insights.html` | /insights.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `instant-funding.html` | /instant-funding.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `leaderboard.html` | /leaderboard.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo dataset (fictional, labelled) |
| `legal/affiliate-disclosure.html` | /legal/affiliate-disclosure.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Draft pending legal approval |
| `legal/complaints-policy.html` | /legal/complaints-policy.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Draft pending legal approval |
| `legal/editorial-policy.html` | /legal/editorial-policy.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Draft pending legal approval |
| `legal/marketplace-terms.html` | /legal/marketplace-terms.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Draft pending legal approval |
| `legal/privacy.html` | /legal/privacy.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Draft pending legal approval |
| `legal/terms.html` | /legal/terms.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Draft pending legal approval |
| `listing-standards.html` | /listing-standards.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `loyalty.html` | /loyalty.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `match.html` | /match.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `methodology.html` | /methodology.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `news-trading.html` | /news-trading.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `offers.html` | /offers.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `partnership.html` | /partnership.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `payment-methods.html` | /payment-methods.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `payout-methods.html` | /payout-methods.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `payouts.html` | /payouts.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `perpetuals.html` | /perpetuals.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `platforms.html` | /platforms.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `portal-admin.html` | /portal-admin.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo prototype (synthetic, noindex) |
| `portal-firm.html` | /portal-firm.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo prototype (synthetic, noindex) |
| `portal-super-admin.html` | /portal-super-admin.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo prototype (synthetic, noindex) |
| `portal-support.html` | /portal-support.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo prototype (synthetic, noindex) |
| `press.html` | /press.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `rankings.html` | /rankings.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `referral.html` | /referral.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `report-bug.html` | /report-bug.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `review-standards.html` | /review-standards.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `reviews.html` | /reviews.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `rewards.html` | /rewards.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `rules.html` | /rules.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `sandbox.html` | /sandbox.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo prototype (synthetic, noindex) |
| `sitemap.html` | /sitemap.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `spreads.html` | /spreads.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Demo dataset (fictional, labelled) |
| `tools-challenge-fee.html` | /tools-challenge-fee.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-challenge-planner.html` | /tools-challenge-planner.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-compounding.html` | /tools-compounding.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-drawdown.html` | /tools-drawdown.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-growth.html` | /tools-growth.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-journal.html` | /tools-journal.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-lot-size.html` | /tools-lot-size.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-margin.html` | /tools-margin.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-payout-tracker.html` | /tools-payout-tracker.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-pip-value.html` | /tools-pip-value.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-pnl.html` | /tools-pnl.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-position-size.html` | /tools-position-size.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-profit-split.html` | /tools-profit-split.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-risk-reward.html` | /tools-risk-reward.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools-rule-checker.html` | /tools-rule-checker.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `tools.html` | /tools.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Functional frontend (browser-local where noted) |
| `transparency.html` | /transparency.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `unlisted-firms.html` | /unlisted-firms.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |
| `weekend-holding.html` | /weekend-holding.html | See feature inventory | build.py + assets/js/app.js | Link-checked; template screenshot where listed in §12 | Frontend complete; data unverified/demo where labelled |

## 5. Reference comparison (PropFirmMatch, functional patterns only)

Audited via public page text fetches 10 Dec 2026: homepage, `/all-prop-firms?tab=all`, `/prop-firm-challenges`, `/exclusive-offers`, `/trading-tools`, `/payouts`, `/prop-firm-reviews`, `/futures`, `/prop-firms/the-5-ers`, `/sitemap`. Remaining master-prompt routes were mapped from the sitemap/footer taxonomy; they were not individually fetched, and no login/bot control was bypassed. No reference text, assets, logos, metrics, program names or data were copied.

| Reference pattern observed | Funded Case V2 equivalent |
|---|---|
| Market selector (Forex/Futures/Crypto/Perps) + dense header | Dual nav: upper (logo, grouped search, market selector, theme, sign-in/demo, menu) + lower section nav + mega menu (Discover/Tools/Insights/Support/Business) |
| Announcement/leadership banner | Original payout-support announcement banner with generated photo; no invented CEO/partners |
| Featured offers strip with discount cards | Featured offers panel, 2×4 desktop / 2-col mobile — fictional design preview because no verified offers exist |
| Firms/Challenges/Offers/Reviews segmented tabs | Same tab pattern, switching real content + URL `?tab=`; Offers/Reviews tabs are honest empty states |
| Dense firm table (rank/reviews, country, years, assets, platforms, allocation, promo) | Marketplace table with same column hierarchy; rating column shows "No verified reviews yet", unknowns shown as unverified |
| Challenge table (size, steps, targets, daily/max loss, split, payout, price) | Challenge marketplace on fictional 100-plan dataset with advanced filters, sort, detail drawer + detail page |
| Exclusive offers with codes/terms | Offers page: verified-only policy, fictional preview cards with working copy-code interaction |
| Reviews dimension table | Reviews centre: dimensions explained, distribution only from real data (currently none), demo submission |
| Payouts analytics table + leaderboard | Payouts page + leaderboard with fictional demo dataset/identities, methodology and separation from disputes |
| Futures hub with contract terminology | Separate Forex/CFD, Futures, Crypto, Perpetuals hubs with market-specific language and pre-set filters |
| Firm profile with plans/leverage/news | Anchor-tab profile: overview, plans, rules, payouts, platforms/payments, restrictions, reviews, public cases, FAQ, correction history |
| Tools directory by category | Tools centre: 13 calculators + journal + payout tracker + matcher, each with formula/worked example/validation |
| Loyalty/affiliate/bounty programmes | Proposed programmes pages, explicitly demo/proposed, no promised rewards, no copied mechanics |
| Footer taxonomy (Find & Compare / Reviews / Payouts / Offers / News / Tools / Programs / About / Help) | Multi-column footer: Explore / Offers & rankings / Payouts & cases / Tools & insights / Company & business + legal strip |
| Sitemap page | `sitemap.html` listing public pages |

Excluded/deferred with reason: awards, trader-relief, bug/review bounties, B2B provider marketplace, careers/press as live functions (static honest pages instead), loyalty economics — no approved business model; economic calendar live feed — no licensed provider (sample interface built); best-sellers ranking — no tracked sales (methodology + empty state instead).

## 6. Complete feature inventory

| Feature | Status |
|---|---|
| Dual navigation, mega menu, grouped global search with instant results, market selector, theme toggle (saved, no-flash), sign-in/create-demo modal, breadcrumbs, mobile bottom nav | Functional frontend |
| Homepage: compact headline, truthful counts (8 profiles / 0 reviews / 0 offers), announcement banner, featured offers (fictional preview), tabs + URL, marketplace table, case-support strip, insights, resource tiles, FAQ accordion, newsletter demo, full footer | Functional frontend; offers fictional-labelled |
| Firm directory: search, market filter, sort (relevance/A–Z/recently added), reset, load-more, query params, save, compare select | Functional; real-brand data unverified shells |
| Market hubs (Forex/CFD, Futures, Crypto, Perpetuals) with pre-set filters + market visuals | Functional; assignments unverified hints |
| Challenges: 100 fictional plans, search/market/steps/size/fee filters, sorting, load-more, detail drawer, challenge detail page | Functional demo dataset |
| Offers: verified-only policy, empty state, fictional preview, copy-code with feedback, disclosure | Functional demo; no real offers |
| Firm profile template (anchor tabs, all sections, correction history) | Functional; real profiles are unverified shells |
| Compare 2–4 firms: tray across pages, add/remove/replace, differences-only, share URL, print | Functional frontend |
| Rankings / favourites / recently added | Honest empty ranking state; favourites browser-local; recently added by actual date |
| Reviews centre: standards, dimensions, demo submission | Demo; no real reviews |
| Rules matrix with definitions | Functional content; per-plan values fictional via challenges |
| Spreads: instrument selector, demo table + SVG chart, method requirements | Labelled demo dataset, never called live |
| Payout analytics + leaderboard | Fictional demo identities/values, methodology stated |
| Tools: drawdown, profit split, challenge fee, position size, margin, risk/reward, compounding, challenge planner, rule checker, pip value, lot size, P&L, growth, journal (CSV), payout tracker | Functional, unit-tested, formulas + worked examples |
| Matcher (rule-based, never called AI) | Functional on fictional plans |
| Categories (8) + unlisted-firm suggestion demo | Functional content; membership unverified |
| Insights: 6 original articles, article template, reading time, related | Functional original content |
| Economic calendar | Sample-events interface; licensed feed pending |
| Resolution Centre: intake, evidence checklist (no uploads), consents, reference generation, tracking, 13 stages, deadline, appeal/correction copy, fictional public summaries | Complete clickable demo |
| Demo portals: one-click picker, 5 Enter Demo cards, switch portal, logout, simulated permissions | Complete demo prototypes |
| Company/support/policy pages incl. transparency, careers, press, report bug, cookie preferences (clears demo storage), marketplace terms | Functional; legal drafts pending approval |
| Rewards/affiliate/referral/loyalty | Proposed/demo labels only |

## 7. Design system

- **Dark (default):** obsidian `#101011`, surface `#1C1C1F`, elevated `#252528`, border `#303034`, primary `#F8F7F4`, muted `#A1A1AA`, gold `#D4AF37`, highlight `#F3D991`.
- **Light:** ivory `#FAF8F2`, white surface, dark ink `#17171A`, accessible darker gold `#8A6D14`. Theme toggle saved to localStorage, inline pre-paint script prevents flash.
- **Logo:** Approved transparent black/gold logo on light. Dark variant derived by luminance-inverting only low-saturation (black/grey) pixels, preserving gold and symbol shape; visually verified clean (white/gold, no pill/card anywhere). Footer uses text wordmark.
- **Layout:** Max width 1440px, 24px gutters (16px mobile), upper nav ~60px, lower nav 44px, radii 10–14px, 8px spacing, body 15px, table cells 13.5px, section headers 22–30px, home headline clamp 28–42px. No giant hero.
- **Motion:** 180–300ms interactions, restrained 8s liquid gold only on primary CTAs/hero gradient text, `prefers-reduced-motion` disables animation, visible focus, modal focus restoration, content visible without JS.
- **Mobile:** 360/390/414/768 tested via screenshots; compact header, scrollable lower nav, bottom nav (Home/Explore/Compare/Cases/Account) with safe-area padding, tables scroll within their container, no page-wide overflow on tested templates.
- **Icons:** Text/SVG-style monograms and CSS search glyph; no emoji icons. Firm logos are neutral monograms (see §8).

## 8. Image and asset inventory

12 WebP photographic images in use (plus JPG originals of the 8 V1 images and logo files). No hotlinking, no competitor media, no imitation logos. Official firm/platform logos were **not** sourced in this local build — neutral monograms with accessible names are used instead, per the fallback rule; sourcing authentic logos from official press kits with a usage register remains a pre-launch task (§14). Generated people are never represented as real executives/customers.

| Asset | Size | Classification | Restrictions |
|---|---|---|---|
| assets/images/about.webp | 102 KB | Approved V1 generated photo, WebP-optimised in V2 | Original Funded Case asset, no third-party licence |
| assets/images/firms.webp | 300 KB | Approved V1 generated photo, WebP-optimised in V2 | Original Funded Case asset, no third-party licence |
| assets/images/guide-compare.webp | 99 KB | Approved V1 generated photo, WebP-optimised in V2 | Original Funded Case asset, no third-party licence |
| assets/images/guide-payout.webp | 85 KB | Approved V1 generated photo, WebP-optimised in V2 | Original Funded Case asset, no third-party licence |
| assets/images/guide-rules.webp | 92 KB | Approved V1 generated photo, WebP-optimised in V2 | Original Funded Case asset, no third-party licence |
| assets/images/hero.webp | 140 KB | Approved V1 generated photo, WebP-optimised in V2 | Original Funded Case asset, no third-party licence |
| assets/images/market-crypto.webp | 60 KB | Generated 10 Dec 2026 (media tool) | Original Funded Case asset, no third-party licence |
| assets/images/market-futures.webp | 65 KB | Generated 10 Dec 2026 (media tool) | Original Funded Case asset, no third-party licence |
| assets/images/partner-office.webp | 60 KB | Generated 10 Dec 2026 (media tool) | Original Funded Case asset, no third-party licence |
| assets/images/payout.webp | 100 KB | Approved V1 generated photo, WebP-optimised in V2 | Original Funded Case asset, no third-party licence |
| assets/images/resolution-centre.webp | 55 KB | Generated 10 Dec 2026 (media tool) | Original Funded Case asset, no third-party licence |
| assets/images/tools.webp | 115 KB | Approved V1 generated photo, WebP-optimised in V2 | Original Funded Case asset, no third-party licence |
| assets/logo.png | 459 KB | Approved supplied logo, transparent version from V1 | Do not redesign |
| assets/logo-dark.png | 425 KB | Derived white/gold variant (low-saturation luminance inversion), visually verified | Do not redesign |
| assets/logo.jpg | 82 KB | Original supplied logo (favicon) | Do not redesign |

Image target note: the directive's ~45–60 image target was **not** met — 12 photographic images (8 approved V1 + 4 newly generated: futures, crypto, resolution centre, partner office). Generating dozens more without distinct page needs would repeat imagery; remaining categories (extra editorial/tool/campaign thumbnails) are a pre-launch media task, recorded honestly rather than padded.

## 9. Firm / challenge database

- **Real-brand directory:** 8 firms — FTMO (ftmo.com), The5ers (the5ers.com), E8 Markets (e8markets.com), FundedNext (fundednext.com), Funding Pips (fundingpips.com), TopStep (topstep.com), Alpha Capital Group (alphacapitalgroup.uk), SeacrestFunded (seacrestfunded.com). Names/domains carried from V1; **no field verified yet** (checkedAt = null, status = unverified). Target of 25–40 researched profiles was not met in this local build — researching official terms per firm is the top data task before launch, and records were not fabricated to hit a number.
- **Fictional fixtures:** 30 synthetic firms, 100 synthetic plans (deterministic generator in `assets/js/data.js`), isolated to challenges/matcher/sandbox/demo surfaces, labelled fictional everywhere.
- **Reviews/offers/payouts/cases for real firms:** none. Demo cases use fictional firms only (FC-DEMO-1001…1003).
- **Provenance:** every material field carries status/source/checkedAt in the data model; UI renders unknowns as "Not yet verified".

## 10. Portal functionality and demo access

Open `demo-portals.html` → click **Enter Demo** on Trader / Partner-Firm / Support-Moderator / Admin / Super Admin. No password anywhere in source. Session is a simulated localStorage record; each portal shows its role, switch-portal link and logout. Trader: saved firms, compare, cases, journal, payout tracker, reviews, matcher. Partner: claim, plans, review replies, complaint inbox, standards (cannot manipulate ratings/delete complaints). Support: queues, cases, reviews, corrections, methodology, synthetic demo cases. Admin: firms, offers, articles, cases, reviews, settings explanation. Super Admin: roles, legal drafts, audit/MFA explanation. Production requires real authentication, MFA for privileged roles and server-side per-record authorization — none of that is claimed here.

## 11. Testing evidence

Commands (from `~/workspace/funded-case-v2/`):
```bash
python3 build.py                 # Built 90 page-writes, 86 unique pages
python3 tests/check_links.py     # Pages: 86  Links/assets checked: 7,710  Errors: 0
node tests/unit.test.js          # Unit tests: 26 passed, 0 failed
node tests/screenshots.js        # Screenshots: 38  Smoke passed: 7/7  Errors: 0
node --check assets/js/app.js && node --check assets/js/data.js
```
- Browser: headless Chromium (Playwright cache `chromium_headless_shell-1255`), served locally at both `/` and `/funded-case/` subpath.
- Smoke tests passed: theme toggle dark→light→dark, homepage tab switch + URL update, directory search filtering to 1 row, drawdown calculator result, case timeline rendering exactly 13 stages, 5 demo portal cards present. Plus template HTTP 200, console/page-error and horizontal-overflow checks inside the screenshot run.
- Defects found by screenshot review and fixed: badge stretching full-width in flex banners, mobile banner CTAs clipped (banner min-height), light-theme gold badge text contrast, banner image height pushing layout (absolute-fill fix). Re-ran screenshots after fixes: still 38 shots, 0 errors.
- Not run: Lighthouse (not installed in VM — no scores claimed), Firefox/WebKit, screen-reader audit, real-device testing. Accessibility: keyboard focus, labels, contrast-conscious palettes and reduced-motion implemented; formal audit pending.

## 12. Screenshot evidence

38 PNGs in `screenshots/` (local build): homepage first viewport at 1440×900, 1920×1080, 768×1024, 390×844, 360×800 (dark; light at 1440×900 and 390×844), homepage full-page dark 1440, and 15 templates (index, firms, challenges, offers, firm profile, compare, cases, tools, drawdown tool, demo portals, trader dashboard, admin portal, reviews, payouts, matcher) at 1440×900 + 390×844 dark. Homepage, challenges, demo portals and light-theme home were visually inspected by the builder; defects found were fixed and re-captured. Parent agent to add preview screenshots after deployment.

## 13. Changes made

- New local directory `~/workspace/funded-case-v2/` only. V1 (`~/workspace/funded-case/`) and live site untouched. Nothing pushed or deployed by this build.
- Rebuilt experience as dense marketplace (not a landing page): shell, homepage order, directory, hubs, challenges, offers, profile, compare, rankings, reviews, rules, spreads, payouts, tools, matcher, categories, insights, calendar, Resolution Centre, portals, company/policy/rewards pages.
- Removed all V1 illustrative scores/review counts/fees/quotes/case outcomes attached to real firms.
- Dark-default theme system + ivory light theme, derived dark logo variant, WebP optimisation (8 V1 images: ~3.8 MB JPG → ~1.0 MB WebP), 4 new generated photos.
- Tests added: unit, link checker, screenshot/smoke runner.

## 14. Remaining production requirements

**Launch-blocking:**
1. Verified firm data research (target 25–40 profiles from official terms, per-field source + checked date) — currently 8 unverified shells.
2. Official logo sourcing from press kits with asset register, or keep monograms by decision.
3. Legal review: terms, privacy, marketplace terms, complaints, affiliate, cookies, accessibility, jurisdiction/promotion/defamation/evidence gates.
4. Backend (PHP + MySQL cPanel): versioned migrations, REST endpoints, secure-cookie auth, MFA for privileged roles, per-record authorization, CSRF, rate limits, validation/output encoding, private encrypted evidence storage outside webroot with signed downloads + malware scanning, consent/retention/deletion/export, audit trail, notifications, backups/restore, monitoring, moderation workflow, affiliate redirect attribution with consent. Manual security-reviewed deployment only.
5. Real reviews/offers/payout data pipelines with verification and consent; licensed economic-calendar feed if calendar goes live.
6. Domain, HTTPS, analytics, SEO (canonical, sitemap.xml, structured data only when valid), performance/Lighthouse pass, accessibility audit, cross-browser + real-device QA.
7. Owner decision on correcting live V1 sample-score exposure.

**Demo-non-blocking (can ship as labelled demo):** fictional challenges/matcher/spreads/leaderboard/calendar samples, portal prototypes, proposed rewards programmes, newsletter/contact/claim demo forms, remaining editorial image set.

Staged backend order: directory/CMS/affiliates → user accounts/reviews → case support/partner portal → advanced tools/integrations.

## 15. Final completion assessment

| Area | Assessment |
|---|---|
| Frontend marketplace (public pages, nav, tables, filters, compare, tools) | DONE locally, tested (26 unit, 7,710 links, 38 screenshots, 7 smoke, 0 errors) |
| Homepage vs reference composition | DONE — same hierarchy/patterns, original copy/branding, honest empty states where reference has live data |
| Resolution Centre demo | DONE as clickable fictional demo; production workflow pending backend/legal |
| Demo portals + one-click access | DONE as simulated prototypes |
| Design system dark/light, mobile | DONE locally; formal a11y/cross-browser audit pending |
| Real firm data (25–40 researched) | BLOCKED/PENDING — 8 unverified shells; research required, not fabricated |
| Official logos | PENDING — monograms used; sourcing/register required |
| Images 45–60 target | PARTIAL — 12 photographic images; remainder pre-launch media task |
| Reviews/offers/payout analytics real data | PENDING — honest empty/demo states only |
| Backend / production readiness | NOT READY by design — specification in §14, nothing deployed |
| Push / preview / PR | DONE — branch pushed, draft PR #1 opened, separate noindex Vercel preview live and verified, §2 placeholders filled |

**Status: DONE (V2 build, branch push, draft PR, separate noindex preview) / FIXED (screenshot defects incl. light-theme banner controls) / BLOCKED (verified data, official logos, legal, backend) / NEXT (owner review, data research, client feedback).**


## 16. V2.1 / V2.2 corrections (10 Dec 2026, supersedes outdated statements above)

### Design
- Palette: Midnight #0D1018, Obsidian #14141A, surface #1B1D25, elevated #252833, royal-blue ambience #182442 (supporting only), bronze #946128, champagne #E8C778, gold #D4AF37, highlight #F8E3A6, pearl #FAF8F4. Animated champagne/royal ambient gradients, glass sticky header, liquid-gold primary buttons (#A87824→#D4AF37→#F6D98A→#FFF0B8), hover lift/glow, reduced-motion respected.
- Homepage: centered eyebrow/headline “Find. Compare. Trade with Clarity.”, gold CTA “Explore Prop Firms”, segmented Forex/Futures/Crypto/Perps selector, honest trust stats (30 researched firms, 0 verified reviews/offers), slim wide campaign banner (campaign-banner-wide.webp 1920×549, faces not cropped), marketplace tabs/table high on page, compact logo offer tiles (no invented discounts), developer wording removed.
- Header: compact glass, SVG icon buttons (search/theme sun/menu, aria labels, 44px mobile targets), two-level nav, mega menu. Footer + mobile bottom nav with SVG icons, gold active indicator, safe-area.
- Animated theme switch: View Transition circular reveal where supported + 450ms CSS surface transition fallback, persisted localStorage, no FOUC (pre-paint script), reduced-motion immediate.
- Ticker: EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CAD, USD/CHF, NZD/USD, XAU/USD, XAG/USD, BTC/USD, ETH/USD strip, seamless loop, pause on hover/focus. **Data integrity: no authorised live feed connected — clearly labelled “DEMO SNAPSHOT — no live feed connected”, prices shown as unavailable (—), never invented/stale-as-live.** Production: PHP backend layer with licensed provider, attribution, delayed/stale/closed states; no purchases/agreements or secret keys without owner approval.
- Mobile: firm marketplace cards under 640px (same data layer), min-width:0/minmax fluid grids, 16px inputs, aspect-ratio card images, object-fit cover photos / contain logos, no global overflow-x:hidden. Overflow diagnostics: 8 pages × 19 widths (320–2560) PASS, scrollWidth = viewport.

### Data + official logos
- **30 active firms researched** from official sites/help centres, checked 2026-12-10; 77 programmes → 267 REAL_PLANS rows in marketplace/challenges/matcher/profile. Full per-firm register, sources, discrepancies: `research/firms.md`. Coverage: markets 30/30, max allocation 24/30, platforms 17/30, assets 14/30, years 10/30, HQ 4/30. Unknown = unverified, never invented; ratings/reviews/discounts/affiliate codes = none recorded.
- **27/30 authentic logos** in `assets/logos/` downloaded from official sites (source URLs in research/firms.md): alpha-capital.svg, aquafunded.png, audacity-capital.webp, blue-guardian.png, blueberry-funded.png, brightfunded.png, bulenox.svg, city-traders-imperium.png, e8-markets.png, elite-trader-funding.ico, for-traders.svg, ftmo.png, funded-trading-plus.ico, fundednext.png, funderpro.webp, goat-funded-trader.webp, instant-funding.png, lark-funding.png, lucid-trading.png, maven.png, my-funded-futures.png, take-profit-trader.svg, the-trading-pit.svg, the5ers.svg, topstep.webp, tradeday.webp, tradeify.png. Missing (bot-blocked, monogram fallback): Funding Pips, Apex Trader Funding, Hola Prime. White logos sit on white logo tiles for legibility; Blue Guardian logo is official seasonal icon currently served; Tradeify/Blueberry icons small.
- Excluded: SeacrestFunded (parked/for sale, removed), Funded Engineer (parked), DNA Funded (unverifiable). Fictional fixtures (30/100) remain sandbox/demo-labelled only, never merged with real plans.

### Images
- **48 WebP total** (12 existing + 36 new generated, target 45–60 met): about.webp, affiliate-program.webp, campaign-banner-offers.webp, campaign-banner-wide.webp, challenge-explained.webp, claim-support.webp, company-team.webp, demo-account.webp, ea-trading.webp, education-journaling.webp, education-psychology.webp, education-risk-management.webp, education-strategy.webp, firms.webp, for-firms.webp, guide-compare.webp, guide-payout.webp, guide-rules.webp, hero.webp, instant-funding.webp, loyalty-program.webp, market-crypto-detail.webp, market-crypto.webp, market-forex-sessions.webp, market-forex.webp, market-futures-detail.webp, market-futures.webp, market-perps-detail.webp, market-perps.webp, newsletter-promo.webp, partner-office.webp, partner-program.webp, payout-methods.webp, payout-support.webp, payout.webp, referral-program.webp, resolution-centre.webp, resolution-support.webp, strategy-breakout.webp, strategy-news-trading.webp, strategy-scalping.webp, strategy-swing.webp, tools-calendar.webp, tools-compounding.webp, tools-drawdown.webp, tools-position-size.webp, tools.webp, weekend-holding.webp. Inventories: research/images.md + research/images-batch1..8.md (dimensions/sizes/purpose). Cinematic black/champagne-gold, no readable text/logos, generated people never presented as customers/executives/verified traders. Wired into homepage banner/newsletter, market hubs, internal page banners, offers, tools, categories, partner/company/support pages.

### Portals
- All 5 portals upgraded: sidebar nav with icons, KPIs, searchable/filterable demo case table, settings/forms persisting in localStorage. Admin/Super Admin homepage announcement form publishes to public announcement bar (verified by interaction test); Super Admin role toggles persist; Trader preferences persist; Partner reply draft persists; case actions log + disable. One-click demo, demo labels, browser-local ≠ real security.

### Testing (actual results, local)
```bash
python3 build.py                 # 86 unique pages
python3 tests/check_links.py     # Pages: 86 Links/assets: 7,754 Errors: 0
node tests/unit.test.js          # 26 passed, 0 failed
node tests/interactions.js       # 191 passed, 0 failed (nav/mega, search, filters/sort/load-more, tabs, profile/fav/compare max-4, challenges/drawer/detail, offers, all calculators valid+invalid, journal add/delete, payout tracker, cases submit/track, auth create/sign-out, 5 portals enter/filter/actions/logout, admin announcement→homepage, theme, mobile nav/search, keyboard Escape, console errors per page)
node tests/screenshots.js        # 38 screenshots, smoke 7/7, errors 0
node tests/overflow.js           # PASS no horizontal overflow: 8 pages x 19 widths (320,344,360,375,390,393,414,430,480,600,768,820,1024,1280,1366,1440,1536,1920,2560)
```
- Bugs found by interaction suite and fixed: mega menu self-close on SVG icon click, calculator hyphen→camelCase kind mapping (8 tools), journal delete missing, demo sign-out missing, mobile portal table overflow, light-theme banner contrast (earlier).
- Lighthouse 13.8.0 actual (mobile emulation, local): index Perf 97 / A11y 90 / BP 96 / SEO 66 (LCP 2.6s CLS 0); firms 81/94/100/66 (LCP 5.1s CLS 0.041); firm profile 54/89/100/66 (LCP 6.2s CLS 0.728 — worst issue; min-height reservation added after measurement, re-measure after deploy). SEO 66 = noindex preview (expected). Targets desktop 90+/mobile 85+/a11y 95+ NOT met on firms/profile — reported honestly.
- Firefox/WebKit: not available (executables missing; playwright install crashes extractZip TypeError on Node 24) — no coverage claimed. Real devices: not tested.

### Screenshots
- Before: `screenshots-before/` (38 PNGs, V2 pre-correction).
- After: `screenshots/` (65 PNGs) incl. full-page homepage 360/390/414/768/1440/1920 dark+light (home-full-*), 20 templates desktop+mobile dark, 5 portals, mega-menu + mobile-menu interaction states. Visual PDF: FUNDED_CASE_V2_FINAL_VISUAL_REPORT.pdf (draft from these screenshots; parent regenerates/verifies against deployed SHA).

### Remaining / honest assessment
- Commercial demo: DONE locally pending parent push/preview verification. Production: NOT READY — PHP/MySQL cPanel backend (auth/MFA, evidence storage, email, audit, backups), legal approval, licensed ticker/calendar feeds, verified reviews/offers pipelines, domain/analytics/SEO, Lighthouse/a11y/cross-browser/real-device audits, 3 missing logos, HQ for 26 firms, price gaps/discrepancies listed in research/firms.md.
- Live V1 sample-score exposure: owner decision still pending; V2 removes it, main untouched.
