# Morning recap quizzes (Days 2–5)

Five questions at 09:30 each morning, about yesterday. Run them on slides, Mentimeter/Wooclap, or just on the whiteboard; people answer in pairs. Answers are at the bottom of each day. Use the "muddy point" cards from the day before to swap in extra questions.

---

## Day 2 (recap of Day 1)

1. You see `(base) C:\Users\ana>`. Are you talking to Python or the shell? Which environment is active?
2. What does `cd ..` do?
3. You run `import pandas` and get `ModuleNotFoundError`. What's the most likely cause?
4. What is printed?
   ```python
   x = 10
   x = x * 2 + 1
   print(f"{x / 4:.1f}")
   ```
5. Why should you do *Kernel → Restart & Run All* before sharing a notebook?

**Answers:** 1. The Windows shell; `base`. 2. Moves up to the parent folder. 3. The wrong environment is active (pandas isn't installed in it) — activate `pybio` / change kernel. 4. `5.2`. 5. Cells may have been run out of order or deleted; the kernel's hidden state can produce results the code on the page can't reproduce.

---

## Day 3 (recap of Day 2)

1. `seq = "ATGCGTAC"`. What is `seq[2:5]`? And `seq[-3:]`?
2. A gene is at bases 101–250 (1-based, inclusive) in a genome string `g`. Write the slice.
3. What is printed?
   ```python
   total = 0
   for n in [2, 4, 6]:
       if n > 3:
           total = total + n
   print(total)
   ```
4. What's wrong? `if species == "D. melanogaster" or "D. simulans":`
5. Your code says `FileNotFoundError: 'data/reads.txt'` but the file exists. Your notebook is in `notebooks/`. What's the fix?

**Answers:** 1. `"GCG"`; `"TAC"`. 2. `g[100:250]`. 3. `10`. 4. It's always True — the second part is just a non-empty string. Write `species == "D. melanogaster" or species == "D. simulans"` (or use `in [...]`). 5. The path is relative to the notebook's folder: use `"../data/reads.txt"`.

---

## Day 4 (recap of Day 3)

1. `d = {"A": 3, "T": 1}`. What do `d["A"]`, `d.get("G", 0)` and `d["G"]` give?
2. What's the difference between these two functions when you do `x = f("GGCC")`?
   ```python
   def f(seq): print(seq.count("G"))
   def g(seq): return seq.count("G")
   ```
3. What does `if __name__ == "__main__":` do in a script?
4. A script uses `argparse` with `parser.add_argument("--min-length", type=int, default=0)`. How do you run it with a minimum length of 100? How do you see its help?
5. When would you use a script rather than a notebook?

**Answers:** 1. `3`; `0`; `KeyError`. 2. `f` shows `2` but `x` is `None`; `g` shows nothing but `x` is `2`. 3. Runs that block only when the file is run directly, not when it's imported. 4. `python script.py … --min-length 100`; `python script.py --help`. 5. Repeated/automated steps, many files, pipelines, HPC; code you want to import and reuse.

---

## Day 5 (recap of Day 4)

1. `a = np.array([1, 2, 3])`. What is `a * 2`? And `[1, 2, 3] * 2`?
2. Which pandas line keeps only rows where `gene` is HSP70 and `Ct` is below 30?
3. You load a CSV and `df["Ct"].dtype` is `object`. What does that suggest, and how do you fix it?
4. Wide vs long: which format do seaborn/plotnine want, and which pandas function converts wide → long?
5. Name two things that make a figure "paper-ready".

**Answers:** 1. `array([2, 4, 6])`; `[1, 2, 3, 1, 2, 3]`. 2. `df[(df["gene"] == "HSP70") & (df["Ct"] < 30)]` or `df.query("gene == 'HSP70' and Ct < 30")`. 3. Some values aren't numbers (e.g. "Undetermined"); `pd.to_numeric(df["Ct"], errors="coerce")` or `na_values=` when loading. 4. Long (tidy); `melt`. 5. e.g. labelled axes with units, individual data points shown, stated error bars, colour-blind-safe palette, vector/300 dpi output.
