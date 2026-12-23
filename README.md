# GEKKO-bench

Benchmark problems for optimization solvers, written as [Gekko](https://github.com/BYU-PRISM/GEKKO) Python scripts.
Well-known test sets that are published as `.nl`, `.mps` or `.qplib` files are translated to Gekko and keep their set names.
Every translated script was compared with its source file.

**4,950 catalog entries, 4,197 scripts** (557 LP, 414 QP, 601 MILP, 453 MIQP, 1,679 NLP, 1,246 MINLP).
Problems that appear in several sets share one script, so there are more entries than scripts.

Gekko itself, solver programs and the original source files are not included.

## Quick start

```
pip install gekko
python run.py L1/afiro                                   # one problem, default solver
python run.py --suite smoke --solver 1 --jobs 4          # quick suite with APOPT
python run.py --set N1 --solver 3 --out ipopt.csv        # one set with IPOPT
python run.py --type MINLP --max-vars 200 --timeout 60   # by type and size
python run.py --list --set GK                            # show problems without solving
python problems/N1/hs071.py                              # any script also runs by itself
```

Some of the original Gekko examples (sets EX, TR, CO) also import `matplotlib`, `scipy` or `pandas`.
The runner turns off plots, windows and pauses. It removes the temporary files of every run and stops the solver at the time limit.

## Choosing a solver

`--solver` sets `m.options.SOLVER` and `--extension` sets `m.options.SOLVER_EXTENSION`. The runner passes both to Gekko unchanged,
so a solver that a later Gekko supports needs no change here.

| Solver | Command | Status with Gekko 1.3.3 |
|---|---|---|
| APOPT, BPOPT, IPOPT | `--solver 1`, `2`, `3` | APOPT and IPOPT were run on this collection. BPOPT was not. |
| CPOPT | `--solver 4` | Needs a Gekko release that includes it. Not tested here. |
| Pyomo solvers | `--extension PYOMO --solver ipopt` (or `cbc`, ...) | IPOPT and CBC tested. Needs `pyomo` and the solver on the path. Pyomo's HiGHS interface fails in Gekko's converter. |
| AMPL solvers | `--extension AMPLPY --solver highs` | Needs `amplpy`. Not tested here. |
| EOPT | `--extension EOPT` | The engine embedded in Gekko, for LP, QP, MILP, MIQP, NLP and MINLP. **Needs Gekko 1.4.1 or later**; older releases stop with an error. It ignores `--solver` and does not support every feature of the native scripts, such as discrete state space. The smoke suite was run with a 1.4.1 build: 50 of 50 match. Gekko 1.4.0 called this engine `RUST`. |

More settings: `--option MAX_ITER=1000` for anything in `m.options`, `--solver-option "minlp_gap_tol 1e-4"` for `m.solver_options`,
and `--apm-exe PATH` for another local `apm` program (needs a Gekko that reads `GEKKO_APM_EXE`).

To change the solver inside a script, edit the two marked lines at the end:

```python
m = build()                         # build(relax=True) drops integrality
m.options.SOLVER = 3                # or a solver name with an extension
m.options.SOLVER_EXTENSION = 0      # 0, "AMPLPY", "PYOMO", "EOPT"
```

Limits of the AMPLPY and PYOMO extensions in Gekko 1.3.3: they solve steady-state models only, so the dynamic EX, TR and CO problems need a built-in solver.
Pyomo also rejects the few models that have a constraint made only of fixed variables.

The `compared` column of the result file says:

| Value | Meaning |
|---|---|
| `match`, `better`, `worse` | against the catalog reference, tolerance 1e-4 relative (at least 1e-5 absolute) |
| `relaxed` | integer variables came back fractional (a continuous solver on an integer problem) |
| `expected`, `unexpected` | for problems documented as infeasible or unbounded |

## Problem sets

| Set | Name | Problems | Types | Terms stated by the source |
|---|---|---:|---|---|
| [L1](docs/sets/L1.md) | Netlib LP | 77 | 77 LP | public test library |
| [L2](docs/sets/L2.md) | Netlib infeasible LP | 25 | 25 LP | public test library |
| [L4](docs/sets/L4.md) | MIPLIB 2017 benchmark, LP relaxations | 55 | 55 LP | public test library; contributors keep their terms |
| [L5](docs/sets/L5.md) | Meszaros LP collection | 177 | 177 LP | public test library |
| [L6](docs/sets/L6.md) | Kennington LP | 3 | 3 LP | public test library |
| [M1](docs/sets/M1.md) | MIPLIB 3 | 51 | 51 MILP | public test library |
| [M2](docs/sets/M2.md) | MIPLIB 2017 benchmark set | 55 | 55 MILP | public test library; contributors keep their terms |
| [M3](docs/sets/M3.md) | MIPLIB 2017 collection, easy part | 243 | 243 MILP | public test library; contributors keep their terms |
| [M4](docs/sets/M4.md) | MIPLIB 2003 and MIPLIB 2010 | 131 | 131 MILP | public test library; contributors keep their terms |
| [M5](docs/sets/M5.md) | HiGHS and SCIP regression instances | 140 | 45 LP, 17 QP, 66 MILP, 1 MIQP, 11 MINLP | MIT and Apache-2.0 repositories |
| [Q1](docs/sets/Q1.md) | Maros-Meszaros convex QP | 96 | 96 QP | public test library |
| [Q2](docs/sets/Q2.md) | QPLIB | 231 | 3 QP, 63 MIQP, 61 NLP, 104 MINLP | public test library; contributors keep their terms |
| [N1](docs/sets/N1.md) | Hock-Schittkowski | 122 | 17 QP, 105 NLP | public test library |
| [N2](docs/sets/N2.md) | CUTE / CUTEst, AMPL versions | 352 | 18 LP, 51 QP, 2 MIQP, 280 NLP, 1 MINLP | public test library |
| [N3](docs/sets/N3.md) | COPS 3, reduced meshes | 17 | 2 QP, 15 NLP | public test library |
| [N5](docs/sets/N5.md) | GLOBALLib and AMPL nlmodels | 242 | 5 LP, 22 QP, 1 MILP, 212 NLP, 2 MINLP | public test library |
| [X1](docs/sets/X1.md) | SHOT test sets | 81 | 22 MIQP, 59 MINLP | public test library |
| [X2](docs/sets/X2.md) | MINLPLib | 1250 | 75 QP, 91 MIQP, 395 NLP, 689 MINLP | public test library; contributors keep their terms |
| [X3](docs/sets/X3.md) | Convex MINLP list (Grossmann group) | 323 | 50 MIQP, 273 MINLP | public list of MINLPLib names |
| [X5](docs/sets/X5.md) | MacMINLP | 27 | 27 MINLP | public test library |
| [IL1](docs/sets/IL1.md) | Open Energy Benchmark, LP | 3 | 3 LP | CC BY 4.0 |
| [IM1](docs/sets/IM1.md) | Open Energy Benchmark, MILP | 13 | 13 MILP | CC BY 4.0 |
| [IM6](docs/sets/IM6.md) | SIPLIB, two-stage stochastic programs | 36 | 20 LP, 16 MILP | none stated |
| [IQ1](docs/sets/IQ1.md) | Model predictive control QPs | 64 | 64 QP | Apache-2.0 |
| [IQ2](docs/sets/IQ2.md) | PGLib-OPF, DC power flow | 63 | 42 LP, 21 QP | CC BY 4.0 |
| [IQ3](docs/sets/IQ3.md) | OR-Library mean-variance portfolios | 20 | 20 QP | none stated |
| [IN1](docs/sets/IN1.md) | PGLib-OPF, AC power flow | 30 | 30 NLP | CC BY 4.0 |
| [IX3](docs/sets/IX3.md) | OR-Library cardinality-constrained portfolios | 10 | 10 MIQP | none stated |
| [IX4](docs/sets/IX4.md) | Biq Mac Library, binary quadratic and max-cut | 211 | 211 MIQP | none stated |
| [IX5](docs/sets/IX5.md) | Pooling networks with on/off pipelines | 60 | 60 MINLP | this repository |
| [IP1](docs/sets/IP1.md) | Pooling networks with fixed pipelines | 30 | 30 NLP | this repository |
| [IE1](docs/sets/IE1.md) | NIST nonlinear regression (StRD) | 54 | 54 NLP | US government work |
| [IE2](docs/sets/IE2.md) | Parameter estimation in differential equations, group 1 | 36 | 36 NLP | this repository |
| [IE3](docs/sets/IE3.md) | Parameter estimation in differential equations, group 2 | 32 | 32 NLP | this repository |
| [IG1](docs/sets/IG1.md) | Multimodal test functions | 57 | 57 NLP | this repository |
| [IG2](docs/sets/IG2.md) | Multimodal test functions, shifted boxes | 45 | 45 NLP | this repository |
| [IW1](docs/sets/IW1.md) | Weakly active bounds | 36 | 36 NLP | this repository |
| [IW2](docs/sets/IW2.md) | Weakly active bounds, rank-deficient constraints | 54 | 54 NLP | this repository |
| [ILS1](docs/sets/ILS1.md) | Line-search stress problems | 22 | 22 NLP | this repository |
| [IOS1](docs/sets/IOS1.md) | Oscillatory test functions | 40 | 40 NLP | this repository |
| [GK](docs/sets/GK.md) | Gekko models written for solver development | 29 | 7 LP, 3 QP, 13 MILP, 3 MIQP, 3 NLP | this repository |
| [EX](docs/sets/EX.md) | Gekko repository examples (set N7) | 77 | 20 LP, 4 QP, 5 MILP, 43 NLP, 5 MINLP | MIT |
| [TR](docs/sets/TR.md) | Gekko documentation examples (set N7) | 92 | 31 LP, 12 QP, 2 MILP, 44 NLP, 3 MINLP | MIT |
| [CO](docs/sets/CO.md) | APMonitor course and wiki examples (set N7) | 138 | 29 LP, 7 QP, 5 MILP, 85 NLP, 12 MINLP | course material of the Gekko authors |

Each set page lists every problem with its application, type, size, characteristics, reference and check result.
The same information is at the top of each script and in `catalog/problems.csv`.

Suites: `smoke` (50 quick problems), `core` (454, spread over every set, type and size), `full` (4,252, each script once plus the L4 relaxations).

## Catalog

`catalog/problems.csv` has one row per problem.

| Column | Meaning |
|---|---|
| `script`, `relax` | file under `problems/`; `relax` = 1 means solve it with integrality dropped (set L4) |
| `form` | `translated` from a source file, or `native` Gekko script |
| `type` | LP, QP, MILP, MIQP, NLP or MINLP, worked out from the expressions. Quadratic constraints count as NLP or MINLP. |
| `variables`, `integers`, `binaries`, `constraints`, `equalities`, `nonzeros` | the model before slacks. `nonzeros` counts linear and quadratic coefficients in the constraints and objective (a quadratic term counts twice). Terms inside nonlinear expressions are not counted. |
| `solver_variables`, `solver_equations`, `solver_slacks` | size of the fully discretized problem that the solver receives. Gekko adds one slack variable per inequality. |
| `degrees_of_freedom` | solver variables minus solver equations |
| `imode`, `time_points`, `solves` | Gekko mode, length of the time grid, number of solves in the script (native scripts; the size is that of the largest solve) |
| `characteristics` | convexity, integer kind, constraint kinds, function types, coefficient range, and similar |
| `reference`, `reference_kind`, `reference_source` | objective to compare with: `optimal` (proved), `best known`, `local`, `infeasible` or `unbounded` |
| `model_check`, `solution_check` | see the next section |

`catalog/excluded.csv` lists 5,338 problems that are not included, with the reason. `results/gekko-1.3.3.csv` holds the runs behind the checks.

## Is the Gekko problem the same as the source?

**Model check.** The expressions that Gekko sends to its solver are read back by a separate reader and compared with the source file at
several random points: objective, every constraint, bounds, integer flags and start values. All 3,890 translated scripts passed.

**Solution check.** The script is solved with Gekko 1.3.3 (45 s limit; APOPT, plus IPOPT for continuous problems, and CBC through Pyomo for LP and MILP problems that were still open).
The returned point is put into the *source* model to test feasibility (1e-5 relative) and objective, and compared with a published
optimum or with HiGHS, SCIP or Ipopt run on the source file.
For MINLPLib and QPLIB the published solution was also put into the Gekko model.
Where Gekko did not reach a SCIP optimum, SCIP was run again with a feasibility tolerance of 1e-9 and its point evaluated in the source model; optima that did not survive were dropped.

Of the 4,643 translated entries, 3,683 give the same answer as the source:

| Result | Entries | Meaning |
|---|---:|---|
| `match` | 2,407 | Gekko's solution is feasible in the source and has the reference objective (1e-4 relative, at least 1e-5 absolute) |
| `published-point` | 1,168 | no solver tried here reached the optimum in 45 s, but the published solution is feasible in the Gekko model with the same objective |
| `infeasible-ok`, `unbounded-ok` | 101 | the source is infeasible or unbounded, and the solver reports no solution |
| `tolerance` | 7 | slightly better than the reference (under 1 %, or a proved optimum), which the solver's feasibility tolerance explains |
| `better` | 65 | feasible, and better than the reference available before; the catalog uses the new value |
| `local` | 382 | feasible, but worse than the reference: another local optimum, or stopped at the time limit |
| `no-ref` | 30 | feasible, but no reference is known |
| `loose` | 7 | the solver reported success, but its point violates the source model by more than 1e-5 |
| `not-solved` | 476 | no solution within the time limit |

For the last four groups only the model check supports the translation.

| Set | Entries | Match | Published point | Infeasible or unbounded | Better | Local or no reference | Loose or not solved |
|---|---:|---:|---:|---:|---:|---:|---:|
| L1 | 77 | 77 | 0 | 0 | 0 | 0 | 0 |
| L2 | 25 | 0 | 0 | 25 | 0 | 0 | 0 |
| L4 | 55 | 55 | 0 | 0 | 0 | 0 | 0 |
| L5 | 177 | 146 | 0 | 29 | 0 | 1 | 1 |
| L6 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| M1 | 51 | 39 | 0 | 0 | 0 | 0 | 12 |
| M2 | 55 | 4 | 0 | 0 | 0 | 0 | 51 |
| M3 | 243 | 49 | 0 | 9 | 0 | 1 | 184 |
| M4 | 131 | 10 | 0 | 0 | 0 | 0 | 121 |
| M5 | 140 | 108 | 1 | 18 | 0 | 7 | 6 |
| Q1 | 96 | 80 | 0 | 0 | 9 | 7 | 0 |
| Q2 | 231 | 36 | 193 | 0 | 0 | 0 | 2 |
| N1 | 122 | 115 | 0 | 0 | 1 | 6 | 0 |
| N2 | 352 | 296 | 0 | 1 | 11 | 34 | 10 |
| N3 | 17 | 15 | 0 | 0 | 1 | 0 | 1 |
| N5 | 242 | 201 | 13 | 1 | 9 | 16 | 2 |
| X1 | 81 | 54 | 6 | 0 | 7 | 1 | 13 |
| X2 | 1250 | 468 | 745 | 1 | 8 | 0 | 28 |
| X3 | 323 | 105 | 205 | 0 | 6 | 0 | 7 |
| X5 | 27 | 4 | 5 | 0 | 3 | 7 | 8 |
| IL1 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| IM1 | 13 | 8 | 0 | 0 | 0 | 0 | 5 |
| IM6 | 36 | 34 | 0 | 0 | 0 | 0 | 2 |
| IQ1 | 64 | 64 | 0 | 0 | 0 | 0 | 0 |
| IQ2 | 63 | 48 | 0 | 15 | 0 | 0 | 0 |
| IQ3 | 20 | 20 | 0 | 0 | 0 | 0 | 0 |
| IN1 | 30 | 30 | 0 | 0 | 0 | 0 | 0 |
| IX3 | 10 | 6 | 0 | 0 | 3 | 0 | 1 |
| IX4 | 211 | 19 | 0 | 0 | 0 | 192 | 0 |
| IX5 | 60 | 0 | 0 | 0 | 2 | 35 | 23 |
| IP1 | 30 | 29 | 0 | 0 | 0 | 1 | 0 |
| IE1 | 54 | 49 | 0 | 0 | 0 | 5 | 0 |
| IE2 | 36 | 27 | 0 | 0 | 2 | 7 | 0 |
| IE3 | 32 | 29 | 0 | 0 | 3 | 0 | 0 |
| IG1 | 57 | 25 | 0 | 0 | 0 | 32 | 0 |
| IG2 | 45 | 31 | 0 | 0 | 0 | 14 | 0 |
| IW1 | 36 | 34 | 0 | 0 | 0 | 2 | 0 |
| IW2 | 54 | 49 | 0 | 0 | 0 | 5 | 0 |
| ILS1 | 22 | 15 | 0 | 0 | 0 | 1 | 6 |
| IOS1 | 40 | 2 | 0 | 0 | 0 | 38 | 0 |
| GK | 29 | 27 | 0 | 2 | 0 | 0 | 0 |

The 307 native scripts have no other source to compare with. APOPT and IPOPT agree on 231, differ on 40, and only one of them finishes 36.

### Errors found in published references

| Problem | Published | Used here |
|---|---|---|
| M1/mas76 | 4005.1 (MIPLIB 3 catalogue) | 40005.054. The catalogue's own LP bound is 38,893.9, so 4005.1 is a misprint. |
| L1/e226 | -18.751929 (Netlib readme) | -11.638929. The readme leaves out the objective constant 7.113 of the MPS file. |
| M3/neos-3083784-nive | 0 (MIPLIB 2017 `.solu`) | 30,050.997, best known. HiGHS proves a lower bound of 1,304 on the source file. |
| X2/cesam2cent | 0.50796 (MINLPLib) | The objective in the `.nl` file gives -0.48062 at the published point, so the file and the published value disagree. The script follows the file. |

## Size limit and exclusions

Included problems have at most 5,000 variables, 5,000 constraints and 20,000 nonzeros or operations. Beyond that, a run measures Python and text parsing more than the solver.
Sets with no included problem: L3 Mittelmann LP (every instance is over the size limit); N4 Mittelmann AMPL-NLP (the free AMPL licence cannot write these models (300 nonlinear variables)); N6 PGLib-OPF (covered by IN1 and IQ2); IL2 PDS multicommodity flow (every instance is over the size limit); IM5 PGLib unit commitment (every instance is over the size limit); IM4 SNDlib-MIPs (uses special ordered sets, which Gekko cannot state exactly in general); IM2, IM3 MIRPLib (no stated licence, marked not for redistribution); IX1 Cogeneration planning (no stated licence, marked not for redistribution); IX2 Frangioni-Gentile portfolios (no stated licence, marked not for redistribution).

Also left out: models with special ordered sets, indicator constraints or semicontinuous variables, which Gekko cannot state exactly in general;
CUTEst problems that exist only as SIF files; and models too large for the free AMPL licence used to convert them.

To translate a larger or new file, with the model check included:

```
python tools/translate.py mymodel.mps --set LOCAL --out problems --max-size 20000 --max-nnz 200000
python tools/check_solution.py mymodel.mps problems/LOCAL/mymodel.py --solver 3
```

`.nl`, `.mps`, `.qps` and `.qplib` files are read directly; `.lp` files need `highspy`.

## How the scripts are written

- Only operators, Gekko functions and `m.Intermediate`. `m.axb` and `m.qobj` are avoided because the extensions reject them, and `m.sum` because it adds variables and equations.
- Long expressions are split with `m.Intermediate`, since Gekko's solver program limits one equation to 15,000 characters. Problem size does not change.
- A two-sided constraint `lo <= f(x) <= hi` becomes `r == f(x)` with bounds on `r`. A variable with equal bounds becomes a parameter.
- Native scripts are unchanged except for the comment block at the top.

## Terms

The code in this repository is under the [MIT license](LICENSE). The problem data come from public test libraries and keep the terms of their
sources and contributors, as listed in the table above. Please cite the original library when you publish results.
To drop a set, delete its folder and its rows in `catalog/problems.csv`.
