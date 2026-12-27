# Code for "Uncorrelated levels in U(1) gravity"

`code/` holds the programs that check the formulas of the paper and draw Figure 1. No proof depends on them (see Appendix A). `code/README.md` says what each file does and how to run it.

Quick start (Python 3 with numpy and matplotlib, a C++17 compiler), inside `code/`:

```
python check_paper.py
python check_agy.py 4 7
g++ -O2 -std=c++17 -o kappa3 kappa3.cpp
python figure.py
```

`figure.py` takes about 40 seconds and writes `fig1.pdf` and `fig1.png` to the folder above.
