# Private workspace and CLI contract

Python 3.10+ is required for the helper. PDF extraction additionally needs an available `pypdf` installation, or use the host's PDF tools. DOCX/TXT/MD use the standard library. The helper does not call an LLM, search the web, render documents or drive a browser. Those steps use the assistant's actual tools.

## Start and sources

Run from the installed skill directory. Replace every example path with a private user-chosen location. Quote paths with spaces. All commands accept `--workspace PATH` **before** the subcommand.

```text
python scripts/workspace.py --workspace PRIVATE_FOLDER init
python scripts/workspace.py --workspace PRIVATE_FOLDER extract --role resume RESUME.pdf RESUME.docx
python scripts/workspace.py --workspace PRIVATE_FOLDER extract --role career-facts FACTS.md
python scripts/workspace.py --workspace PRIVATE_FOLDER answer --input answer.json
python scripts/workspace.py --workspace PRIVATE_FOLDER profile --input profile.json
python scripts/workspace.py --workspace PRIVATE_FOLDER serve
```

`answer.json`: `{"text":"The user's exact answer", "userMessage":"Actual message reference"}`. Import one role group per call. Source IDs are returned; do not guess them. Read the extracted text and any warnings. Save originals separately, retain page/section locators, and confirm material claims. Scanned PDFs need host OCR and visual review. Imported cover letters are claims, not independent evidence.

`profile.json` fields:

```json
{
  "name": "User Confirmed Name",
  "confirmedBy": "Actual onboarding confirmation reference",
  "documentRoot": "ABSOLUTE_PRIVATE_DOCUMENT_FOLDER",
  "branding": {"name": "User-chosen workspace name", "accent": "#c2410c"},
  "searchWindowDays": 7,
  "crmThreshold": 65,
  "preferences": {
    "location": "User-confirmed geography",
    "workModels": ["remote"],
    "salaryMinimum": 40000,
    "currency": "USD",
    "employmentTypes": ["full-time"]
  },
  "confirmedPreferenceKeys": ["location", "workModels", "salaryMinimum", "currency", "employmentTypes"],
  "facts": [{
    "id": "F1", "text": "A confirmed factual claim", "confirmed": true,
    "sourceId": "RETURNED_SOURCE_ID", "quote": "Exact substring of source text",
    "locator": "Page or section", "confirmation": "Actual user confirmation reference"
  }]
}
```

Add preference keys for titles, exclusions, hours, authorization, travel, dates and other answers. Omit unconfirmed keys from `confirmedPreferenceKeys`; optional fields never establish eligibility. For 30-day fallback, set `searchWindowDays:30` and record `windowPermission`. Save supported title variations in a profile `titlePlan` with fact IDs and rationale. Profile changes hold unapplied jobs and invalidate packet approvals; regrade before proceeding.

## Research import

```text
python scripts/workspace.py --workspace PRIVATE_FOLDER review --input reviews.json --today YYYY-MM-DD
```

`reviews.json` is an array of up to 100 records, normally one 50-listing batch. `--today` is the actual current date in the user's timezone. Each record contains:

- `company`, exact `title`, `url` (prefer official HTTPS), `source`, `sourceUrls`, optional `requisition`.
- `inspection`: `full`, `metadata` or `inaccessible`; `description`: saved complete text for a full inspection.
- `active`: true/false/null; `activeEvidence`: observed page state, URL and time. Only claim `full` if opened and inspected.
- `posted`: original date YYYY-MM-DD or null; `dateEvidence`: exact observed date text, URL, time and how relative dates were resolved. `checkDate`: YYYY-MM-DD.
- `location`, salary/currency/base-versus-OTE detail, employment type, travel and all confirmed restrictions. Store exact quoted evidence in `logisticsEvidence` or the qualification inventory.
- `hardStops`, `uncertainties`: arrays of explicit reasons. Unknown salary, jurisdiction or mandatory qualifications remain held; inspect and inventory all non-negotiables rather than trusting an omitted field.
- `requiredQualifications`, `preferredQualifications`: separate complete arrays of `{quote,status,factIds,preferenceKeys,reason}`. Status is `met`, `unmet` or `unknown`. Each quote occurs exactly in `description`. Met needs confirmed evidence. Qualification preference keys must actually describe logistics, never technical skills.
- `scorecards`: object with all seven keys below. Omit entirely for inaccessible/metadata-only records; never fabricate a score.
- `reasonsToApply`: three evidence-backed strings; `nextAction`, `notes`, `contacts` optional. Contact records need a public source URL, checked time and relationship/role. Do not invent a hiring manager or infer private email addresses.

