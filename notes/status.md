# Status — snapshot

Rewritten (not appended) at every `close`. History is in `journal.md`.

- **Updated:** 2026-12-01 (close of session 8)
- **Current milestone:** M8 — README and `package.py` done; report drafted (`../../report/main.tex`), waiting for the user's review.
- **Remote:** `origin` = https://github.com/NiccoBene00/rt-scheduler (private), branch `main`
- **Tests:** 134 passed (16 parsing, 18 analysis, 14 feasibility, 8 simulator, 13 schedulability, 9 partitioner, 16 cli, 40 custom)

## Done

- M0–M7: see `journal.md` (scaffold, analysis, schedulers, feasibility
  intervals, simulator, decision order, partitioner, custom task sets,
  `run_all.py`, Gantt bonus).
- M8 (part): `README.md` (user guide, examples checked against real runs);
  `scripts/package.py` (include list + report PDF, `create_system = 3` so
  `./project` stays executable), tested with a placeholder PDF: 45 files,
  tests (133 + 1 skipped: no course samples) and `--check` 39/39 pass from
  the unzipped copy. Pushed (`235f6af`).
- Report draft `../../report/main.tex` (outside the repo, user's choice),
  figures in `../../report/figures/` (`system47-rm.png`, `two-active-dm.png`
  used; `system47-edf.png` spare). Compiles to 5 pages (description on pages
  1–2); last build only in the scratchpad, no `main.pdf` in `report/` yet.

## Code state

| Module | State |
|---|---|
| exit_codes, model, taskset_io | done |
| cli | done |
| analysis, schedulers, feasibility | done |
| simulator, schedulability, partitioner | done |
| visualization | done |
| scripts/run_all.py | done |
| scripts/package.py | done |
| README.md | done |
| report (`../../report/main.tex`) | draft, user to review |

## Next step

1. User reviews the report draft; apply the corrections. Open items in it:
   student ID on the `\author` line (`% TODO`); two overfull lines of
   0.5 and 2 pt (invisible).
2. Compile the final PDF into `../../report/main.pdf`:
   from `../../report/`, `latexmk -pdf -interaction=nonstopmode
   -halt-on-error -outdir=<scratchpad>/build main.tex`, then copy
   `main.pdf` there (only the PDF, no build files), with the user's OK.
3. `python scripts/package.py` → `../../rt-scheduler.zip`; unzip into the
   scratchpad, run `./project`, pytest and `run_all.py --check` there.
4. Final check against the statement (sections 3–8), tick M8, upload on
   the UV before 8 Dec 23:59 (user).

## Open questions / blockers

- TA: exit 2 for RM/DM on asynchronous arbitrary sets? (The report
  presents it as our choice with the reason.)
- Plan target: M8 by 5 Dec.
- Vault: `CLAUDE.md` at the vault root still lists `report/main.tex` (in
  the repo) as ingested at milestones; the path is now
  `project/report/main.tex`. Fix in a vault-root session.
- Network: GitHub's EU servers are sometimes unreachable from home; retry
  or push from another network.
