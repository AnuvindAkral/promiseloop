# PromiseLoop

Breltz is selling more bags, but keeping less of the money. PromiseLoop is a product concept for Hawky.ai that brings advertising, orders, customer complaints and returns together so the team can correct inaccurate promises and test whether the changes improve profit.

## Try the demo

[Open the hosted prototype](https://anuvindakral.github.io/promiseloop/).

1. **Find the issue.** Start with the reported 16-inch laptop claim and the 15.6-inch official specification. Follow one fictional returned bag. Open the call evidence or review its return reason if you want more detail.
2. **Fix the promise.** Use the recommended claim, or enter your own and check it. Save the checked proposal to see the measurement plan for that case. This does not publish an ad.
3. **Measure impact.** Read the planned pilot and adjust the illustrative return rate. Open the optional assumptions to test changes in sales volume, costs, the overall return target and retained ROAS.

Other cases and the editable data checks are available on demand. Reset demo clears the session decisions and restores the sample.

## Why this approach?

The discovery call points to a gap between product expectations and the experience delivered. The team lacks a consistent product review step and cannot connect many customer outcomes to acquisition. The magnitude of this problem is unknown. Start with Commuter 28L; verify known claim discrepancies, correct them, then compare accurate product information with an improved accurate experience. Keep RTO, manufacturing defects and multi-colour ordering separate. Measure mature returns, contribution per eligible website visitor, conversion and retained revenue; for marketplaces, use comparable delivered-item cohorts when visitor data is unavailable.

## What the prototype demonstrates

- Reported call facts and fictional linked records are distinct. Tagged acquisition is association, not causation; missing attribution stays unknown.
- Numeric claim checks, transparent keyword-based complaint suggestions, human review, session decisions and financial calculations run in the browser. Financial scenarios are illustrative, not forecasts or observed results.
- No live AI, commerce/ad integrations, persistent approvals or publishing permissions. Use only synthetic or anonymised inputs. The simplified unit-level data checks do not perform full refund or finance reconciliation.
- The code preserves historical claim records. Product approval and confirmation of the actual published asset are required outside the demo.

## Run locally

Serve this folder using `python3 -m http.server 8000` and open `http://localhost:8000`. No build or API key is needed.

- `index.html`: interface
- `app.js`: interactions
- `engine.js`: structured evidence checks
- `workflow.js`: example case data and measurement calculations
- `sample-evidence.json`: independent synthetic import fixture

## Tests

Run `node --test tests/*.cjs` with Node 18+. For the browser checks, install Python Playwright and Chromium, then run `python3 tests/browser_test.py`. Set `CHROMIUM_PATH` if needed. See TESTS.md for the test scope and limitations.
