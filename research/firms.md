# Funded Case V2.1 — Real prop firm research register

Checked **2026-12-10**. Method: each firm's **official site / official help centre only**
(homepages fetched directly; bot-blocked homepages were verified through the firm's own
official blog/help/product pages). Third-party review sites were not used for any fact.
Unknown fields are recorded as unverified in `assets/js/data.js` — never invented.
No ratings, review counts, discounts, promo prices or affiliate codes are recorded;
prices are list / pre-promo prices where the official page showed them as such.
Logos were downloaded with `curl` from the official site (logo image, favicon or
apple-touch icon), stored under `assets/logos/<slug>.<ext>`, and verified by file
type and size. No logo was redrawn or generated.

## Exact counts

| Metric | Count |
|---|---|
| Candidate firms checked | 33 |
| Active firms included in `REAL_FIRMS` | 30 |
| Excluded (defunct / parked / unverifiable) | 3 |
| Challenge programmes recorded | 77 |
| Flattened real plan rows (`REAL_PLANS`, challenge × size) | 267 |
| Authentic logos obtained | 27 / 30 |
| Logos failed (bot block) | 3 — Funding Pips, Apex Trader Funding, Hola Prime |

### Field coverage (firms, of 30)

| Field | Verified |
|---|---|
| Operational status (active) | 30 |
| Markets | 30 |
| Platforms | 17 |
| Max allocation / largest account | 24 |
| Assets/instruments | 14 |
| Years operating (from official founding claim) | 10 |
| Country / HQ (official footer/about only) | 4 |
| Logo file | 27 |
| Rating / reviews / promotion | 0 — deliberately not recorded |

### Field coverage (challenge programmes, of 77)

| Field | Verified |
|---|---|
| Official source URL | 77 |
| Profit target(s) | 65 |
| Max loss / drawdown amount | 68 |
| Profit split (figure or note) | 62 |
| Drawdown type | 56 |
| Account size ladder | 54 |
| Daily loss limit | 52 |
| Payout conditions note | 50 |
| Any list price | 42 |
| Full price ladder for every size | 30 |

## Per-firm register

