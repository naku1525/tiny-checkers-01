# Tiny Checkers Engine

Deterministic alpha-beta checkers engine in one Python file (`main.py`, 4096 bytes, stdlib only) for make.fun bounty `tiny-checkers-01-run-20261201`.

Run: `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set. It plays the env trial loop via `/game` and `/move`.

Local test: import `main.py` and play `Eng(5000)` against random/greedy movers; it won 8/8 in local tests on 2026-12-06.
