# Cedarline security learning | DataMind

Two offline analytics portfolio demos for **Cedarline Field Services, an entirely fictional company**, independently created by DataMind. All counts, cohorts, learning records, and dates are invented. The snapshot is fixed at 15 December 2025.

Download this folder and open [index.html](index.html) locally. Each demo is standalone and uses inline CSS, JavaScript, SVG charts, and data with system fonts. No server, account, installation, external resource, or network request is needed.

- [Enterprise Trends](enterprise-trends.html): monthly awareness rates with numerator/denominator context, volume, cohort diagnostics, and aggregate follow-up details. All-year rates use 11 closed months: 351 interactions and 1,425 reports over 2,412 finalized deliveries. December remains blank for outcomes; delivery coverage includes provisional volume. Annual volume counts employee-month opportunities, not distinct people. Withheld cohort numbers and actions are absent from the payload.
- [Personal Progress](personal-progress.html): Rowan's progress, learning history, and next steps. Only this one fictional learner's 12 rows reach the browser. Ten are complete, one is overdue, and two remain open. Filters control presentation; this is not authentication or row-level security.

![Enterprise Trends, fictional company](screenshots/enterprise-desktop.png)

![Personal Progress, one fictional learner](screenshots/personal-desktop.png)

## Verification

Run `python verify.py` from this folder using Python's standard library. It verifies the exact rendered HTML/screenshot hashes, one-learner payload, cohort suppression, denominators, and offline resource policy. `QA.json` records 46 actual Edge browser checks, 27 prior source/payload checks, zero attempted network requests, and zero browser errors. Desktop/mobile rendering and interactions were exercised; these two screenshots are actual report-only desktop captures.

No phishing messages, delivery functionality, training connection, or completion changes are included. No native Power BI source or authenticated access-control claim is part of this HTML example. The original HTML/SVG design and generated screenshots use no third-party image, font, or chart asset. Repository licensing applies.
