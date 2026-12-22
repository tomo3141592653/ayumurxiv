#!/bin/bash
cd "$(dirname "$0")"
uv run --no-project --with scipy --with numpy python ab_exh.py 21 > ab_exh.txt 2>&1
echo 終了