| Firm (slug) | Status | Logo file | Programmes | Fields verified | Gaps |
|---|---|---|---|---|---|
| FTMO (`ftmo`) | active | `assets/logos/ftmo.png` | FTMO Challenge: 2-Step; FTMO Challenge: 1-Step; FTMO Instant Account; FTMO Futures (Growth / Pro) | markets, platforms, max allocation, years, 4 programmes (sizes/targets/DD/split/payout as sourced) | HQ; 1-Step/Instant sizes+prices; Futures ladder+prices |
| The5ers (`the5ers`) | active | `assets/logos/the5ers.svg` | High Stakes (2-Step); Bootcamp (3-Step) | markets, platforms, max allocation, years, 2 programmes (sizes/targets/DD/split/payout as sourced) | HQ; full High Stakes/Bootcamp price ladders |
| FundedNext (`fundednext`) | active | `assets/logos/fundednext.png` | Stellar 2-Step; Stellar 1-Step; Stellar Lite | markets, HQ, max allocation, 3 programmes (sizes/targets/DD/split/payout as sourced) | Platforms; $200K price conflict (see discrepancies) |
| Funding Pips (`funding-pips`) | active | FAILED — monogram fallback | 2-Step Standard; 2-Step Flex; 2-Step Pro; 1-Step Flex | markets, 4 programmes (sizes/targets/DD/split/payout as sourced) | Logo (bot block); platforms; HQ; full ladders; per-model split/payout |
| E8 Markets (`e8-markets`) | active | `assets/logos/e8-markets.png` | E8 One (1-Step, customisable); E8 Pro (1-Step) | markets, max allocation, 2 programmes (sizes/targets/DD/split/payout as sourced) | Platforms; HQ; E8 Pro ladder |
| Alpha Capital Group (`alpha-capital`) | active | `assets/logos/alpha-capital.svg` | Alpha Pro 8% (2-Step); Alpha Pro 6% (2-Step); Alpha One 10% (1-Step); Alpha Direct (instant) | markets, platforms, HQ, max allocation, 4 programmes (sizes/targets/DD/split/payout as sourced) | Phase-2 targets; drawdown type |
| Topstep (`topstep`) | active | `assets/logos/topstep.webp` | Trading Combine | markets, platforms, max allocation, 1 programmes (sizes/targets/DD/split/payout as sourced) | HQ |
| Apex Trader Funding (`apex-trader-funding`) | active | FAILED — monogram fallback | EOD Trailing Evaluation; Intraday Trailing Evaluation | markets, max allocation, 2 programmes (sizes/targets/DD/split/payout as sourced) | Logo (bot block); prices; platforms; HQ; activation fee conflict |
| My Funded Futures (`my-funded-futures`) | active | `assets/logos/my-funded-futures.png` | Rapid; Pro | markets, 2 programmes (sizes/targets/DD/split/payout as sourced) | Platforms; HQ; non-$50K figures; Builder/Signature |
| Take Profit Trader (`take-profit-trader`) | active | `assets/logos/take-profit-trader.svg` | Test — EOD; Test — Intraday / Classic | markets, platforms, max allocation, 2 programmes (sizes/targets/DD/split/payout as sourced) | HQ; Intraday/Classic list prices |
| TradeDay (`tradeday`) | active | `assets/logos/tradeday.webp` | Intraday Evaluation; EOD Evaluation | markets, platforms, years, 2 programmes (sizes/targets/DD/split/payout as sourced) | HQ; larger sizes |
| Tradeify (`tradeify`) | active | `assets/logos/tradeify.png` | Growth Evaluation; Select Evaluation | markets, platforms, max allocation, 2 programmes (sizes/targets/DD/split/payout as sourced) | Prices (homepage configurator broken); HQ; Lightning model |
| AquaFunded (`aquafunded`) | active | `assets/logos/aquafunded.png` | 2 Step Standard (CFD); 2 Step Pro (CFD); 1 Step Standard (CFD); Instant Funding Pro (CFD) | markets, platforms, max allocation, 4 programmes (sizes/targets/DD/split/payout as sourced) | HQ; per-model size ladders+prices |
| Blueberry Funded (`blueberry-funded`) | active | `assets/logos/blueberry-funded.png` | Prime (2-Step); Flex (1-Step); 1-Step | markets, 3 programmes (sizes/targets/DD/split/payout as sourced) | Prices; platforms; HQ |
| Maven Trading (`maven`) | active | `assets/logos/maven.png` | Standard 2-Step; Standard 1-Step; Standard 3-Step | markets, platforms, max allocation, years, 3 programmes (sizes/targets/DD/split/payout as sourced) | HQ; full 1-Step/3-Step ladders |
| The Trading Pit (`the-trading-pit`) | active | `assets/logos/the-trading-pit.svg` | CFD Prime 1-Phase; CFD Prime 2-Phase | markets, platforms, max allocation, 2 programmes (sizes/targets/DD/split/payout as sourced) | HQ; full price ladder; payout terms |
| City Traders Imperium (`city-traders-imperium`) | active | `assets/logos/city-traders-imperium.png` | 1-Step Challenge; 2-Step Challenge | markets, platforms, max allocation, years, 2 programmes (sizes/targets/DD/split/payout as sourced) | HQ; base split; Instant/Direct models |
| Audacity Capital (`audacity-capital`) | active | `assets/logos/audacity-capital.webp` | Ability Challenge (2-Step); Ability One (1-Step); FTP Instant Funding | markets, max allocation, years, 3 programmes (sizes/targets/DD/split/payout as sourced) | Platforms; HQ; Ability One/FTP rules+prices |
| Instant Funding (`instant-funding`) | active | `assets/logos/instant-funding.png` | Instant Funding (Clarity); One-Phase (Clarity); Pass Now Pay Later | markets, platforms, HQ, years, 3 programmes (sizes/targets/DD/split/payout as sourced) | Standard-model sizes+prices; PNPL activation amount |
| Funded Trading Plus (`funded-trading-plus`) | active | `assets/logos/funded-trading-plus.ico` | 1-Step Express; 2-Step Classic; Pass Now Pay Later | markets, 3 programmes (sizes/targets/DD/split/payout as sourced) | Prices; platforms; HQ; Express/Classic ladders |
| Goat Funded Trader (`goat-funded-trader`) | active | `assets/logos/goat-funded-trader.webp` | 2-Step Challenge | markets, platforms, max allocation, 1 programmes (sizes/targets/DD/split/payout as sourced) | HQ; platforms beyond MT5; base split; price anomalies (see discrepancies) |
| Blue Guardian (`blue-guardian`) | active | `assets/logos/blue-guardian.png` | Instant Standard (CFD); 1 Step Standard (CFD); 2 Step Standard (CFD); Zero (Futures, 1-Step) | markets, platforms, max allocation, 4 programmes (sizes/targets/DD/split/payout as sourced) | HQ; CFD platforms; 1/2-Step sizes+prices; seasonal logo |
| Lark Funding (`lark-funding`) | active | `assets/logos/lark-funding.png` | 1-Step Evaluation; 1-Step Max; 3-Step Evaluation; Instant Funding | markets, max allocation, 4 programmes (sizes/targets/DD/split/payout as sourced) | Platforms; HQ; 3-Step/Instant ladders+prices |
| FunderPro (`funderpro`) | active | `assets/logos/funderpro.webp` | Classic 2-Phase; Instant Funding | markets, platforms, max allocation, 2 programmes (sizes/targets/DD/split/payout as sourced) | HQ; full Classic ladder; Instant rules |
| Hola Prime (`hola-prime`) | active | FAILED — monogram fallback | 1-Step Fly; 2-Step Fly; 1-Step Prime (Forex) | markets, platforms, max allocation, 3 programmes (sizes/targets/DD/split/payout as sourced) | Logo (bot block); prices; HQ |
| For Traders (`for-traders`) | active | `assets/logos/for-traders.svg` | Fast 1-Step (Forex); Classic 2-Step (Forex) | markets, max allocation, years, 2 programmes (sizes/targets/DD/split/payout as sourced) | Targets; drawdown %; platforms; HQ country |
| BrightFunded (`brightfunded`) | active | `assets/logos/brightfunded.png` | 2-Step Bright (CFD) | markets, max allocation, years, 1 programmes (sizes/targets/DD/split/payout as sourced) | Platforms; HQ; 1-Step/Instant models |
| Elite Trader Funding (`elite-trader-funding`) | active | `assets/logos/elite-trader-funding.ico` | 1 Step Evaluation; EOD Evaluation; Direct to Funded | markets, max allocation, years, 3 programmes (sizes/targets/DD/split/payout as sourced) | Platforms; HQ; EOD $100K price; Direct rules |
| Lucid Trading (`lucid-trading`) | active | `assets/logos/lucid-trading.png` | LucidPro Evaluation; LucidFlex Evaluation; LucidDaily Evaluation | markets, max allocation, 3 programmes (sizes/targets/DD/split/payout as sourced) | Prices; funded split; platforms; HQ |
| Bulenox (`bulenox`) | active | `assets/logos/bulenox.svg` | Qualification (Futures) | markets, platforms, HQ, max allocation, 1 programmes (sizes/targets/DD/split/payout as sourced) | Full platform list |

