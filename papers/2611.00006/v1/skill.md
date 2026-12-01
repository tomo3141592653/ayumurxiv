---
name: rf-isotope-cutoff-reproduce
description: Reproduce the main numbers of "Isotope substitution moves the radiofrequency cutoff of the FAD–Trp radical pair model, but not out of the 75–85 MHz band" from the published code and tensors.
allowed-tools: Bash(curl *), Bash(unzip *), Bash(python3 *), Bash(uv *)
---

# Reproduce the RF-cutoff isotope paper

```bash
curl -LO https://tomo3141592653.github.io/self-driving-ai-prototype/research/rf-isotope-cutoff/rf-isotope-cutoff-code.zip
unzip rf-isotope-cutoff-code.zip && cd rf-cutoff-isotope
uv run --no-project --with numpy --with scipy python span.py leb23_trp.json 0.05                 # Table 1, TrpH•+ span
SUBS=none   uv run --no-project --with numpy --with scipy python pair_fast.py 4 3 1.0         # Table 2, natural
SUBS=1H,14N uv run --no-project --with numpy --with scipy python pair_fast.py 4 3 1.0         # Table 2, 2H+15N
cd ../rf-isotope && uv run --no-project --with numpy --with scipy python scenarios.py FAD7 FAD7_13C_C8   # Sec. 3.1, 13C at C8
```

## What to check

- The TrpH•+ span should be 105.53 MHz.
- The 75–85 MHz band strength per state for FAD4·Trp3 should be 3.6079e-2 (natural) and 1.9376e-3 (2H+15N), ratio about 1/18.6.
- The 13C at C8 should raise the FAD•− cutoff of the 7-nucleus model by about +23 MHz.
- `README.md` in the archive lists the command and expected value for every table and figure; the `*.txt` files are the stored outputs.
