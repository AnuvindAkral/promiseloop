# PromiseLoop — Make the next sale worth keeping

Breltz is a growing backpack business, but purchases do not always turn into retained revenue. The discovery call suggests some customers are buying with expectations the product cannot meet. The team cannot reliably connect those outcomes to its marketing decisions.

PromiseLoop is a proposed Hawky.ai capability. It brings evidence from Growth, Customer Experience and Operations into one investigation, then helps the team decide what to fix and how to measure it.

## Try the prototype

Open https://anuvindakral.github.io/promiseloop/ after deployment. No account or API key is needed.

1. **Find:** pick a case. Follow a made-up order, source tag, support message, return and QC result. Review the suggested complaint category (a transparent keyword rule, not live AI). Uncertain sources stay unknown.
2. **Fix:** check the reported laptop claim or propose a review plan for subjective content. Save a demo decision. Nothing is published. Different corrections retain their own history.
3. **Measure:** the selected case's saved decision and reviewed complaint lead to its measurement plan and a hypothetical cohort comparison. Change delivered items and returns to see why reducing returns alone may not improve contribution. Marketplace comparison is per delivered item, not per visitor. The target-feasibility calculator shows the conditions needed to approach the CEO's return target.

The optional data checks allow editing or importing a small structured fixture. They validate versions, reconcile order lines and returns, quarantine unmatched records and preserve old ad claims. This fixture is separate from the guided customer examples.

## Why this pilot

The strongest directly reported conflict is 16-inch marketing versus 15.6-inch official support. The Commuter is also roughly 30% of website revenue. Fix the inaccurate claim after verifying assets and specifications; verify the reported old Myntra listing. Packing and colour require human review. These priorities are based on evidence and ease of action, not measured financial exposure. In parallel quantify COD/RTO, bracketing and quality issues rather than assume marketing explains all returns.

Use read-only Shopify orders, returns sheet, Freshdesk exports, Meta creative/spend and approved SKU versions. Join using validated identifiers; keep unmatched records and incomplete attribution visible. Capture better source tags prospectively. Require product review for new claims, correct known inaccuracies before experiments, and use a corrected baseline to test accurate information. Monitor mature post-delivery returns, contribution per eligible visitor, conversion, and retained ROAS; RTO separately. Evaluate contribution with finance-approved cost definitions.

## What is and is not demonstrated

- Transcript figures and timestamps are reported evidence; all linked customer journeys, cohort counts, prices/cost assumptions and ad revenue scenarios are fictional. No real client data, causal estimates or business results.
- `workflow.js` provides the case-specific trace, simple complaint suggestion, contribution and feasibility calculations. The guided case, saved decision and plan share a case identifier; the financial assumptions are not derived from actual observed orders.
- `engine.js` provides independent structured import checks; one line per item, completed returns only. No full refund or multi-unit reconciliation.
- A keyword suggestion may miss negation, ambiguity or context. It requires human review. A production version would evaluate AI-assisted classification against labelled tickets and keep evidence provenance. The prototype does not deploy live AI, integrations, persistent approval records or advertising actions.
- No secrets or customer PII should be entered into this public demo. All calculations are local to the browser. No external services are required.

## Run checks

Node 18+:

```sh
node --check engine.js
node --check workflow.js
node --check app.js
node --test tests/*.test.cjs
```

Optional Python Playwright/Chromium browser suite: `python3 tests/browser_test.py` (install Playwright and Chromium in a development environment first; `CHROMIUM_PATH` can point to an existing browser). See TESTS.md for the scope and limitations.
