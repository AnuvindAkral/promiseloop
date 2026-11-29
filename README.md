# PromiseLoop

Breltz is selling more bags, but keeping less of the money. Some customers may be buying with expectations the product cannot meet, while the growth team cannot see which purchases eventually come back.

PromiseLoop is a small product concept for Hawky.ai. It helps the team spot a product promise that needs fixing, check the proposed correction and plan how to measure the result.

## Try it

Open the [demo](https://anuvindakral.github.io/promiseloop/) once GitHub Pages has deployed it, or open `index.html` with `app.js` and `engine.js` in the same folder. No account or API key is needed.

1. Find the issue: start with the reported 16-inch laptop claim and compare it with the 15.6-inch specification.
2. Fix the promise: check 16, change it to 15.6, check again and save the demo decision.
3. Measure impact: move the slider to see how the two hypothetical ads compare after lost revenue.
4. If you want to look under the hood, open the optional data checks. Change the sample, run the rules and see how order and return counts change. Checking a revised claim preserves the original claim and its historical links.

## Why this approach

The discovery call suggests that inaccurate promises and incomplete feedback may contribute to avoidable returns. It does not establish how many returns they cause. The first pilot would be the Commuter 28L, with other return drivers investigated separately.

The proposed deployment would use approved product specifications, Shopify orders, a returns sheet, Freshdesk and Meta read access. Correct known inaccurate information immediately, then test better accurate information against the corrected baseline. Measure contribution per website visitor and post-delivery returns once the return window closes; monitor conversion and RTO separately.

## What is real in the demo?

- Case facts are reported observations from a fictional discovery call; all order records and financial comparisons are simulated.
- The numeric claim check and sample reconciliation run in the browser. Subjective visual claims need a human review.
- The sample uses unit-level orders and completed returns. It does not reconcile refunds or full financial contribution. Creative tags indicate association, not causation. Missing links stay unknown.
- The demo has no live AI, API integrations, persistent approvals or publication permissions. It does not alter any advertisements. Use only anonymised or synthetic input.

`index.html` is the interface; `app.js` handles interactions; `engine.js` checks the data; `sample-evidence.json` is the fixture. See `TESTS.md` for verification scope.

## Release 3.1

The correction input and data checks share a single numeric rule. A saved decision cannot be recorded twice for the same case and revision in one session. The illustrative before-and-after ad copy is shown alongside the check. Decisions still require real human approval and publication outside the demo.

To rerun the regression checks (Node 18+):

```sh
node --check app.js
node --check engine.js
node --test tests/engine.test.cjs
```

Optional browser regression suite: install Python Playwright and its Chromium browser in a development environment, then run `python3 tests/browser_test.py`. Set `CHROMIUM_PATH` if using a separately installed Chromium. The site itself requires none of these development tools.