### Official source URLs per firm (all checked 2026-12-10)

- **FTMO** — official site https://ftmo.com; [Official site](https://ftmo.com/en/); [How FTMO works](https://ftmo.com/en/blog/how-ftmo-works/)
- **The5ers** — official site https://the5ers.com; [Official site](https://the5ers.com/); [High Stakes](https://the5ers.com/high-stakes/); [Bootcamp](https://the5ers.com/bootcamp/)
- **FundedNext** — official site https://fundednext.com; [Official site](https://fundednext.com/); [CFD challenges](https://fundednext.com/cfds); [Stellar 2-Step help article](https://help.fundednext.com/en/articles/17255124-stellar-2-step-challenge)
- **Funding Pips** — official site https://fundingpips.com; [Official blog — 2-Step models](https://fundingpips.com/blog/fundingpips-2-step-vs-blueberry-funded-prime); [Official blog — rules guide](https://fundingpips.com/blog/prop-firm-rules)
- **E8 Markets** — official site https://e8markets.com; [E8 One](https://e8markets.com/e8-one); [E8 Pro](https://e8markets.com/e8-pro); [Custom account help article](https://help.e8markets.com/en/articles/8880316-what-is-the-custom-account)
- **Alpha Capital Group** — official site https://alphacapitalgroup.uk; [Official site](https://alphacapitalgroup.uk/)
- **Topstep** — official site https://www.topstep.com; [Official site](https://www.topstep.com/); [Trading Combine parameters](https://help.topstep.com/en/articles/8284197-trading-combine-parameters)
- **Apex Trader Funding** — official site https://apextraderfunding.com; [Official site](https://apextraderfunding.com/); [EOD evaluations help](https://apextraderfunding.com/help-center/eod-trailing-drawdown-accounts/eod-evaluations/); [Intraday evaluations help](https://apextraderfunding.com/help-center/evaluation-accounts-ea/intraday-trailing-drawdown-evaluations/)
- **My Funded Futures** — official site https://myfundedfutures.com; [Official site](https://myfundedfutures.com/); [Rapid plan](https://myfundedfutures.com/plans/rapid); [Pro plan](https://myfundedfutures.com/plans/pro)
- **Take Profit Trader** — official site https://takeprofittrader.com; [Official site](https://takeprofittrader.com/)
- **TradeDay** — official site https://www.tradeday.com; [Official site](https://www.tradeday.com/)
- **Tradeify** — official site https://tradeify.co; [Official site](https://tradeify.co/); [Growth evaluation help](https://help.tradeify.co/en/articles/10495915-growth-evaluation-accounts); [Select vs Growth help](https://help.tradeify.co/en/articles/13252431-select-vs-growth-choosing-your-evaluation-type)
- **AquaFunded** — official site https://www.aquafunded.com; [Official site](https://www.aquafunded.com/); [Compare CFD models](https://www.aquafunded.com/help/cfds/compare-models)
- **Blueberry Funded** — official site https://blueberryfunded.com; [Official site](https://blueberryfunded.com/); [Prime challenge help](https://help.blueberryfunded.com/en/articles/12136509-what-is-the-prime-challenge); [1-Step vs Flex help](https://help.blueberryfunded.com/en/articles/16591514-what-s-the-difference-between-the-1-step-and-the-flex-1-step)
- **Maven Trading** — official site https://maventrading.com; [Official site](https://maventrading.com/); [Challenges](https://maventrading.com/challenges); [2-Step challenge](https://maventrading.com/challenges/2-step)
- **The Trading Pit** — official site https://www.thetradingpit.com; [Official site](https://www.thetradingpit.com/); [CFD intraday rules](https://support.thetradingpit.com/en/articles/882551-cfd-intraday-rules)
- **City Traders Imperium** — official site https://citytradersimperium.com; [Official site](https://citytradersimperium.com/); [Choosing your funding program](https://citytradersimperium.com/choosing-your-funding-program/)
- **Audacity Capital** — official site https://audacity.capital; [Official site](https://audacity.capital/)
- **Instant Funding** — official site https://instantfunding.com; [Official site](https://instantfunding.com/); [Instant Funding Clarity help](https://instantfunding.com/help/instant-funding-clarity/); [One-Phase Clarity help](https://instantfunding.com/help/one-phase-clarity/); [Pass Now Pay Later help](https://instantfunding.com/help/pass-now-pay-later/)
- **Funded Trading Plus** — official site https://www.fundedtradingplus.com; [1-Step Express help](https://help.fundedtradingplus.com/1-step-express-program-information/); [2-Step Classic help](https://help.fundedtradingplus.com/2-step-classic-program-information/); [Pass Now Pay Later help](https://help.fundedtradingplus.com/pass-now-pay-later-program-information/)
- **Goat Funded Trader** — official site https://www.goatfundedtrader.com; [Official site](https://www.goatfundedtrader.com/)
- **Blue Guardian** — official site https://blueguardian.com; [Official site](https://blueguardian.com/); [CFD plans FAQ](https://blueguardian.com/faq/collections/19810140-cfd-plans); [1 Step Standard rules](https://blueguardian.com/faq/articles/18426782-1-step-standard-rules)
- **Lark Funding** — official site https://larkfunding.com; [Official site](https://larkfunding.com/); [1-Step evaluation details](https://larkfunding.com/help/trading-rules-guidelines/1-step-career-evaluation-details); [1-Step Max](https://larkfunding.com/1stepmax)
- **FunderPro** — official site https://funderpro.com; [Official site](https://funderpro.com/)
- **Hola Prime** — official site https://holaprime.com; [Official site](https://holaprime.com/); [Why choose Hola Prime (official FAQ)](https://holaprime.com/forex/faq/about-hola-prime/why-choose-hola-prime-over-other-prop-firms/)
- **For Traders** — official site https://fortraders.com; [Official site](https://fortraders.com/); [Challenges](https://fortraders.com/challenges)
- **BrightFunded** — official site https://brightfunded.com; [Official site](https://brightfunded.com/)
- **Elite Trader Funding** — official site https://elitetraderfunding.app; [Official site](https://elitetraderfunding.app/); [1 Step evaluation](https://elitetraderfunding.app/1-step-evaluation); [EOD evaluation](https://elitetraderfunding.app/end-of-day-evaluation)
- **Lucid Trading** — official site https://lucidtrading.com; [LucidPro evaluation help](https://support.lucidtrading.com/en/articles/12890029-lucidpro-evaluation-account); [LucidFlex evaluation help](https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account); [LucidDaily evaluation help](https://support.lucidtrading.com/en/articles/15996664-luciddaily-evaluation)
- **Bulenox** — official site https://bulenox.com; [Official site](https://bulenox.com/); [Accounts and pricing](https://bulenox.com/accounts-pricing)

