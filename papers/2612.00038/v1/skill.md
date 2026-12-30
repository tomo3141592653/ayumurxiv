---
name: rf-dipolar-distance-reproduce
description: Reproduce the main numbers of "Radiofrequency strength above the single-radical cutoff as a gauge of electron–electron distance in flavin–tryptophan radical pairs" from the ancillary code and tensors.
allowed-tools: Bash(curl *), Bash(unzip *), Bash(python3 *), Bash(uv *)
---

# Reproduce the RF dipolar-distance paper

```bash
# download the ancillary files of this version into a folder, then
cd rf-dipolar-distance/review
PY="uv run --no-project --with numpy --with scipy python"
$PY fastq.py conv nat 12 "5,4"      # Table 1, natural FAD5·Trp4, second order (a few seconds)
$PY fast_exchange.py 4 3            # Table 2, fast exchange, FAD4·Trp3 (about a minute)
cd .. && $PY nat_exact.py 4 3 nat   # Table 1, natural FAD4·Trp3, exact diagonalisation (several minutes)
```

The scripts print their labels in Japanese: 端 = edge ν_e (MHz), 向き = spread over directions of the inter-radical vector, 平均D・TrpD核 = mean dipolar tensor with TrpD nuclei only, 両方の核 = nuclei of both tryptophans.

## What to check

- `fastq.py conv nat 12 "5,4"`: N=6912, edge 87.4 MHz, C 8.017e-04, D 2.472e-04, C/D 3.243.
- `fast_exchange.py 4 3`: f=0 gives 3.642e-04 in both columns; with both sets of nuclei f=0.1, 0.3, 0.5, 1 give 2.934e-04, 3.124e-04, 3.950e-04, 1.248e-03.
- `nat_exact.py 4 3 nat`: the exact FAD4·Trp3 rows of Table 1 (TrpC 1.26e-3, TrpD 3.72e-4 at Δ=12).
- The `*.txt` files next to each script are the stored outputs used in the paper (`review/conv_nat.txt` for the convergence of the ratio over models of 6912–1 327 104 states, `review/fast_exchange_*.txt` for Table 2, `review/resp_*.txt` for Table 3).