Each scorecard: `{points,type,requirement,factIds,preferenceKeys,explanation}`. `requirement` is an exact description substring. Every positive score needs known fact IDs; only logistics may use confirmed preference keys. `type` is `preferred` for the preferred category, otherwise `required` (a scoring bucket label, not permission to treat contextual role descriptions as mandatory qualifications).

| Key | Maximum |
|---|---:|
| requiredSkills | 30 |
| responsibilities | 20 |
| seniority | 15 |
| accomplishments | 10 |
| industry | 10 |
| logistics | 10 |
| preferred | 5 |

The helper checks structure, exact quotes, IDs, points, dates and gates. It cannot prove that a claim semantically satisfies a requirement, identify omitted requirements, verify a live URL or establish that the agent actually read it. The assistant must do those checks honestly and document uncertainty.

All reviewed records remain in the audit. Below-threshold and hard-stop records stay out of the main pipeline. Qualified-but-unresolved records can appear held in the CRM, but cannot produce authorized packets. Canonical URL or company+requisition duplicates are logged. Possible duplicates with different board IDs require manual comparison. Use `--replace` only for deliberate reinspection; old evidence/history is retained, approvals invalidated, and applied records preserved.

## Packets and human consent

Use the host's document tools to create and visually inspect files first. Preserve differing previous files under `Company/Position/Versions/<version>/`; filenames inside version directories stay consistent. No applicant-document generation or overwrite is done by this helper.

`packet.json`:
```json
{
  "jobId": "RETURNED_JOB_ID",
  "files": [{"kind":"resume", "path":"ABSOLUTE/Company/Position/First_Last_Resume.pdf"},
            {"kind":"coverLetter", "path":"ABSOLUTE/Company/Position/First_Last_Cover_Letter.pdf"}],
  "answers": [{"question":"Exact question", "answer":"Confirmed answer", "factIds":["F1"]}],
  "factIds": ["F1"],
  "layoutReview": "Actual renderer and page inspection notes"
}
```

For an explicitly selected 65–74 stretch role add `stretchSelection` containing the real selection reference and reason. A packet registration returns its ID and hash. Current-day reinspection is required before registration, approval, authorization and browser progress. Use `review --replace` on another day, then register/review a fresh packet. Identical bytes never bypass a changed job/profile review.

```text
python scripts/workspace.py --workspace PRIVATE_FOLDER packet --input packet.json --today YYYY-MM-DD
python scripts/workspace.py --workspace PRIVATE_FOLDER approve --packet ID --hash HASH --user-message "ACTUAL EXACT-PACKET APPROVAL" --today YYYY-MM-DD
python scripts/workspace.py --workspace PRIVATE_FOLDER authorize --packet ID --hash HASH --job-url HTTPS_URL --user-message "ACTUAL PER-JOB AUTHORIZATION" --today YYYY-MM-DD
python scripts/workspace.py --workspace PRIVATE_FOLDER progress --packet ID --state ready_for_user_submit --evidence "Observed final review state; no submission" --today YYYY-MM-DD
```

These commands record human messages, not permission for the assistant to approve itself. Approval and employer-specific preparation authorization are separate records; a single explicit human message can provide both. Registration does not verify every generated sentence—review facts and layout before seeking approval. The helper never automates submission. Legal attestations and unclear personal choices remain for the human.

After actual receipt/user confirmation only:
```text
python scripts/workspace.py --workspace PRIVATE_FOLDER status --job ID --state applied --actor user-confirmation --applied-date YYYY-MM-DD --evidence "Actual user report of submission"
python scripts/workspace.py --workspace PRIVATE_FOLDER export
```

Exports: `tracker.csv`, `tracker.json`, `Morning Queue.md`. The CSV includes the original tracker fields plus eligibility, contacts and next action. Source/score evidence is in JSON/dashboard; histories are in SQLite. Exported reports preserve differing older versions under History. The morning export lists all CRM jobs; prioritize eligible, unapplied jobs, and label holds/applied history separately in the assistant's narrative.

`serve` prints a private loopback URL containing a random token. Open that exact URL locally. The dashboard searches/filters, exposes evidence/contacts, downloads registered files and updates review/rejected/interview status. It cannot approve, upload, mark Applied or submit. Stop with Ctrl+C. Don't expose the port publicly or send the token to an employer. All local workspace files are plaintext: use a private OS account and protected storage. No cloud synchronization, encryption, login or autonomous background runner is included.
