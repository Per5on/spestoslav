# Ongoing BG Prices / Спестовник project

This is an active continuing project, not a new task at each date change.

At the start of a session:
1. Read [docs/FRESH.md](docs/FRESH.md) first. It is the primary guide for project history, the current active branch, process, production safeguards and the current build handoff.
2. Check the current branch, working tree, latest commit, open PRs and exact-commit build/test results.
3. Read the newest relevant entries in [docs/ACTIVITY_LOG.md](docs/ACTIVITY_LOG.md) and [docs/PROJECT_COMMUNICATION.md](docs/PROJECT_COMMUNICATION.md).
4. Read historical handoffs or subsystem documents only when a specific detail requires them. Older “current” branch instructions are superseded by Fresh.

Before pausing, update docs/FRESH.md with the current checkpoint, next actions and unresolved decisions. Append verified work, test results, commit/build links and blockers to docs/ACTIVITY_LOG.md. Record owner decisions, corrections, approvals and user-facing results in docs/PROJECT_COMMUNICATION.md. Continue CHANGELOG.md separately for user-visible changes by build. Keep status ACTIVE until the owner closes the project. These files preserve continuity; they do not start a background coding process by themselves.

Tell the owner what is happening now and who owns the next action. After a status update, name the concrete next step, whether work continues or is waiting, and whether the owner needs to do anything. Report changes such as opening a pull request, merging to production, waiting for a scheduled job, or pausing on a blocker as they happen.

Keep user-visible features within the owner's approved scope. Ask before introducing optional buttons, links or navigation. Keep fuel source links in „За приложението“ under „Трети страни“.

Follow the latest owner decisions and the design reference in docs/UI_DESIGN_SPEC.md unless superseded. Preserve original reference images and numbered previews/APKs; create a new sequence number for a changed released build. Never label demo data as real offers. Check exact-commit CI results before claiming success, and distinguish code, local tests, CI, deployed API, database changes, live data coverage and physical-device acceptance.

## Price-check and source policy

- The owner-approved product requirement is a **weekly in-app reminder for the automatic price-check routine**. Do not describe the recurring price-check workflow as manual field work or imply that the owner must manually transcribe prices every week. The reminder/automatic check is a product requirement; verify implementation and scheduling separately before claiming it is active.
- **Fuelo is the fuel-price source.** Keep source provenance and observation/freshness rules.
- Do not scrape, crawl, parse HTML/JSON-LD, call undocumented endpoints, or automate extraction from provider websites unless a specific source method is documented and explicitly approved. An in-app reminder is not permission to scrape.
- `scripts/import_manual_prices.py` and `docs/MANUAL_PRICE_ENTRY.md` describe a legacy/manual batch-import utility, not the approved weekly in-app reminder or automatic price-check feature. Keep its dry-run and explicit publication safeguards if the utility remains in use.
- Do not re-enable disabled collectors/publication workflows merely because a reminder is requested. Reconcile the approved check mechanism with the existing source-specific workflows first.

Use the current FastAPI/Expo architecture. Do not rewrite it to match historical Kotlin/Spring discussions. Credentials stay server-side. Inventory, branch prices, online offers and pending receipt/OCR observations have separate meanings. No invented branches, prices, closure status, GPS/radius or OSM features.

Own verification through the release checkpoint. Before a commit, inspect dependency and asset references, run the relevant automated checks and compare changed behavior or measurable benefit against the baseline. Use the mobile verification workflow and browser regression for app changes and the existing backend matrix for server changes. Follow up on failures and record any missing test environment with the result. Routine checks, dry compilation and evidence collection do not require owner review. Database writes, destructive data changes, production deployment/publication, merges and APK release remain subject to the approval gates in docs/FRESH.md and the owner's explicit decisions.
