# Coding with AI assistants — prompt card

## Before you paste anything

- ❌ No patient / confidential / unpublished data, passwords or API keys. Describe the **structure** instead (column names + 2–3 made-up rows).
- ✅ Use your institution's approved service (Edinburgh: **ELM**).
- ✅ You are responsible for the code and the results.

## Template: generate a script

```
Context:  I'm a biologist using Python 3.12 with <pandas / numpy / seaborn …> in <Jupyter / a script>.
Data:     <file name and format>. Columns: <name (type, units, example values)> …
          First rows:
          <header line>
          <2-3 made-up rows>
Task:     1. <first step>
          2. <second step>
          3. <output: which table / which figure, saved where>
Output:   One function per step, with docstrings. Only use <libraries>.
Rules:    Explain each step briefly. If anything is ambiguous, ask me before writing code.
```

## Template: fix an error

```
I'm using <Python 3.12, pandas 2.x> in <Jupyter>.
I'm trying to <goal>.
Here is my code:
<the relevant code>
Here is the FULL error message:
<the whole traceback, as text>
I expected <…>, but <…>. My data looks like: <first lines / df.head() / df.dtypes>.
What is wrong, and why?
```

## Template: explain code

```
I'm a biologist learning Python. Explain this code line by line in plain language.
Then: what would happen if <edge case: empty input, lower case, missing values …>?
<code>
```

## Good follow-ups

- "What assumptions did you make about my data?"
- "What could go wrong with real data? Add checks for those."
- "Write `assert` tests for each function."
- "Explain this line more simply / with a tiny example I can run."
- "Is there a simpler way a beginner would understand?"
- "Translate this R code to Python (pandas / plotnine)."

## Verify — always

- [ ] It runs on my data (not just "looks right")
- [ ] Shapes/counts make sense after every step (`df.shape`, `value_counts()`)
- [ ] One case checked by hand
- [ ] Controls behave as expected (control fold change ≈ 1, known genes go the right way)
- [ ] I can explain every line
