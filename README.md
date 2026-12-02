# UCS751: Modeling and Simulation — Assignment 1

- **Course:** Modeling and Simulation (UCS751)
- **Assignment number:** 1
- **Student name:** Bhawesh War
- **Roll number:** 102313065

## Description

Complete solutions to Assignment 1 of UCS751: written derivations and hand calculations, plus Python 3 programs that implement the algorithms and reproduce every numerical result. Topics: single-server FIFO queue simulation, Linear Congruential Generator and Hull–Dobell theorem, Kolmogorov–Smirnov test, inverse-transform / composition / acceptance–rejection methods, Petri nets and place invariants, cellular automata (Rule 90), simulation experiment design, PERT and Common Random Numbers.

## Folder contents

| File | Purpose |
|---|---|
| `Assignment-1-Solutions.pdf` | Complete written solutions for submission |
| `requirements.txt` | Dependencies (none beyond the Python standard library) |
| `src/question1.py` … `src/question5.py` | One program per question |

Question parts that are purely theoretical are answered in the solutions document only; the program for such a question covers its numerical parts.

## Python version and dependencies

Python 3.8 or newer (written and run with Python 3.12). Only the standard library (`math`, `random`, `collections`) is used, so no `pip install` is needed.

## Running the programs

Run from the repository root:

```bash
python3 src/question1.py
python3 src/question2.py
python3 src/question3.py
python3 src/question4.py
python3 src/question5.py
```

Each program prints labelled results. Random experiments use fixed seeds, so the output is reproducible.
