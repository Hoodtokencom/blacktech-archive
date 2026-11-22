# Project History Report — Week of 2026-11-15 (November MTD)

Generated: 2026-11-15 11:01 CST (weekly 900-History_Geography / Project Historian agent)

## Sources checked
| Source | Result |
|---|---|
| `blacktech_brain/900-History_Geography/` | 4 files: `INDEX.md`, `2026-10_…`, `2026-11_…` (Nov 1), `2026-11-08_…` (last week). **No project archive added this week.** Still no `closeout` / `project_archive` folder anywhere in the brain. |
| `field_tracker.db` → `projects` | Table present (`id,name,type,status,updated_at,notes`), **0 rows**. File 8 KB, mtime **2026-07-03 06:01** → **19.3 weeks with no writer.** Zero rows have ever existed. |
| `data/blacktech_core.db` → `jobs` | 32 rows, status mix unchanged: `lead` 23 ($0), `invoiced` 7 ($248,591.51), `estimate` 2 ($97,012.52). **`complete`/`closed` in last 30 days: 0.** No job has an `end_date` in November. |
| `data/blacktech_core.db` → `invoices` | Billed all-time **$605,598.16** / collected **$29,875.00 (4.9%)**. Two records touched since Nov 1, both on **2026-11-09**: `1348` ($199,777.60, `invoiced`, $0 paid) and `1361-R3` (`partial`, total **cut $65,000 → $56,970**, $3,300 paid). |
| `data/blacktech_core.db` → `payments` | 4 rows, **$27,075.00**, span 2026-06-26 → **2026-07-05**. **133 days** since a payment was recorded. |
| `000-General/dewey_blockchain.json` | 13,386 blocks total (**+76 this week**). Nov 2026 MTD = **184** (MODIFY 112 / SYNC 39 / CREATE 32 / DELETE 1). **CLOSEOUT blocks this month: 0.** All-time CLOSEOUTs: **1** (block #799, 2026-06-28, `auto-closeout`, warranty `BSC-W-BSC-E-2026-RCC001_Simply_E&C.html`). |

## Findings
- **Projects completed in November MTD: 0 recorded** — sixth consecutive cycle (Jul→Nov). Not-instrumented zero, not a no-work zero.
- **Value realized this month: $0.** Open receivables **$471,245.54** (`invoiced` 16 @ $386,777.65 · `partial` 1 @ $53,670 remaining · `unpaid` 6 @ $27,980.00 · `sent` 1 @ $2,817.89). Unchanged in amount except the 1361 credit.
- **Lessons-learned notes added: 0.** Still zero `lesson*` / `retrospective` / `post-mortem` / `closeout` files in the entire `blacktech_brain/`.
- **Deltas vs the 2026-11-08 report:** jobs `MAX(updated_at)` moved 2026-09-14 → **2026-11-09** (job `BSC-JOB-1348-LONDON`, "London Town Home — All Weather Specialist", $187,000, status still `invoiced`); billed all-time fell $613,628.16 → **$605,598.16** driven entirely by the **$8,030 credit on invoice 1361-R3**; chain grew +76 blocks. **No status transition anywhere completed or closed a job.**
- Only "completed" project record in the system remains **pin #10 Robbins Community Center Redevelopment, $180,000, completed 2026-06-28** via the single `auto-closeout` — 4.6 months old, and the only completion the tracker has ever captured.
- Brain files touched since Nov 8 are sync machinery (`dewey_catalog/blockchain`, `dewey_trash_log`) plus archived DB `-wal`/`-shm` copies on Nov 9 — **no new project records.**

## Gap to close (unchanged, month 5)
1. `field_tracker.db.projects` has never been populated — no writer exists.
2. No closeout step at job completion. Fix path: `jobs.status` `invoiced → closed` → insert `projects` row (status, value, notes) → emit CLOSEOUT block → summary dropped in this folder.
3. The Nov 9 activity (the $8,030 re-price and a re-touch of the $200K London Town Home invoice) is delivery-side bookkeeping with no completion event — exactly the pattern this report keeps flagging: work moves, the record doesn't close, and $471K stays on the receivable side.