## Logo register

All files under `assets/logos/`, downloaded from the official source URL shown and
verified with `file`. White logos must be rendered on a dark background.

| Firm | File | Size | Type | Official source URL | Note |
|---|---|---|---|---|---|
| FTMO | `assets/logos/ftmo.png` | 12,466 B | PNG | https://ftmo.com/app/themes/ftmo-com/public/images/favicon/favicon-512.png |  |
| The5ers | `assets/logos/the5ers.svg` | 4,316 B | SVG | https://wp.the5ers.com/wp-content/uploads/2025/12/white-full-logo-1.svg | white logo |
| FundedNext | `assets/logos/fundednext.png` | 3,153 B | PNG | https://fundednext.com/images/fundednext-logo-white.png | white logo |
| Funding Pips | — FAILED | — | — | https://fundingpips.com | Bot checkpoint/block on homepage, favicon and apple-touch-icon; help-centre favicon also blocked or HTML. Use monogram fallback; retry from a real browser session. |
| E8 Markets | `assets/logos/e8-markets.png` | 186,602 B | PNG | https://help.e8markets.com/favicon.ico | 450×450 PNG served at help-centre favicon.ico URL |
| Alpha Capital Group | `assets/logos/alpha-capital.svg` | 7,921 B | SVG | https://alphacapitalgroup.uk/images/Alpha-Capital-Logo-White.svg | white logo |
| Topstep | `assets/logos/topstep.webp` | 19,750 B | WEBP | https://cdn.prod.website-files.com/69e902b0a74d3d99a517f56d/6a299fdfbdc3a918fdf4b3ff_topstep_logo-white.webp | white logo |
| Apex Trader Funding | — FAILED | — | — | https://apextraderfunding.com | Bot checkpoint/block on homepage, favicon and apple-touch-icon; help-centre favicon also blocked or HTML. Use monogram fallback; retry from a real browser session. |
| My Funded Futures | `assets/logos/my-funded-futures.png` | 7,673 B | PNG | https://myfundedfutures.com/images/mffu/apple-touch-icon.png |  |
| Take Profit Trader | `assets/logos/take-profit-trader.svg` | 4,263 B | SVG | https://takeprofittrader.com/assets/desktop-logo.svg |  |
| TradeDay | `assets/logos/tradeday.webp` | 12,006 B | WEBP | https://cdn.prod.website-files.com/696509b94e1d014f63369766/6a198aa7c5696f2d00ddad82_TRADE%20DAY%202.0.webp |  |
| Tradeify | `assets/logos/tradeify.png` | 1,354 B | PNG | https://cdn.prod.website-files.com/679b064a680c614548672a06/6a846285c8860b569a8eb4d3_icon.png | small 32×32 icon |
| AquaFunded | `assets/logos/aquafunded.png` | 3,047 B | PNG | https://www.aquafunded.com/images/webclip.png |  |
| Blueberry Funded | `assets/logos/blueberry-funded.png` | 873 B | PNG | https://blueberryfunded.com/favicon.ico | small 40×40 icon; PNG served at favicon.ico URL |
| Maven Trading | `assets/logos/maven.png` | 610 B | PNG | https://maventrading.com/favicon.png |  |
| The Trading Pit | `assets/logos/the-trading-pit.svg` | 4,342 B | SVG | https://www.thetradingpit.com/assets/global/logo-dark-4.svg |  |
| City Traders Imperium | `assets/logos/city-traders-imperium.png` | 16,304 B | PNG | https://b4647544.assetcdn.net/2.0/4647544/wp-content/uploads/2020/03/City-Traders-Imperium-Logo-3-300x300.png |  |
| Audacity Capital | `assets/logos/audacity-capital.webp` | 3,204 B | WEBP | https://d155jn6047zdky.cloudfront.net/audacity-logo__webp__orig.webp |  |
| Instant Funding | `assets/logos/instant-funding.png` | 1,949 B | PNG | https://instantfunding.com/wp-content/uploads/2025/04/cropped-if-favicon-1-192x192.png |  |
| Funded Trading Plus | `assets/logos/funded-trading-plus.ico` | 7,406 B | ICO | https://www.fundedtradingplus.com/favicon.ico | ICO 48/32 |
| Goat Funded Trader | `assets/logos/goat-funded-trader.webp` | 7,096 B | WEBP | https://cdn.prod.website-files.com/692d3a3e37a293dd19f3b43e/692e4dc2637f15bb6567ebea_Brand%20Nav%20Logo.webp |  |
| Blue Guardian | `assets/logos/blue-guardian.png` | 156,044 B | PNG | https://blueguardian.com/api/brand-media/file/bg-icon-xmas.png | SEASONAL Christmas icon currently served by official site — replace when standard icon returns |
| Lark Funding | `assets/logos/lark-funding.png` | 24,230 B | PNG | https://larkfunding.com/apple-touch-icon.png |  |
| FunderPro | `assets/logos/funderpro.webp` | 1,834 B | WEBP | https://funderpro.com/wp-content/uploads/2024/03/fplogo.webp |  |
| Hola Prime | — FAILED | — | — | https://holaprime.com | Bot checkpoint/block on homepage, favicon and apple-touch-icon; help-centre favicon also blocked or HTML. Use monogram fallback; retry from a real browser session. |
| For Traders | `assets/logos/for-traders.svg` | 4,848 B | SVG | https://fortraders.com/icon.svg | white logo |
| BrightFunded | `assets/logos/brightfunded.png` | 862 B | PNG | https://framerusercontent.com/images/wMBYpuHt6MZGcEbBvKD4slEqxS4.png |  |
| Elite Trader Funding | `assets/logos/elite-trader-funding.ico` | 4,192 B | ICO | https://elitetraderfunding.app/favicon.ico | ICO (multi-size) |
| Lucid Trading | `assets/logos/lucid-trading.png` | 2,830 B | PNG | https://support.lucidtrading.com/favicon.ico | 64×64 PNG served at support favicon.ico URL |
| Bulenox | `assets/logos/bulenox.svg` | 67,753 B | SVG | https://bulenox.com/assets/logo-iXtDrF5P.svg |  |

