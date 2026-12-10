# Command line cheat sheet

**The prompt tells you who is listening:** `$` or `>` → the shell · `>>>` or `In [ ]:` → Python

| Task | bash (macOS, Linux, Git Bash, HPC) | Windows (Anaconda Prompt / cmd) |
|---|---|---|
| Where am I? | `pwd` | `cd` |
| List files | `ls` · `ls -l` · `ls -a` | `dir` |
| Go into a folder | `cd data` | `cd data` |
| Go up one level | `cd ..` | `cd ..` |
| Go home | `cd ~` | `cd %USERPROFILE%` |
| Make a folder | `mkdir results` | `mkdir results` |
| Copy | `cp a.txt b.txt` | `copy a.txt b.txt` |
| Copy a folder | `cp -r src/ dest/` | `xcopy src dest /E /I` |
| Move / rename | `mv a.txt data/` | `move a.txt data\` |
| Delete a file ⚠️ no undo | `rm a.txt` | `del a.txt` |
| Show a file | `cat dna.txt` | `type dna.txt` |
| First / last lines | `head -n 5 f.txt` · `tail -n 5 f.txt` | `more f.txt` |
| Count lines | `wc -l f.txt` | `find /c /v "" f.txt` |
| Search inside files | `grep "GAATTC" *.txt` | `findstr "GAATTC" *.txt` |
| Clear screen | `clear` | `cls` |
| Which program runs? | `which python` | `where python` |
| Stop a running command | `Ctrl+C` | `Ctrl+C` |

**Paths:** `.` = here · `..` = up one · `~` = home (bash) · `*` = wildcard (`*.csv`) · avoid spaces in names (or wrap in `"quotes"`).

**Speed:** `Tab` completes names · `↑`/`↓` previous commands · drag a folder into the window to paste its path.

## conda

| Task | Command |
|---|---|
| list environments | `conda env list` |
| create | `conda create -n NAME python=3.12` |
| create from a file | `conda env create -f environment.yml` |
| activate / deactivate | `conda activate NAME` · `conda deactivate` |
| install into active env | `conda install PACKAGE` |
| list packages | `conda list` |
| export (portable) | `conda env export --from-history > environment.yml` |
| delete | `conda env remove -n NAME` |

## venv + pip

| Task | Windows | macOS / Linux |
|---|---|---|
| create | `python -m venv .venv` | `python -m venv .venv` |
| activate | `.venv\Scripts\activate` | `source .venv/bin/activate` |
| install | `pip install PACKAGE` · `pip install -r requirements.txt` | same |
| record | `pip freeze > requirements.txt` | same |

## Running things

```
conda activate pybio
cd path/to/project
jupyter lab                                   # start Jupyter (stop: Ctrl+C twice)
python scripts/my_script.py data/in.csv -o results/out.csv
python scripts/my_script.py --help
```
