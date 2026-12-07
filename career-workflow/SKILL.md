---
name: career-workflow
description: Onboard a job seeker from career documents, research and score live openings, maintain a private local CRM, and prepare approved application packets in an available browser. Use for a job-search review queue or an end-to-end job-search workflow; not employer-side applicant screening.
license: MIT
metadata:
  version: 1.0.0
---

# Career Workflow

Run the requested phase using the current user's evidence and preferences. Resume an existing private workspace when available. A skill supplies a workflow, not an LLM account, browser connection, site permission or proof an application succeeded.

## Start or resume

1. Identify available file, search, browser and document tools. Use supported host APIs; do not assume Codex tools exist in Claude or vice versa. Read [host setup](references/hosts.md) for installation and capability fallbacks.
2. Locate the user's private workspace, or ask where to store it. Keep it outside this skill, source repositories and shared downloads. Use Python 3.10+ and `scripts/workspace.py` for the bundled CRM, or a user-selected connector with equivalent evidence/history. Do not directly mutate an unfamiliar application's database.
3. Read [onboarding](references/onboarding.md) for first setup or changed preferences. Accept multiple resumes, cover letters and facts files. Save extracted claims separately from confirmed facts in `Career Facts.md`. Never inherit the skill author's identity, career facts, salary or exclusions.
4. Ask up to five concise material questions at a time; reuse answers already supplied. No resume: interview the user and draft one from confirmed answers. Resolve name, colors and document storage with the user rather than assigning a fixed product name.

## Research and grade

Read [research and scoring](references/research.md) first. Use an approved title plan, including variations; for a new plan recommend 20 credible titles grouped strong/adjacent/stretch and a top five, each with factual support and gaps. Keep market ATS keywords separate from verified user skills.

Search requested sources, normally LinkedIn, Indeed, Glassdoor, Wellfound and official careers pages. Default to the latest seven calendar days in the user's time zone. Extend only with explicit permission, labeling carryovers/reposts. Work in batches of 50 up to the agreed ceiling (normally 100); partial batches are valid. Do not pad a queue with ineligible jobs or claim the market exhausted without evidence.

Inspect individual listings, prefer official application links, save full descriptions, verify original post dates and active status, and deduplicate before scoring. Distinguish snippets, metadata-only exclusions, inspected descriptions, inaccessible pages and carryovers. Crawl/updated/first-seen dates are not original publication dates. Respect access restrictions; log blocks and continue independent work.

Apply the 30/20/15/10/10/10/5 rubric. Every positive score needs an exact saved requirement quote, confirmed fact IDs or applicable confirmed preference keys, and a reason. Inventory every required qualification separately from preferred ones. Missing evidence receives no points. Known mandatory mismatches are hard stops; unknown eligibility stays held even at a high score.

Record every reviewed disposition. Only records meeting the user's CRM threshold (65 by default) without hard stops enter the main pipeline; holds remain visible but not application-ready. Sort hard stops last, then descending score and posting date. Bands: 85+ priority; 75–84 human review; 65–74 stretch with a strong reason; below 65 skip. Preserve previous scores, applications and approval history.

## Queue and documents

Read [application preparation](references/applications.md). Draft packets only for the top ten eligible 75+ matches unless the user explicitly selects a lower-scoring stretch role. Keep its score and exception reason unchanged.

Use available document/template skills or the user's supplied template; don't require a template installed only on the author's machine. Preserve structure/styles, render every final PDF/DOCX page and inspect layout. Without a renderer, deliver editable text explicitly labeled unrendered rather than claiming verified PDFs.

Save `First_Last_Resume.pdf` and `First_Last_Cover_Letter.pdf` (editable companions when available) under the chosen `Company/Position/` directories. Sanitize path components and preserve differing files in `Versions/`. Keep provenance, answer drafts and exact file hashes together. A cover letter's assertions don't corroborate resume claims independently.

The queue includes company/title, official link, score/band, three supported reasons, missing/uncertain requirements, exact file links, answer drafts, original/check dates and the action awaiting approval. Report batch exclusions and access limits. Generation is not approval; an Apply click is not submission.

## Browser preparation and approvals

Before entering applicant data or uploading, obtain approval of the **exact current files and answers** plus separate authorization for each named employer. Both may be in one explicit user message. Ask only for missing facts, new choices or changed scope; don't repeat valid approval requests. Bind approval to file hashes, profile revision, job identity and answers. Changes invalidate it.

Use confirmed facts in forms. Reinspect after upload: parsers can change location, contact details and current employer. Correct those changes; preserve the user's own sensitive answers. Use decline options when requested; never infer demographics, disability, veteran or pronoun answers. Ask about required unanswered privacy choices.

**Default and bundled-runner boundary: stop at final review; the human clicks Submit.** Research, top-result selection and document approval don't authorize submission. Never accept new legal attestations, create credentials, defeat CAPTCHAs or submit through hidden APIs. Follow host permissions if the user explicitly changes the boundary; the bundled helper has no submission command and never simulates receipt.

Record `prepared`, `blocked` or `ready_for_user_submit` from observed state. Mark Applied only after observing employer receipt or receiving explicit user submission confirmation, recording the evidence/time. Unknown outcome: don't retry blindly or mark Applied. Use the host's handoff mechanism for a live blocked page.

## Bundled CRM

Read [data and CLI contract](references/data-contract.md) when using the helper. It provides local extraction, evidence validation, deduplication, private history, packet integrity/approval gates, exports and an interactive local dashboard. It does not browse, score semantically, generate PDF/DOCX, call an LLM or submit applications. The host assistant performs those tasks with actual tools and the user.

Commands require an explicit private `--workspace`. Start with `python scripts/workspace.py --help`. `serve` binds only to loopback, offers read-only job data and token-protected status updates, and has no approval, upload or submission endpoint. Use `approve`/`authorize` only to record consent actually received; script flags cannot prove human identity.

Don't schedule searches, buy services, publish repositories, contact recruiters or send messages unless asked. Share only the release allowlist, never the private workspace, applicant files, personal templates or browser profiles.
