# DS701 Final Project: Yelp Reviews

Team project for DS701 (BU, Fall 2026) on the Yelp reviews dataset (`review.json`, 10,000 reviews).

**Team:** Jerry Joseph, Hyunseo Nam, Spencer Klue

## Questions

The project questions and the causal design are in [QUESTIONS.md](QUESTIONS.md).

## Dataset documentation

The dataset reference is in [docs/DATASET.md](docs/DATASET.md).

## Git workflow

The team's git procedure is in [docs/GIT_WORKFLOW.md](docs/GIT_WORKFLOW.md).

## Setup

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The environment was built with Python 3.12.3. Package versions are pinned in `requirements.txt` so that every team member and the course staff run the same versions.

The data downloads on the first call to `download_data()` into `data/`. The `data/` folder is excluded from git.

## How to run

`notebooks/main.ipynb` is the final notebook. It runs from the command line with:

```
jupyter nbconvert --to notebook --execute notebooks/main.ipynb --output main_executed.ipynb --ExecutePreprocessor.kernel_name=python3
```

Alternatively, open the notebook, select the `.venv` kernel, choose Restart Kernel, then Run All.

The random seed is fixed: `SEED = 42`, defined in `src/data.py`.

## Directory structure

```
.gitignore                files excluded from git
README.md                 project overview
QUESTIONS.md              project questions and causal design
CONTRIBUTIONS.md          who did what
requirements.txt          pinned Python dependencies
src/__init__.py           marks src as a Python package
src/data.py               shared data loader and SEED
notebooks/main.ipynb      final combined notebook
notebooks/template.ipynb  starting point for working notebooks
notebooks/eda/            exploratory notebooks
notebooks/modeling/       analysis notebooks, one or more per question
data/                     downloaded data (not in git)
figures/                  causal diagram and report figures
report/                   final report PDF
docs/DATASET.md           dataset reference
docs/GIT_WORKFLOW.md      git workflow
```

## Key dates

- Wed Nov 11: project assigned.
- Thu Nov 19, 9:00 am: checkpoint 1 oral. `QUESTIONS.md` is pushed before it.
- Mon Nov 30: finish date advised by the brief.
- Wed Dec 2, 11:59 pm: final deliverables due.
- Thu Dec 3 or Fri Dec 4: final orals, by appointment.

Instructor access: `trgardos`, `Farid-Karimli`.
