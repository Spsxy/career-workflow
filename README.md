# Career Workflow

A shareable job-search skill for Codex and Claude that turns your career documents and preferences into an organized, evidence-based application workflow. It guides onboarding, researches current openings, scores matches against confirmed experience, tracks opportunities and prepares tailored resumes, cover letters and application answers.

Use it to build a review queue, understand why each role fits and prepare approved applications with the browser tools available in your assistant. A private local dashboard keeps job details, scores, contacts, documents and application status together. You choose your preferences, workspace appearance and document storage; only confirmed career facts support your applications, and final submission stays in your hands.

## Install

Extract `career-workflow.skill.zip`. Keep the `career-workflow` folder intact. Python 3.10+ is required for the included installer and CRM; the instructions can still be used with host file tools if Python is unavailable.

From the extracted folder:

```text
python career-workflow/scripts/install.py --host codex
python career-workflow/scripts/install.py --host claude
```

Install either or both. Defaults:

- Codex: `~/.agents/skills/career-workflow/`
- Claude Code: `~/.claude/skills/career-workflow/`

For one project, add `--project PATH_TO_EXISTING_PROJECT`. For a legacy Codex installation use `--dest PATH_TO_YOUR/.codex/skills/career-workflow`. The installer never overwrites an existing destination. For upgrades, back up and review the existing skill, then choose a new destination or replace it manually; keep private workspaces outside the installation.

Reload/start the host. In Codex invoke `$career-workflow`; in Claude Code invoke `/career-workflow`. Claude's web/Cowork custom skill upload may accept the ZIP where that feature is available; local machine access remains host-dependent. See the [host notes](career-workflow/references/hosts.md).

## First request

Attach your resume, optional cover letter and career facts/achievements. For example:

> Use career-workflow to set up my private job-search workspace. Read these documents as career evidence, ask up to five material questions about my job preferences and requirements, confirm my facts, and propose credible target titles. Ask me where to store the workspace and application documents. Help me choose a name and industry-appropriate colors. Then research a current review queue, score only from confirmed evidence, and load qualifying jobs into the CRM. Do not submit applications.

No resume? The skill interviews you and drafts one using confirmed answers. It does not invent dates, education, qualifications or accomplishments.

For a later run:

> Resume my existing private workspace at [path]. Search my approved title variations for openings from the last seven days, deduplicate and score up to 100 results in batches of 50. Prepare my review queue and draft packets only for the top ten eligible matches scoring at least 75. Log access problems and unresolved requirements. Leave approval and final submission to me.

## What it includes

- Multiple PDF/DOCX/TXT/MD source imports, source-linked confirmed facts and a versioned `Career Facts.md`. PDF parsing uses an optional available `pypdf` or host tools; scanned files need OCR/visual review.
- Preference-based title planning and research instructions for LinkedIn, Indeed, Glassdoor, Wellfound and official careers pages. Active/date verification, duplicates and excluded/inaccessible results are explicitly tracked.
- The 100-point rubric: required skills 30, responsibilities 20, seniority 15, measurable accomplishments 10, industry 10, logistics 10, preferred qualifications 5. Exact requirement quotes and source fact IDs accompany scores. Missing mandatory qualifications block applications; unknown ones remain held.
- Private SQLite CRM, audit history, CSV/JSON/Markdown exports and a responsive local dashboard with filters, evidence, contacts, packet downloads and status tracking. Default pipeline floor 65; configurable by the user. No invented recruiter or hiring-manager contacts.
- Document workflow using the host's templates/renderers. Files use `Company/Position/First_Last_Resume.pdf` and `First_Last_Cover_Letter.pdf`, with versions preserved. Storage is user-selected.
- Exact-packet approval records, separate employer-specific preparation authorization, content hashes and invalidation after changes. Browser preparation uses the host's available tools and leaves final submission to the human.

The assistant performs semantic scoring, research, document creation and browser actions. The helper validates records, stores them and enforces workflow gates. It cannot independently establish that a requirement was satisfied or that an agent actually visited a page. It does not supply a browser, API key, model subscription, guaranteed board access, autonomous scheduler or application-submission engine.

## Open the CRM

The assistant initializes a private workspace using [the CLI contract](career-workflow/references/data-contract.md). From the installed skill folder:

```text
python scripts/workspace.py --workspace PRIVATE_FOLDER serve
```

Open the exact private loopback URL printed by the runner. It works while the process is running; Ctrl+C stops it. Token-protected status updates are limited to review/rejected/interview. No approval, employer upload or submission endpoints are exposed. The helper records Applied only from actual receipt or user confirmation.

Keep the workspace outside repositories/releases. Local files are plaintext, so use private protected storage. No cloud upload is needed for the helper; documents sent to a connected assistant follow that host's data settings. Cloud-hosted assistants cannot automatically access another machine's localhost or browser.

## Verified and unverified

See [verification report](VERIFICATION.md). Synthetic tests cover helper behavior and an isolated local dashboard; they never contact live employer forms. A successful install does not establish live browser capability, Claude/Codex session discovery or permission to upload applicant data. Those require a user-authorized host check.

## Build and test

The source ZIP includes tests and the explicit release builder. From its root:

```text
python -m unittest discover -s tests -v
python build_release.py
```

The optional UI fixture uses Node.js and Playwright with an installed Chromium. Set `PYTHON` to your Python executable, optionally `PLAYWRIGHT_MODULE_PATH` and `CHROMIUM_EXECUTABLE`, then run `node tests/ui-test.mjs`. It creates a temporary fictional workspace, uses an isolated browser profile and restricts requests to loopback. It never controls a personal Chrome profile.

MIT licensed. Share the release ZIP, not a user's private workspace.
