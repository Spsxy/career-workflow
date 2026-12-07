# Verification — 1.0.0

Date: December 7, 2026. All career records, jobs, approvals and answers in tests are fictional. No live application was sent, and no personal CRM/browser profile was accessed for testing.

## Helper tests

`python -m unittest discover -s tests -v`: 16 tests cover:

- Source exact quotes, confirmed fact IDs and verified preference references.
- Separate required/preferred qualification inventories and bounded seven-category scores.
- Unknown mandatory qualifications held; unmet ones blocked even with a high score.
- Duplicate tracking URLs, company/requisition IDs and previously excluded records.
- Current-day evidence, original-date windows (today plus six preceding days), expiry and metadata-only records.
- Multiple document imports, split DOCX text runs, readable-file preservation after another import fails.
- Every draft answer needs source evidence; packet paths and filename conventions.
- Current-file hashes, changed-file detection, separate named-employer authorization and no submission state.
- Approval invalidation after profile/reinspection changes; preservation of applied-job receipt history.
- CSV formula neutralization, unsafe URL rejection and private-workspace boundaries.
- Loopback token authentication, cross-origin rejection, constrained status changes, file-path restriction and absence of a submission endpoint.
- Installer copies its explicit allowlist and refuses an existing destination.

The initial sandbox blocked localhost client sockets. The same synthetic suite was rerun with permission for loopback testing. No employer/network application call is part of the test suite.

## Dashboard fixture

`node tests/ui-test.mjs`: isolated headless Chromium, new temporary browser context and fictional private workspace. Requests restricted to localhost. Verified desktop/mobile rendering, filtering, evidence/source display, registered-file download, tracker-status persistence, token refresh and text-only handling of a deliberately malicious imported string. No page JavaScript errors were observed. Desktop/mobile screenshots were inspected locally; they are not bundled in the skill ZIP.

## Packaging and skill metadata

The official skill-creator `quick_validate.py` validates the skill frontmatter. Its PyYAML dependency is installed only in an excluded local validation folder; it is not a runtime requirement or part of the release.

The release builder validates relative documentation links, rejects concrete email addresses/machine user paths and packages an explicit file allowlist. A separate release-content check covers known private author identifiers. Both ZIPs carry a SHA-256 manifest. Neither includes personal documents, SQLite data, test workspaces, browser binaries/profiles, caches or build-tool dependencies.

## Limits of verification

- No live Codex/Claude discovery session or Claude web skill upload was performed. Installation layout follows official host documentation, and the installer was tested using an isolated destination.
- No live job-board scraping or employer-form preparation was tested. Search/browser/upload availability, login and site access depend on each host/user environment.
- PDF parsing is conditional on host tools or optional pypdf; it was not exercised by the standard-library fixture suite. Scans need OCR and visual review.
- No PDF/DOCX generation/rendering engine is bundled. The skill delegates document creation and visual inspection to available host tools.
- Structural validation is not semantic proof of qualification, proof of human identity or proof that an agent opened a page. The assistant must inspect evidence and record genuine user consent.
- The helper's dashboard is a local companion, not the previous desktop app or an autonomous hosted service. It never submits applications.
