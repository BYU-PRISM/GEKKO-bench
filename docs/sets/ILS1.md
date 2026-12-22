# ILS1: Line-search stress problems

Source: literature formulas. Terms: this repository. Read from: NL.

22 problems. Column meanings are in the [main page](../../README.md#catalog).

| Problem | Application | Type | Variables | Integer | Equations | Characteristics | Reference | Check |
|---|---|---|---:|---:|---:|---|---:|---|
| [brown_bs_canonical](../../problems/N2/brownbs.py) | Brown badly scaled function | NLP | 2 | 0 | 0 | convexity not established; unconstrained | 0 | match |
| [brown_bs_s1e4](../../problems/ILS1/brown_bs_s1e4.py) | Brown badly scaled function | NLP | 2 | 0 | 0 | convexity not established; unconstrained | 0 | match |
| [brown_bs_x10](../../problems/ILS1/brown_bs_x10.py) | Brown badly scaled function | NLP | 2 | 0 | 0 | convexity not established; unconstrained | 0 | match |
| [hs13_diagnostic](../../problems/N1/hs013.py) | Hock-Schittkowski 13, no constraint qualification | NLP | 3 | 0 | 1 | convexity not established; inequality constraints only; nonlinear constraints | 1 | tolerance |
| [maratos_canonical](../../problems/ILS1/maratos_canonical.py) | Maratos effect | NLP | 2 | 0 | 1 | nonconvex; equality constraints only; quadratic constraints | -1 | match |
| [maratos_far](../../problems/ILS1/maratos_far.py) | Maratos effect | NLP | 2 | 0 | 1 | nonconvex; equality constraints only; quadratic constraints | -1 | match |
| [maratos_tau10](../../problems/ILS1/maratos_tau10.py) | Maratos effect | NLP | 2 | 0 | 1 | nonconvex; equality constraints only; quadratic constraints | -1 | match |
| [powell_bs_c1e5](../../problems/ILS1/powell_bs_c1e5.py) | Powell badly scaled function | NLP | 2 | 0 | 0 | convexity not established; unconstrained; functions: exp | 0 | match |
| [powell_bs_canonical](../../problems/ILS1/powell_bs_canonical.py) | Powell badly scaled function | NLP | 2 | 0 | 0 | convexity not established; unconstrained; functions: exp | 0 | match |
| [powell_bs_x10](../../problems/ILS1/powell_bs_x10.py) | Powell badly scaled function | NLP | 2 | 0 | 0 | convexity not established; unconstrained; functions: exp | 0 | match |
| [powell_singular_n100](../../problems/ILS1/powell_singular_n100.py) | Powell singular function | NLP | 100 | 0 | 0 | convexity not established; unconstrained | 0 | match |
| [powell_singular_n1000](../../problems/ILS1/powell_singular_n1000.py) | Powell singular function | NLP | 1000 | 0 | 0 | convexity not established; unconstrained | 0 | match |
| [powell_singular_n100_x10](../../problems/ILS1/powell_singular_n100_x10.py) | Powell singular function | NLP | 100 | 0 | 0 | convexity not established; unconstrained | 0 | local |
| [rosenbrock_n100](../../problems/ILS1/rosenbrock_n100.py) | extended Rosenbrock function | NLP | 100 | 0 | 0 | convexity not established; unconstrained | 0 | match |
| [rosenbrock_n1000](../../problems/ILS1/rosenbrock_n1000.py) | extended Rosenbrock function | NLP | 1000 | 0 | 0 | convexity not established; unconstrained | 0 | match |
| [rosenbrock_n100_x10](../../problems/ILS1/rosenbrock_n100_x10.py) | extended Rosenbrock function | NLP | 100 | 0 | 0 | convexity not established; unconstrained | 0 | match |
| [wb_b2](../../problems/ILS1/wb_b2.py) | Wachter-Biegler example, line-search failure of interior point methods | NLP | 3 | 0 | 2 | nonconvex; equality constraints only; quadratic constraints | 2 | not-solved |
| [wb_canonical](../../problems/ILS1/wb_canonical.py) | Wachter-Biegler example, line-search failure of interior point methods | NLP | 3 | 0 | 2 | nonconvex; equality constraints only; quadratic constraints | 1 | not-solved |
| [wb_far](../../problems/ILS1/wb_far.py) | Wachter-Biegler example, line-search failure of interior point methods | NLP | 3 | 0 | 2 | nonconvex; equality constraints only; quadratic constraints | 1 | not-solved |
| [wb_rot_b2](../../problems/ILS1/wb_rot_b2.py) | Wachter-Biegler example, line-search failure of interior point methods | NLP | 4 | 0 | 2 | nonconvex; equality constraints only; quadratic constraints | 2 | not-solved |
| [wb_rot_canonical](../../problems/ILS1/wb_rot_canonical.py) | Wachter-Biegler example, line-search failure of interior point methods | NLP | 4 | 0 | 2 | nonconvex; equality constraints only; quadratic constraints | 1 | not-solved |
| [wb_rot_far](../../problems/ILS1/wb_rot_far.py) | Wachter-Biegler example, line-search failure of interior point methods | NLP | 4 | 0 | 2 | nonconvex; equality constraints only; quadratic constraints | 1 | loose |
