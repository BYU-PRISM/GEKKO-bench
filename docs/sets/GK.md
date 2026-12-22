# GK: Gekko models written for solver development

Source: written for solver development. Terms: this repository. Read from: APMonitor text.

29 problems. Column meanings are in the [main page](../../README.md#catalog).

| Problem | Application | Type | Variables | Integer | Equations | Characteristics | Reference | Check |
|---|---|---|---:|---:|---:|---|---:|---|
| [gk_ctrl_kktsing](../../problems/GK/gk_ctrl_kktsing.py) | near-singular-KKT least-squares control case | QP | 4 | 0 | 2 | convex; inequality constraints only | 1.125 | match |
| [gk_diet_base](../../problems/GK/gk_diet_base.py) | diet problem | LP | 112 | 0 | 21 |  | 5.4460907 | match |
| [gk_diet_depv](../../problems/GK/gk_diet_depv.py) | diet LP plus near-dependent nutrient row | LP | 113 | 0 | 22 |  | 5.4460907 | match |
| [gk_diet_infeas](../../problems/GK/gk_diet_infeas.py) | diet LP with bound-implied infeasible calorie requirement | LP | 112 | 0 | 21 | infeasible | infeasible | infeasible-ok |
| [gk_diet_obj2](../../problems/GK/gk_diet_obj2.py) | diet LP, objective bumped on every 7th column | LP | 112 | 0 | 21 |  | 5.4632264 | match |
| [gk_diet_rhs2](../../problems/GK/gk_diet_rhs2.py) | diet LP, RHS +1% on all >= rows | LP | 112 | 0 | 21 |  | 5.4883947 | match |
| [gk_diet_scaled](../../problems/GK/gk_diet_scaled.py) | diet LP with per-row 1e-2..1e2 scaling | LP | 112 | 0 | 21 |  | 5.4460907 | match |
| [gk_diet_unbd](../../problems/GK/gk_diet_unbd.py) | diet LP with unconstrained free-loss variable | LP | 112 | 0 | 21 | unbounded | unbounded | unbounded-ok |
| [gk_gsched_linesched](../../problems/GK/gk_gsched_linesched.py) | Gekko linear production scheduling with on/off decisions | MILP | 72 | 24 | 36 | mixed binary | 90 | match |
| [gk_gsched_t24](../../problems/GK/gk_gsched_t24.py) | 24-period linear production schedule with on/off decisions | MILP | 144 | 48 | 72 | mixed binary | 208 | match |
| [gk_hs015_rosen](../../problems/GK/gk_hs015_rosen.py) | Rosenbrock | NLP | 2 | 0 | 0 | convexity not established; bounds only | 0 | match |
| [gk_hs016_rosen_con](../../problems/GK/gk_hs016_rosen_con.py) | Rosenbrock with quadratic equality | NLP | 2 | 0 | 1 | convexity not established; equality constraints only; quadratic constraints | 0 | match |
| [gk_knapsack_s30](../../problems/GK/gk_knapsack_s30.py) | seeded 0/1 knapsack, 30 items | MILP | 31 | 30 | 1 | pure binary; inequality constraints only | 1091 | match |
| [gk_knapsack_s60](../../problems/GK/gk_knapsack_s60.py) | seeded 0/1 knapsack, 60 items | MILP | 61 | 60 | 1 | pure binary; inequality constraints only | 2287 | match |
| [gk_minlp_batch3x2](../../problems/GK/gk_minlp_batch3x2.py) | batch scheduling with quadratic load penalty | MIQP | 19 | 6 | 11 | convex; mixed binary | 23.125 | match |
| [gk_minlp_bil_amgm](../../problems/GK/gk_minlp_bil_amgm.py) | bounded bilinear min -x1x2 | QP | 3 | 0 | 1 | nonconvex; inequality constraints only | -4 | match |
| [gk_minlp_equip5](../../problems/GK/gk_minlp_equip5.py) | convex fixed-charge equipment selection | MIQP | 16 | 5 | 6 | convex; mixed binary; inequality constraints only | 65 | match |
| [gk_minlp_hybrid4](../../problems/GK/gk_minlp_hybrid4.py) | hybrid on/off thermal control MINLP | MIQP | 12 | 4 | 4 | convex; mixed binary; equality constraints only; fixed variables | 663.95321 | match |
| [gk_minlp_pool2](../../problems/GK/gk_minlp_pool2.py) | 2-component pooling instance with bilinear quality balance | NLP | 3 | 0 | 2 | nonconvex; equality constraints only; quadratic constraints | 1 | match |
| [gk_mpc_onoff](../../problems/GK/gk_mpc_onoff.py) | Gekko linear MPC with on/off integer decisions | MILP | 134 | 10 | 82 | mixed binary | 0 | match |
| [gk_mpc_onoff_h20](../../problems/GK/gk_mpc_onoff_h20.py) | Gekko linear MPC horizon 20, pinned initial condition | MILP | 264 | 20 | 164 | mixed binary | 17.926178 | match |
| [gk_netdesign_12node](../../problems/GK/gk_netdesign_12node.py) | fixed-charge network design 12 nodes / 22 arcs, D=40 | MILP | 63 | 21 | 33 | mixed binary | 535 | match |
| [gk_netdesign_7node](../../problems/GK/gk_netdesign_7node.py) | fixed-charge network design, 7 nodes / 12 arcs, D=35 | MILP | 36 | 12 | 19 | mixed binary | 447 | match |
| [gk_proc_nlp_scaled](../../problems/GK/gk_proc_nlp_scaled.py) | badly scaled process-style NLP | QP | 3 | 0 | 2 | convex | 0 | match |
| [gk_sched_assign_4x3](../../problems/GK/gk_sched_assign_4x3.py) | 4x3 assignment makespan MILP | MILP | 16 | 12 | 7 | mixed binary | 0 | match |
| [gk_sched_assign_4x3b](../../problems/GK/gk_sched_assign_4x3b.py) | 4x3 assignment makespan, corrected C>=load rows | MILP | 16 | 12 | 7 | mixed binary | 8 | match |
| [gk_sched_assign_6x4](../../problems/GK/gk_sched_assign_6x4.py) | 6x4 assignment makespan, corrected rows, brute 4^6 | MILP | 29 | 24 | 10 | mixed binary | 9 | match |
| [gk_setcover_m40n80](../../problems/GK/gk_setcover_m40n80.py) | seeded set covering 40 rows x 80 sets | MILP | 120 | 80 | 40 | pure binary; inequality constraints only | 49 | match |
| [gk_setcover_m80n160](../../problems/GK/gk_setcover_m80n160.py) | seeded set covering 80 rows x 160 sets | MILP | 240 | 160 | 80 | pure binary; inequality constraints only | 29 | match |
