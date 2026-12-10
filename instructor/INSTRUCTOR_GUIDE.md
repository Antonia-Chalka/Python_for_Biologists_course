# Instructor guide — Python for Biologists (5 days)

Audience: biologists with little or no programming experience. Daily hours 09:30–16:30. Ratio: 1 helper per ~10 participants.

## Daily rhythm

| Time | Block |
|---|---|
| 09:30–09:45 | Recap quiz (`quizzes/daily_recap_quizzes.md`), questions from the muddy-point cards |
| 09:45–11:00 | Session A |
| 11:00–11:15 | Break |
| 11:15–12:30 | Session B |
| 12:30–13:30 | Lunch |
| 13:30–14:45 | Session C |
| 14:45–15:00 | Break |
| 15:00–16:00 | Session D |
| 16:00–16:30 | Bring-it-together exercise; one-minute feedback card (one thing clear / one thing muddy) |

Teaching pattern per session: ~20–25 min live coding (type it, don't paste; make mistakes on purpose), then exercises. Sticky notes: green = done, pink = help. Release the day's `solutions/` notebooks at 16:30 (or keep them in the folder and trust people — the notebooks say "try first").

## Session map

| Day | Session | Notebook(s) | Key points | Common pitfalls |
|---|---|---|---|---|
| 1 | A | `1.1_what_is_programming` | Program = robot protocol. Tea-robot activity (15 min, no laptops). Show the two demo cells as motivation only. | Don't explain the demo code. |
| 1 | B | `1.2_command_line` | Prompt tells you who's listening. Paths relative to working directory. Tab completion. | Windows users in cmd vs Git Bash — keep the two-column cheat sheet visible. OneDrive paths with spaces. |
| 1 | C | `1.3_environments` | Environments = separate toolboxes. Never work in `base`. `environment.yml`. venv comparison. | `conda activate` not working in PowerShell → use Anaconda Prompt. Licensing: conda-forge only. |
| 1 | D | `1.4_jupyter_and_first_python` | Start Jupyter from the course folder with `pybio` active. Hidden state demo. Types, f-strings, reading errors. | Jupyter started from the home folder → can't find files. |
| 1 | 16:00 | `1.5_day1_challenge` | Lab calculations notebook; restart & run all. | |
| 2 | A | `2.1_strings` | Methods vs functions; immutability; 0-based, stop-excluded slicing; 1-based conversion; plan in comments. | Forgetting to store the result of `.upper()`. |
| 2 | B | `2.2_lists_and_loops` | Indentation = block. Accumulator pattern. Python Tutor demo. | Printing inside vs outside the loop; `"10" < "9"`. |
| 2 | C | `2.3_conditions` | `==` vs `=`, `or` pitfall, elif order. | `if x == "a" or "b"`. |
| 2 | D | `2.4_files` then `2.5_reading_errors_and_debugging` | `with open`, `../data/`, write needs `\n`. Tracebacks bottom-up; bug hunt. | Re-reading an exhausted file object. |
| 2 | 16:00 | `2.6_day2_challenge` | Clean reads → FASTA. | |
| 3 | A | `3.1_dictionaries` | Lookup not loop; counting pattern; Counter; list of dicts = table. | `split(",")` on names with commas. Taxonomy bonus needs `data/large/`. |
| 3 | B | `3.2_functions` | `return` vs `print` demo; scope; asserts; build toolkit. | Defining but never calling; mutable default args (mention only if asked). |
| 3 | C | `3.3_libraries_and_scripts` | Imports, docs, `ModuleNotFoundError` = environment. `seqtools.py` module; `__main__`. | Editing a module after import — restart kernel. |
| 3 | D | `3.4_command_line_arguments` (+ optional `3.5_regex_taster`) | `sys.argv` → `argparse`; `pathlib.glob`; binning exercise. Run scripts in the **terminal**, not only `%run`. | Running scripts from the wrong folder (paths). |
| 3 | 16:00 | `3.6_day3_challenge` | `gc_report.py` → `results/gc_report.csv` (fallback `data/gc_report_example.csv`). | |
| 4 | A | `4.1_numpy` | Vectorised maths, 2-D plate, axis, masks, nan; ΔΔCt. | `axis=0` vs `axis=1` — draw it. |
| 4 | B | `4.2_pandas` | Check `dtypes`; select/filter/query; groupby/agg; melt/pivot/merge; R ↔ pandas table. | `and` vs `&`; missing brackets around conditions; `SettingWithCopyWarning` → use `.copy()`. |
| 4 | C | `4.3_matplotlib_and_seaborn` | Figure/Axes; seaborn on tidy data; show the points (B7 outlier!); export 300 dpi / PDF. | Calling `plt.` vs `ax.` mixed up. |
| 4 | D | `4.4_plotnine` | Grammar of graphics; ggplot2 ↔ plotnine differences; choosing a library. | Unquoted column names; forgetting outer brackets. |
| 4 | 16:00 | `4.5_day4_challenge` | Full growth-curve analysis + 2-panel figure. Likely runs over: OK to finish on Day 5 morning for keen people. | |
| 5 | A | `5.1_coding_with_llms` | What LLMs are; data protection; 4 uses; prompt template; verification; buggy ΔΔCt script (2 bugs: calibrator from all samples, missing minus sign). | People pasting real data — remind at the start. |
| 5 | B–C | `5.2_capstone` + `capstone_template/` | Own data project with checklist. Helpers circulate; check people have a question written down by 11:45. | Data too big / too messy — steer to a subset. |
| 5 | D | — | 2-minute show-and-tell (volunteers). | |
| 5 | 16:00 | `5.3_where_next` | Learning paths, habits, follow-up. Feedback survey. | |

## Before the course

- [ ] Send `setup/pre_course_instructions.md` ≥ 1 week before; collect `check_setup.py` screenshots; chase missing ones 2 days before.
- [ ] Book a 09:00 fix slot on Day 1 for failed installs; have a Colab fallback ready (upload `notebooks/` + `data/` to a shared Drive folder).
- [ ] Test `conda env create -f setup/environment.yml` on Windows, macOS (Apple Silicon) and Linux.
- [ ] Print: `handouts/command_line_cheatsheet.md`, `handouts/python_cheatsheet.md` (double-sided), `handouts/llm_prompt_card.md` (Day 5).
- [ ] Copy the course folder to a USB stick (in case of Wi-Fi problems).
- [ ] Check ELM (or other approved LLM service) access for participants before Day 5.
- [ ] Set up the course channel (Teams/Slack) and book the one-month follow-up drop-in.
- [ ] Prepare sticky notes (green/pink) and feedback cards.

## Data

All files in `data/`. Original course files were kept; new teaching datasets are **simulated** (`instructor/make_data.py`, fixed seed — re-run it to regenerate). Large files for optional bonus exercises are in `data/large/` (not needed otherwise; ~110 MB).

| File | Used in | Notes |
|---|---|---|
| `dna.txt`, `input.txt`, `genomic_dna*.txt`, `exons.txt`, `data.csv`, `long_dna.txt`, `oligos.json`, `restriction_enzyme_data.txt` | Days 2–3 | From the original course |
| `names.txt`, `seq_counts.csv` | 3.1 | From the original course |
| `dna_files/*.dna` | 1.1 demo, 3.3, 3.4, 3.6 | From the original course |
| `large/child2parent.txt`, `large/id2name.txt`, `large/ce1.txt` | Bonus exercises (taxonomy LCA, C. elegans chr I) | From the original course |
| `reads.txt` | 2.6 | 200 reads, 14 bp adapter, ~10% with N |
| `growth_curves_plate.xlsx` / `.csv` | 1.1, 4.1–4.5 | 96-well OD600, 15-min reads, 16 h; 8 metadata rows; rows G–H blanks; B7 never inoculated |
| `plate_layout.csv` | 4.2–4.5 | Well → strain (WT, dRpoS, dOxyR, blank) and H2O2 (0, 0.5, 1, 2 mM) |
| `qpcr_ct.csv` | 4.1–4.3, 5.1 | 3 bio × 3 tech reps, GAPDH + 3 targets, 2 Undetermined + NTCs |
| `de_results.csv` | 4.2–4.4 | DESeq2-style table, 6 000 genes, heat-shock genes up |
| `counts_matrix.csv` | Capstone option | 40 genes × 6 samples |
| `cell_measurements.csv` | 4.2–4.4, 5.1, capstone | Per-cell morphology, 3 conditions × 4 images |
| `gc_report_example.csv` | 4.2 | Expected output of the Day 3 challenge |

## Mapping to the original materials (`IntroToPython/`)

| Original | New |
|---|---|
| 00 Introduction | 1.1, 1.4 |
| 01 Manipulating text | 1.4 (variables), 2.1 (all exercises kept) |
| 02 Working with files | 2.4 (all exercises kept; `with open`, relative paths added) |
| 03 Lists and loops | 2.2 (exercises kept; sliding window, alignment bonus) |
| 04 Conditions | 2.3 (data.csv exercise, pairwise, k-mer bonus; quality filter added) |
| 05 Python Libraries | 3.3 |
| 06 Writing functions | 3.2 (amino-acid and base-counter exercises kept; toolkit added) |
| 07 Dictionaries | 3.1 (names, translation, taxonomy bonus kept; Counter, JSON added) |
| 08 Regular expressions | 3.5 taster (gene names, digest); full notebook as self-study |
| 09 Working with the filesystem | 3.4, 3.6 (binning as an argparse script) |
| Seaborn and Pandas Demo (Pokemon) | 4.3/4.4 techniques re-done on biological data; Pokemon notebook optional practice |

## Testing the materials

All solution notebooks have been executed top to bottom without errors (Python 3.12-compatible code; tested with pandas 3, numpy 2, seaborn 0.13, plotnine 0.15). To re-test after edits:

```
conda activate pybio
cd solutions
jupyter nbconvert --to notebook --execute --inplace *.ipynb     # then discard the outputs
```
Teaching notebooks contain deliberate errors (cells tagged `raises-exception`) and exercise starters with bugs in 2.5 and 1.4 — those are expected to fail.
