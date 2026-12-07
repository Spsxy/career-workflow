# Research, scoring and reporting

## Inspection

Store all discovery URLs, canonical official application URL, employer/requisition ID, full description, exact original-date evidence, active evidence and check date. A public employer feed can be authoritative; save its original fields and read relevant descriptions. Downloading data is not inspecting every description.

Use available supported browsers/connectors for LinkedIn, Indeed, Glassdoor and Wellfound. Don't claim authenticated scraping, invent tools, bypass restrictions or use hidden application APIs. Log blocked details and continue independent sources. Search snippets identify leads, not verified jobs.

Deduplicate by canonical URL and company+requisition. Same company/title with different IDs may be a repost or another territory: compare description/location/dates before merging. Preserve source URLs, original scores, document approvals and application status. Carryovers are reinspections, not new jobs. Absence from an inaccessible feed isn't proof of expiry.

Default: last seven days in the user's time zone, including today. A 30-day fallback needs explicit permission and labels. Store displayed date/time zone and normalization. Unknown dates stay outside the date-validated ready queue. Updated/crawl/first-seen dates aren't publication dates. Annualize hourly salary only with employer-confirmed guaranteed hours and visible arithmetic. OTE, discretionary bonuses, tips and salary estimates aren't guaranteed base.

## Rubric

| Category | Maximum | Evidence |
|---|---:|---|
| requiredSkills | 30 | Verified mandatory skills |
| responsibilities | 20 | Verified duties and comparable scope |
| seniority | 15 | Actual years/level, not title similarity alone |
| accomplishments | 10 | Relevant measured outcomes; sales quota isn't a support quality metric |
| industry | 10 | Verified domain overlap; technology familiarity isn't healthcare experience |
| logistics | 10 | Location, work model, base, type and schedule against confirmed preferences |
| preferred | 5 | Explicitly preferred evidence actually held |

Each card: `points`, exact saved `requirement` excerpt, `factIds`, `explanation`, `type` (`required` for first six; `preferred` for the last). Logistics may use confirmed `preferenceKeys`. Zero points need a reason; positive points need an exact quote and evidence. This type identifies the bucket; separate qualification inventories preserve the posting's actual required/preferred wording. Don't use preferred wording as proof a mandatory requirement is met.

Use conservative partial credit and explain scope differences. Don't optimize to hit a band. Quote/ID validation is structural, not semantic proof. Four sales years don't necessarily establish four dedicated SDR years.

Inventory ALL mandatory qualifications in `requiredQualifications`: exact `quote`, status `met`/`unmet`/`unknown`, fact IDs when met and reason. Inventory preferences separately. Known mandatory failure is a hard stop. Uncertain equivalence, citizenship, compensation or schedules are held. Willingness clears a preference gap, not an experience gap. Role-specific travel acceptance doesn't generalize.

The helper derives eligibility from these inventories and uncertainties. It can't detect an omitted requirement: compare inventory against the full posting. Reinspect before drafting/form entry when necessary. Profile changes invalidate old scoring and approval.

## Batch and queue

At 50 records and each final partial batch report candidates screened, descriptions inspected, metadata-only exclusions and inaccessible records separately; duplicates removed; exclusions by reason; held/scored/imported/ready counts; source limitations, stale carryovers and date fallback. Never claim 100/500 listings reviewed unless actually inspected.

Ready queue: no hard stops or unresolved eligibility; descending score then newest original date. Include company/exact title, official URL, score/band, three sourced reasons, required/preferred gaps, date/check evidence, files, draft answers and exact approval action. Keep holds separate. Don't pad a top 15 with unsuitable jobs.
