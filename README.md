# Python for Biologists — a 5-day introduction

For biologists with little or no programming experience. By Friday you will be able to take a table of data from your own work, analyse it in a Jupyter notebook inside your own conda environment, make publication-quality figures, and turn the useful parts into a re-runnable script.

**Before Day 1:** follow `setup/pre_course_instructions.md`.

## The week

| Day | Theme | Notebooks |
|---|---|---|
| 1 | Foundations: programming, the command line, environments, Jupyter | `1.1` – `1.5` |
| 2 | Core Python with sequences and files | `2.1` – `2.6` |
| 3 | Dictionaries, functions, scripts | `3.1` – `3.6` |
| 4 | Data analysis (numpy, pandas) and plotting (matplotlib, seaborn, plotnine) | `4.1` – `4.5` |
| 5 | Coding with AI assistants; capstone on your own data | `5.1` – `5.3` |

## Folder layout

```
pycourse/
├── README.md               this file
├── setup/                  installation instructions, environment.yml, check_setup.py
├── notebooks/              the course notebooks — work in these
├── solutions/              worked solutions (try the exercises first!) + solution scripts
├── data/                   all datasets (treat as read-only)
├── scripts/                your own .py scripts go here (Day 3)
├── results/                everything your code produces
├── capstone_template/      a project skeleton to copy for your own data (Day 5)
├── handouts/               cheat sheets and the LLM prompt card
├── quizzes/                morning recap quizzes
└── instructor/             instructor guide and the script that generates the datasets
```

## Getting started each day

```
conda activate pybio
cd path/to/pycourse
jupyter lab
```

Then open the day's notebook from the `notebooks/` folder.

## Licence and data

The teaching datasets in `data/` (plate reader, qPCR, differential expression, reads, cell measurements) are simulated and free to reuse.