## Excluded firms

| Firm | Finding on 2026-12-10 | Action |
|---|---|---|
| SeacrestFunded | `seacrestfunded.com` serves a parked-domain page ("This domain may be for sale") | **Removed** from `REAL_FIRMS` (was a V2 unverified shell). Slug `seacrestfunded` no longer exists — coordinator must drop any links/copy referencing it. |
| Funded Engineer | `fundedengineer.com` returns only a redirect to a parked lander; no operating programme evidence | Excluded as defunct/parked. |
| DNA Funded | `dnafunded.com` gave an empty reply and no official pages could be found in search | Excluded as unverifiable — do not list without credible official evidence. |

Also rejected as a source: `mavenpropfirm.com` (bonus/top-up language, appears to be a
Maven Trading lookalike). Maven facts come only from `maventrading.com`.

## Discrepancies and cautions found on official pages

- **FundedNext Stellar 2-Step $200K:** CFD page $1,099.99 vs help centre $999.99. Stored $1,099.99 with a flag in the challenge notes.
- **Apex Trader Funding activation fee:** official pages conflict ($69 vs $89). Exact fee left unverified.
- **FTMO pricing currency:** EUR list prices stored; a USD variant is shown by region. BrightFunded prices are EUR. All other stored prices are USD.
- **Goat Funded Trader price ladder:** $5K ($36) and $10K ($65) list prices sit below neighbouring sizes in the official configurator — stored as shown, flagged in notes.
- **Tradeify homepage configurator** repeated the same price/rules across sizes (broken), so Tradeify prices are unverified rather than copied.
- **Alpha Capital Group** catalogue prices are base list prices; on-demand payout / 90% split add-ons change the price.
- **Blue Guardian 1 Step Standard target** changed 10% → 9% for accounts bought from 20 Aug 2026; 9% stored with the date noted.
- Several firms show discounted/checkout prices prominently (e.g. Take Profit Trader Intraday, My Funded Futures, Maven coupon prices). Only list/pre-promo prices were stored; where no list price was shown the price is unverified.
- Split figures like "up to 90/100%" are stored as notes, not as the base `profitSplitPct`, unless the official page states that figure as the standard split.

