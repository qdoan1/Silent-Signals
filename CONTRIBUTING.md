# Contributing to Silent Signals

Two lanes, one repo. These conventions keep the shared ground truth coherent.

## Branches

- `main` is always runnable.
- Work on short-lived branches: `ml/<topic>`, `biostat/<topic>`, `joint/<topic>`.

## Pull requests

- Open a PR for anything touching a **shared artifact** — the data dictionary
  (`dictionary/data_dictionary.md`), the cleaned dataset, or the joint report.
- The other student reviews shared-artifact PRs before merge.
- Lane-internal work (a notebook in `ml/`, a script in `biostat/`) can be lighter-weight,
  but still commit through a branch + PR when practical.

## Data

- **Never commit raw data.** Download it locally (see [`data/README.md`](data/README.md)).
- Only the small cleaned `diabetes_clean.parquet` and the code that regenerates it are
  committed.

## Commits & milestones

- Write descriptive commit messages.
- Tag milestone commits: `git tag milestone-1`, `milestone-2`, `milestone-3`, `final`.

## Weekly rhythm

Follow the Mon/Wed/Fri cadence in [`docs/COLLABORATION.md`](docs/COLLABORATION.md), and add
a dated entry to the living log in `README.md` at each Friday sync.
