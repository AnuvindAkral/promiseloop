# PromiseLoop demo — check product claims

PromiseLoop is a product idea for Hawky.ai. It helps a team check whether an ad matches the product, look at customer reports, fix a wrong claim and plan a way to check the result.

## Try the demo

The first example is a Commuter backpack ad that says it fits laptops up to 16 inches. The discovery call says the redesigned bag supports laptops up to 15.6 inches.

1. **See the issue.** Read what the call says and what it does not prove.
2. **Fix the claim.** Change the number, check it against the reported size and save a decision in the demo. Nothing is published.
3. **Check the result.** See what a customer test could measure and change the made-up numbers.

You can open other call examples, follow a made-up order, explore return goals and ad sales, or inspect sample data. These details are optional. For listing, packing and colour cases, the demo saves a suggested check for a person; it does not confirm the claim.

## Why this solution

The quickest fix is to check and correct ads and listings by hand. Customer support can also answer fit questions, but that does not fix a wrong product page. PromiseLoop would link the ad, approved product version, customer message and return when the records match. Have Growth and Product review one Commuter case using file exports. Track how many returns match the right product version and ad, and how long each review takes. Agree on goals with Breltz before adding connections.

## Customer test

The idea is simple: correct product details may prevent some avoidable returns while keeping sales healthy. Fix a known error first. Then, on the website, randomly show visitors one of two accurate pages: a corrected page, and a corrected page with a checked size guide. This tests the added guide, not PromiseLoop itself or whether the required correction helps. Before starting, agree on the visitor count and end date using past traffic and return rates. Do not stop early because the numbers look good. Compare purchases, money left after costs and returns once each order's return period ends. Count failed deliveries separately.

For a marketplace listing, compare similar delivered orders for the same product version. Other changes can affect those orders, so treat the result as a guide, not proof.

This demo does not run a customer test, connect to client systems or publish an ad. The made-up results do not show that an ad caused a return. The call gives no build budget, running cost or price, so commercial value is still unknown.

## What the call reported

- The Commuter ad said laptops up to 16 inches fit; the call says the redesigned Commuter supports laptops up to 15.6 inches.
- The Commuter was described as about 30% of website revenue.
- Website returns after delivery were reported at 21–22%, against a goal below 12%. The amount left after direct costs was reported at 9%, against a goal of at least 18%.
- Operations said 75–80% of Commuter returns were unused and could be resold. The call also mentioned a ₹140–180 reverse pickup cost, plus handling.
- The call mentioned a possible old Myntra listing, packing complaints and colour complaints. A creator video was said to bring in five times its ad spend in purchase revenue, before returns. The live listing, packing video and colour ads still need to be checked.
- The call does not measure how much any one ad or issue affects returns. Failed cash-on-delivery shipments, buying several colours, product quality and other causes also need to be counted.

For a real customer test, start with Shopify orders, the returns sheet, Freshdesk messages, Meta ads and spend, and approved product details. Match records only when their order or item numbers agree. Keep unmatched records visible and add ad tags going forward. The main website measure is money left per visitor. Also track purchases, returns after the return period, customer complaints and failed cash-on-delivery deliveries. Check sales after returns separately from profit, and use costs approved by Finance.

## What is made up

- The sample orders, messages, returns, ad tags and item checks are fictional.
- The message suggestion uses word matching. A person must check the suggested reason.
- Return counts, rates, costs and ad examples are assumptions. They are not customer results or proof of cause.
- The optional data sample shows how the checks work. It is not client data.
- The page runs in your browser and makes no network requests. Do not enter personal customer information.

## Files

- `index.html` — the guided page and optional details.
- `app.js` — page steps, case choices, checks and examples.
- `workflow.js` — sample cases and planning numbers.
- `engine.js` — checks for claims and sample records.
- `sample-evidence.json` — made-up data for the optional checks.
- `PromiseLoop_Submission.docx` — one-page proposal with the call evidence and test plan.
- `tests/` — checks for the logic and an optional browser test.

## Check the files

You need Node.js 18 or newer. The browser test also needs Python Playwright and Chromium.

```sh
node --check engine.js
node --check workflow.js
node --check app.js
node --test tests/*.test.cjs
python3 tests/browser_test.py
```

The browser test checks the main flow, calculations, keyboard use, page labels, mobile widths, safe text handling and that the page makes no network calls. It is not a full accessibility or security review, and it does not prove the idea works with real customers.
