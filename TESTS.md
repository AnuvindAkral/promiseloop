# Release 3.1 verification

## Executed checks

- Node syntax checks: `app.js` and `engine.js` passed.
- Node regression suite: 17/17 tests passed.
- Chromium / Playwright suite: 61/61 assertions passed. These assertions are not code coverage.

The browser suite embeds the exact release JavaScript in the HTML test document because direct URL navigation was blocked in the test environment. The test harness uses hashes to allow only these exact scripts; the deployed page uses same-origin external scripts and a restrictive Content Security Policy. No hosted JavaScript execution was verified for release 3.1.

## Defects fixed and regression checks

- Screen-size input below 1, above 40, blank, or with more than one decimal place is rejected. Both the form and imported evidence use the same numeric rule. An unsupported 16-inch claim is rejected; a 15.6-inch claim passes the specification check, not physical fit or approval.
- The same case and revision cannot be saved twice in a session. Editing invalidates a previous check; a distinct revision can be saved. Tested for numeric and qualitative decisions.
- Before-and-after illustrative ad copy updates with the draft. Original claim history remains intact.
- Unregistered product versions no longer count as matched creative tags. Groups reconcile to mature counts, RTO stays separate, and duplicate/unmatched records are rejected or quarantined.
- JSON import, malformed JSON, export, safe rendering of HTML-like input, and reset tested. Async file reads are guarded against overwriting newer edits or resets (code review; not a timing regression test).
- Keyboard skip link, focus transfer, accessible labels, unique IDs, selected text/control contrast pairs and layouts at 320, 375, 768 and 1280px checked. This is a targeted accessibility review, not a full WCAG conformance audit.
- Restrictive CSP blocks unauthorized inline scripts in the test harness. No external requests or runtime exceptions observed in tested flows. This is not a comprehensive security assessment or penetration test.
- Cache-busting versions added to JS references and a release identifier added to the footer. The plain URL may still serve older cached HTML until GitHub Pages deploys/revalidates it.

## Still outside the scope of verification

Actual business outcomes, independent client usability studies, live APIs, durable approvals and actual ad publishing remain unimplemented or untested. The fictional client and synthetic order data remain clearly labelled. Hosted release verification requires a successful GitHub push and Pages deployment.
