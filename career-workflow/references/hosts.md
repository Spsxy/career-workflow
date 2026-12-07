# Host compatibility and installation

One portable Agent Skills folder, shared frontmatter. `agents/openai.yaml` is optional Codex metadata and may be ignored by Claude. No accounts, keys, model IDs, paid APIs or browser profiles are bundled.

## Codex

Install `career-workflow` under `~/.agents/skills/` for user-wide discovery or a project's `.agents/skills/`. Legacy hosts using `~/.codex/skills/` can use the installer's explicit destination option. Restart/refresh if needed. Invoke `$career-workflow` with your own career documents.

## Claude Code

Install under `~/.claude/skills/career-workflow/` or project `.claude/skills/career-workflow/`. Invoke `/career-workflow`. Browser and document abilities depend on enabled tools/connectors; this folder doesn't supply permissions.

## Claude web/Cowork

Where custom Skills/code execution are available, upload `career-workflow.skill.zip` in the account's Skills UI. Host settings/availability vary. Cloud containers can't reach another machine's localhost/browser/files merely because a skill is loaded. Use an authorized host tool, or export a research task and import inspected evidence. Download private state for continuity; never share that download with the skill release.

## Capability fallbacks

| Capability | Available | Unavailable |
|---|---|---|
| Python 3.10+ | Bundled extraction/validation/CRM | Maintain JSON/Markdown using host tools; disclose helper wasn't run |
| PDF reader | Host PDF tool or optional pypdf | Flag scans/unreadable pages; ask for OCR/text and continue other files |
| DOCX reader | Standard-library ZIP/XML extraction | Host document reader |
| Document renderer | Host document/template/PDF tools | Unrendered editable drafts, no fake PDFs |
| Search/browser | Supported host connections | Research handoff using research.md; no invented live results |
| Employer browser | Prepare authorized packet | Manual upload/fields; log blocker |
| Existing CRM connector | Documented APIs | Bundled private CRM; no direct unfamiliar DB mutation |

The local helper never calls an LLM or external site. `serve` uses loopback only. Don't silently install PDF/OCR packages or buy services. A model without tools can follow the instructions but can't conduct live research or operate websites by prompt alone.

Official references checked December 7, 2026:
- https://learn.chatgpt.com/docs/build-skills
- https://code.claude.com/docs/en/skills
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