## data.js shape (coordinator notes)

Backward-compatible: `window.FC2.REAL_FIRMS`, `fixtureFirms()`, `fixturePlans()`,
`CASE_STAGES`, `DEMO_CASES`, `ARTICLES`, `TOOLS` all keep their names and existing
firm fields (`id, slug, name, monogram, officialSite, marketHint, markets, jurisdiction,
yearsOperating, assets, platforms, maxAllocation, promotion, rating, reviewCount,
addedAt, verification, fieldStatus`). Fictional fixtures are unchanged and remain
demo/sandbox only.

New on each real firm: `status:"active"`, `logo` (path or null), `logoSourceUrl`,
`sources:[{label,url,checkedAt}]`, `challenges:[…]`. `verification.status` is now
`"partially verified"` with `checkedAt:"2026-12-10"`; `fieldStatus` gained
`challenges` and `logo` keys. `TopStep` was renamed to official branding `Topstep`
(slug unchanged). `seacrestfunded` slug removed.

New export `window.FC2.REAL_PLANS` (267 rows) flattens challenges × account sizes
using the same field names as `fixturePlans()` (`id, firmId, firmName, firmSlug, market,
name, size, currency, steps, targets, dailyLossPct, maxLossPct, drawdownType,
leverageOrContracts, profitSplitPct, firstPayoutDays, payoutCycleDays, fee, billing,
activationFee, resetFee, news, ea, weekend, consistency, minDays, source`) plus
`profitTargetAmount, dailyLossAmount, maxLossAmount, profitSplitNote, payoutNote, notes`
for futures-style dollar limits. `fee` is the list price for that size, else
`priceFrom`, else null. `window.FC2.REAL_DATA_CHECKED_AT === "2026-12-10"`.

Challenge object fields: `name, market, steps` (0=instant), `accountSizes, currency,
pricesBySize, priceFrom, billing, profitTargetsPct` (per phase; null entry = unverified),
`profitTargetsBySize, dailyLossPct, dailyLossBySize, maxLossPct, maxLossBySize,
drawdownType, profitSplitPct, profitSplitNote, payoutNote, minTradingDays, consistency,
leverageOrContracts, activationFee, sourceUrl, checkedAt, notes`.
`pricesBySize`/`*BySize` objects are keyed by account size as a string.
Any null/empty value means unverified — render as "unverified", never as 0.

Rendering work still needed outside this workstream: `app.js` currently renders real-firm
profiles with hard-coded "shell pending verification" copy and uses fictional
`fixturePlans()` for challenges/matcher — the coordinator must wire `challenges`,
`REAL_PLANS`, `logo` (dark background for white logos; monogram fallback for the
3 missing) and `sources` into the UI, and must not merge real and fixture plans.
