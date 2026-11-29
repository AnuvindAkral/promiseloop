# PromiseLoop 4.2 — checks

These checks help make sure the simple flow keeps working while the sample records and calculations stay intact.

## What is checked

- The laptop ad example and the three steps: See the issue → Fix the claim → Check the result.
- Other cases, the sample order and the data tools start closed.
- Ad size checks, saved decisions and older decisions.
- Other cases are saved as review plans, not claims the demo has verified.
- Sample order, message, return and ad links. The page leaves the ad unknown when no tag is available.
- Suggested return reason, unclear messages and person review.
- Results stay hidden until a decision is saved. Each case shows its own plan and made-up numbers.
- Each case names its own comparison; website tests set the visitor count and end date before launch.
- Example results change by case and are labelled as made-up, not customer results.
- Each case has a record-match and review-time check; marketplace before-and-after results are treated as clues, not proof.
- Money left per website visitor and per delivered marketplace item.
- Return calculations, cases where fewer sales can mean less money, the 12% goal example and the ad sales example.
- Small and large screens, keyboard use, input labels, unique page IDs, text contrast, safe display of imported text and no network requests.

## Run the checks

You need Node.js 18 or newer. The browser check also needs Python Playwright and Chromium.

```sh
node --check engine.js
node --check workflow.js
node --check app.js
node --test tests/*.test.cjs
python3 tests/browser_test.py
```

The browser check puts the local scripts into a test page because some browsers block local files. It is not a full accessibility or security review, and it does not prove that the idea works with real customers.
