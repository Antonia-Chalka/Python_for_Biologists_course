# Python for Biologists — before the course

Welcome! Please complete these steps **at least two days before the course** and send the screenshot from Step 6 to the organiser. It takes about 20–30 minutes, mostly waiting for downloads.

If anything goes wrong, don't worry — there is a 15‑minute fix slot at **09:00 on Day 1**. Just send us the error message.

---

## Step 1 — Install Miniconda

Miniconda is a small installer for **conda**, a tool that installs Python and scientific packages into separate, tidy "environments".

Download it from: <https://www.anaconda.com/docs/getting-started/miniconda/install>

**Windows**

1. Download the *Windows 64‑bit* installer (`.exe`) and run it.
2. Choose *Just Me (recommended)*.
3. Keep the default install location (it must not contain spaces — the default `C:\Users\<you>\miniconda3` is fine).
4. Leave *"Add Miniconda3 to my PATH"* **unticked**.
5. When finished, open the Start menu and search for **"Anaconda Prompt (miniconda3)"**. This is the window you will use all week.

**macOS**

1. Download the *macOS* `.pkg` installer for your chip (Apple Silicon = M1/M2/M3/M4; Intel for older Macs). If you are not sure: Apple menu → *About This Mac*.
2. Run the installer with the default options.
3. Open **Terminal** (Applications → Utilities → Terminal). You should see `(base)` at the start of the line. If not, close and reopen Terminal.

**Linux**

```bash
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
bash Miniconda3-latest-Linux-x86_64.sh      # answer "yes" to initialise conda
```

Close and reopen the terminal.

---

## Step 2 — Use only free conda-forge packages

Miniconda is free, but Anaconda's own `defaults` package channel requires a paid licence for large organisations (which can include universities). We therefore use the free, community-run **conda-forge** channel. In the Anaconda Prompt / Terminal, type these lines one at a time and press Enter after each:

```
conda config --add channels conda-forge
conda config --remove channels defaults
conda config --set channel_priority strict
```

If the second command says `defaults` is not in the list, that's fine — carry on.

---

## Step 3 — Get the course folder

Download the course folder (link from the organiser) and unzip it somewhere **outside OneDrive / Dropbox** and **without spaces in the path**, for example:

- Windows: `C:\Users\<you>\pycourse`
- macOS / Linux: `/Users/<you>/pycourse` or `~/pycourse`

(Synced folders can lock files while Python is using them, which causes confusing errors.)

---

## Step 4 — Go to the course folder in the prompt

```
cd C:\Users\<you>\pycourse        (Windows)
cd ~/pycourse                     (macOS / Linux)
```

Tip: type `cd ` (with a space) and then drag the folder from File Explorer / Finder into the window — it pastes the path for you.

---

## Step 5 — Create the course environment

```
conda env create -f setup/environment.yml
```

This downloads Python and all packages we need (~5–10 minutes). When it finishes:

```
conda activate pybio
```

The start of the line should now show `(pybio)` instead of `(base)`.

---

## Step 6 — Check everything works

```
python setup/check_setup.py
```

You should see a list of `[ OK ]` lines and *"All good - see you on Day 1!"*. **Take a screenshot and send it to the organiser.**

Finally, try:

```
jupyter lab
```

A browser tab should open showing the course folder. Close it by pressing `Ctrl+C` twice in the prompt window.

---

## Step 7 — Bring some of your own data (optional, but recommended)

On Day 5 you will spend the day analysing data from your own work. Please bring **one small table of data** (a CSV or Excel file, ideally < 50 MB) and a sentence describing a question you'd like to answer with it. Examples:

- plate reader / ELISA / qPCR export
- cell counts or measurements from image analysis
- a gene list, counts table or results table from a sequencing project
- field measurements, phenotypes, survival data…

Please **do not** bring patient-identifiable or confidential data. If you have nothing suitable, we provide example datasets.

---

## No laptop or cannot install software?

If your laptop is managed by IT and you cannot install software, tell the organiser. You can follow most of the course in **Google Colab** (<https://colab.research.google.com>) in a web browser, using a Google account.
