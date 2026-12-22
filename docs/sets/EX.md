# EX: Gekko repository examples (set N7)

Source: https://github.com/BYU-PRISM/GEKKO. Terms: MIT. Read from: Gekko, unchanged.

77 problems. Column meanings are in the [main page](../../README.md#catalog).

| Problem | Application | Type | Variables | Integer | Equations | Characteristics | Reference | Check |
|---|---|---|---:|---:|---:|---|---:|---|
| [ex_distillation](../../problems/EX/ex_distillation.py) | distillation column simulation | NLP | 3840 | 0 | 3840 | dynamic simulation; differential equations; no objective; nonlinear equations; square system; 2 solves in sequence | 0 | agree |
| [ex_energy_dispatch_c01](../../problems/EX/ex_energy_dispatch_c01.py) | energy load following with ramp limits | LP | 1900 | 0 | 1800 | dynamic optimization; differential equations; L1-norm objective | 76.206789 | one |
| [ex_energy_dispatch_c02](../../problems/EX/ex_energy_dispatch_c02.py) | cogeneration of heat and power | LP | 3100 | 0 | 3000 | dynamic optimization; differential equations; L1-norm objective | 356.26461 | agree |
| [ex_energy_dispatch_c03](../../problems/EX/ex_energy_dispatch_c03.py) | trigeneration of heat, power and hydrogen | LP | 5200 | 0 | 5000 | dynamic optimization; differential equations; L1-norm objective | 294.62595 | agree |
| [ex_energy_dispatch_c04](../../problems/EX/ex_energy_dispatch_c04.py) | energy production with storage for cyclic demand | NLP | 1601 | 0 | 1401 | dynamic optimization; differential equations; Gekko objects: periodic | 2045.2246 | agree |
| [ex_energy_dispatch_c05](../../problems/EX/ex_energy_dispatch_c05.py) | load following with renewable energy and storage | NLP | 2600 | 0 | 2401 | dynamic optimization; differential equations; Gekko objects: periodic; L1-norm objective | 221804.15 | differ |
| [ex_energy_dispatch_c06](../../problems/EX/ex_energy_dispatch_c06.py) | energy dispatch with renewable supply and storage | NLP | 3200 | 0 | 2901 | dynamic optimization; differential equations; Gekko objects: periodic | 1003.475 | agree |
| [ex_exam_2015_2](../../problems/EX/ex_exam_2015_2.py) | boat speed dynamics | NLP | 1020 | 0 | 990 | dynamic optimization; differential equations; L1-norm objective; nonlinear equations; 4 solves in sequence | 882.1202 | agree |
| [ex_exam_2016_2](../../problems/EX/ex_exam_2016_2.py) | optimal control benchmark with integral objective | NLP | 1400 | 0 | 1200 | dynamic optimization; differential equations; quadratic constraints | 35.6871 | agree |
| [ex_gekko_18examples_c04](../../problems/EX/ex_gekko_18examples_c04.py) | differential equation simulation | LP | 198 | 0 | 198 | dynamic simulation; differential equations; no objective; square system | 0 | agree |
| [ex_gekko_18examples_c05](../../problems/EX/ex_gekko_18examples_c05.py) | Hock-Schittkowski problem 71 | NLP | 5 | 0 | 2 | steady-state optimization; nonlinear equations | 17.014017 | agree |
| [ex_gekko_18examples_c06](../../problems/EX/ex_gekko_18examples_c06.py) | Hock-Schittkowski problem 71 with integer variables | MINLP | 5 | 2 | 2 | steady-state optimization; nonlinear equations | 17.532267 | one |
| [ex_gekko_18examples_c07](../../problems/EX/ex_gekko_18examples_c07.py) | optimal control with an integral objective | NLP | 500 | 0 | 400 | dynamic optimization; differential equations; quadratic constraints | 0.16170001 | agree |
| [ex_gekko_18examples_c08](../../problems/EX/ex_gekko_18examples_c08.py) | optimal control with an economic objective, fishing | NLP | 7000 | 0 | 6500 | dynamic optimization; differential equations; nonlinear equations | -106906.08 | agree |
| [ex_gekko_18examples_c09](../../problems/EX/ex_gekko_18examples_c09.py) | minimum-time optimal control | NLP | 6501 | 0 | 6000 | dynamic optimization; differential equations; nonlinear equations | 2158.1282 | one |
| [ex_gekko_18examples_c10](../../problems/EX/ex_gekko_18examples_c10.py) | PID control simulation | LP | 400 | 0 | 400 | dynamic simulation; differential equations; no objective; square system | 0 | agree |
| [ex_gekko_18examples_c11](../../problems/EX/ex_gekko_18examples_c11.py) | process simulation with input steps | LP | 150 | 0 | 150 | dynamic simulation; differential equations; no objective; square system | 0 | agree |
| [ex_gekko_18examples_c13](../../problems/EX/ex_gekko_18examples_c13.py) | model predictive control of vehicle speed | LP | 360 | 0 | 320 | dynamic optimization; differential equations; L1-norm objective | 2862.013 | agree |
| [ex_gekko_18examples_c14](../../problems/EX/ex_gekko_18examples_c14.py) | single-equation test of the installation | LP | 1 | 0 | 1 | steady-state optimization; no objective; square system | 0 | agree |
| [ex_global_optimization_c01](../../problems/EX/ex_global_optimization_c01.py) | nonconvex NLP with two local minima | NLP | 4 | 0 | 2 | steady-state optimization; quadratic constraints | 951 | agree |
| [ex_hw_baddata_test](../../problems/EX/ex_hw_baddata_test.py) | estimation with outliers and drift in the data | LP | 295 | 0 | 294 | dynamic estimation; differential equations; L1-norm objective; 40 solves in sequence | 4271.9999 | agree |
| [ex_hw_collocation](../../problems/EX/ex_hw_collocation.py) | orthogonal collocation written by hand | NLP | 10 | 0 | 10 | dynamic simulation; differential equations; quadratic constraints; no objective; square system; 5 solves in sequence | 0 | agree |
| [ex_hw_cruisecontrol](../../problems/EX/ex_hw_cruisecontrol.py) | vehicle cruise control | LP | 360 | 0 | 320 | dynamic optimization; differential equations; L1-norm objective | 2862.013 | agree |
| [ex_hw_flightcontrol](../../problems/EX/ex_hw_flightcontrol.py) | aircraft longitudinal control, Boeing 747 model | NLP | 420 | 0 | 400 | dynamic optimization; Gekko objects: lti; L1-norm objective | 3.1845588 | agree |
| [ex_hw_hiv](../../problems/EX/ex_hw_hiv.py) | HIV infection model, parameter estimation | NLP | 785 | 0 | 780 | dynamic estimation; differential equations; least squares; nonlinear equations; 2 solves in sequence | 333.27286 | agree |
| [ex_hw_mheandmpc](../../problems/EX/ex_hw_mheandmpc.py) | combined moving horizon estimation and predictive control | NLP | 402 | 0 | 400 | dynamic estimation; differential equations; L1-norm objective; quadratic constraints; 40 solves in sequence | 0.29446709 | agree |
| [ex_hw_nmpc](../../problems/EX/ex_hw_nmpc.py) | nonlinear predictive control of a stirred tank reactor | NLP | 1240 | 0 | 1220 | dynamic optimization; differential equations; L1-norm objective; nonlinear equations; 20 solves in sequence | 4.8438396 | agree |
| [ex_hw_pendulum](../../problems/EX/ex_hw_pendulum.py) | overhead crane with pendulum load | QP | 630 | 0 | 560 | dynamic optimization; differential equations | 0.0016754596 | agree |
| [ex_hw_reservoirs](../../problems/EX/ex_hw_reservoirs.py) | water levels in a chain of reservoirs | NLP | 192 | 0 | 192 | dynamic simulation; differential equations; quadratic constraints; no objective; square system | 0 | agree |
| [ex_hw_skydive](../../problems/EX/ex_hw_skydive.py) | skydiver equations of motion | NLP | 990 | 0 | 990 | dynamic simulation; differential equations; no objective; nonlinear equations; square system | 0 | agree |
| [ex_if3_test](../../problems/EX/ex_if3_test.py) | conditional function with binary switching | MILP | 164 | 1 | 123 | steady-state estimation; no objective | 0 | agree |
| [ex_linear_program](../../problems/EX/ex_linear_program.py) | small linear program | LP | 4 | 0 | 2 | steady-state optimization; square system | -775 | agree |
| [ex_max_function](../../problems/EX/ex_max_function.py) | maximum function, complementarity and integer forms | MINLP | 189 | 1 | 147 | steady-state estimation; Gekko objects: min; nonsmooth; no objective; square system | 0 | differ |
| [ex_mhe_example](../../problems/EX/ex_mhe_example.py) | moving horizon estimation of a stirred tank reactor | NLP | 126 | 0 | 125 | dynamic estimation; differential equations; L1-norm objective; nonlinear equations; 40 solves in sequence | 14.29372 | agree |
| [ex_mpc_closedloop](../../problems/EX/ex_mpc_closedloop.py) | closed-loop model predictive control | LP | 320 | 0 | 310 | dynamic optimization; differential equations; L1-norm objective; 40 solves in sequence | -8.0054919e-06 | agree |
| [ex_mpc_example](../../problems/EX/ex_mpc_example.py) | predictive control of a stirred tank reactor | NLP | 1090 | 0 | 1188 | dynamic optimization; differential equations; quadratic constraints; 3 solves in sequence | 16.621775 | one |
| [ex_optimization_introduction_c01](../../problems/EX/ex_optimization_introduction_c01.py) | production planning LP | LP | 4 | 0 | 2 | steady-state optimization; square system | -775 | agree |
| [ex_optimization_introduction_c02](../../problems/EX/ex_optimization_introduction_c02.py) | small LP with contour plot | LP | 6 | 0 | 4 | steady-state optimization | -4.4999998 | agree |
| [ex_optimization_introduction_c04](../../problems/EX/ex_optimization_introduction_c04.py) | small QP with contour plot | QP | 6 | 0 | 4 | steady-state optimization | -4.4999997 | differ |
| [ex_optimization_introduction_c05](../../problems/EX/ex_optimization_introduction_c05.py) | Hock-Schittkowski problem 71 | NLP | 5 | 0 | 2 | steady-state optimization; nonlinear equations | 17.014017 | agree |
| [ex_optimization_introduction_c06](../../problems/EX/ex_optimization_introduction_c06.py) | small nonconvex NLP | NLP | 4 | 0 | 2 | steady-state optimization; square system | -0.25000013 | differ |
| [ex_optimization_introduction_c08](../../problems/EX/ex_optimization_introduction_c08.py) | small MILP with contour plot | MILP | 6 | 2 | 4 | steady-state optimization | -4 | differ |
| [ex_optimization_introduction_c09](../../problems/EX/ex_optimization_introduction_c09.py) | small MINLP | MINLP | 4 | 2 | 1 | steady-state optimization | -305.75 | differ |
| [ex_optimization_introduction_c10](../../problems/EX/ex_optimization_introduction_c10.py) | small MINLP with a special ordered set | MINLP | 8 | 5 | 3 | steady-state optimization | -1562.923 | agree |
| [ex_optimization_introduction_c11](../../problems/EX/ex_optimization_introduction_c11.py) | box folding for maximum volume | NLP | 4 | 0 | 3 | steady-state optimization; nonlinear equations | -66.148235 | agree |
| [ex_pend0](../../problems/EX/ex_pend0.py) | pendulum, index-0 differential equations | NLP | 1980 | 0 | 1980 | dynamic simulation; differential equations; no objective; nonlinear equations; square system | 0 | one |
| [ex_pend1](../../problems/EX/ex_pend1.py) | pendulum, index-1 differential-algebraic equations | NLP | 1782 | 0 | 1782 | dynamic simulation; differential equations; no objective; nonlinear equations; square system | 0 | one |
| [ex_pend2](../../problems/EX/ex_pend2.py) | pendulum, index-2 differential-algebraic equations | NLP | 1782 | 0 | 1782 | dynamic simulation; differential equations; quadratic constraints; no objective; square system | 0 | agree |
| [ex_pend3](../../problems/EX/ex_pend3.py) | pendulum, index-3 differential-algebraic equations | NLP | 1782 | 0 | 1782 | dynamic simulation; differential equations; quadratic constraints; no objective; square system | 0 | agree |
| [ex_periodic_test](../../problems/EX/ex_periodic_test.py) | periodic energy storage | NLP | 720 | 0 | 642 | dynamic optimization; differential equations; Gekko objects: periodic; nonlinear equations | 33.713562 | agree |
| [ex_rosenbrock](../../problems/EX/ex_rosenbrock.py) | Rosenbrock function | NLP | 2 | 0 | 0 | steady-state optimization | 1.009504e-15 | agree |
| [ex_rosenbrock_ndim](../../problems/EX/ex_rosenbrock_ndim.py) | Rosenbrock function in many dimensions | NLP | 7 | 0 | 0 | steady-state optimization; 40 solves in sequence | 1.9824105e-08 | agree |
| [ex_stochastic_mpc](../../problems/EX/ex_stochastic_mpc.py) | stochastic model predictive control | LP | 2520 | 0 | 2480 | dynamic optimization; differential equations; L1-norm objective | 1641012.7 | differ |
| [ex_test_2nd_order_ode](../../problems/EX/ex_test_2nd_order_ode.py) | second-order differential equation | NLP | 480 | 0 | 480 | dynamic simulation; differential equations; quadratic constraints; no objective; square system | 0 | agree |
| [ex_test_3rd_order_ode](../../problems/EX/ex_test_3rd_order_ode.py) | third-order differential equation | NLP | 224 | 0 | 220 | dynamic estimation; differential equations; L1-norm objective; quadratic constraints | 3.0904791 | agree |
| [ex_test_arc_hypbolics](../../problems/EX/ex_test_arc_hypbolics.py) | inverse and hyperbolic functions | LP | 3 | 0 | 3 | steady-state optimization; no objective; square system | 0 | agree |
| [ex_test_arrays](../../problems/EX/ex_test_arrays.py) | matrix operations with variable arrays | LP | 6 | 0 | 3 | steady-state optimization; Gekko objects: axb; no objective | 0 | agree |
| [ex_test_chemical](../../problems/EX/ex_test_chemical.py) | vapor pressure from the property library | NLP | 13 | 0 | 9 | steady-state optimization; Gekko objects: thermo_lvp vesselm; no objective | 0 | agree |
| [ex_test_count_bins](../../problems/EX/ex_test_count_bins.py) | counting values in bins with binary variables | MINLP | 292 | 72 | 228 | steady-state optimization; quadratic constraints; no objective | 0 | agree |
| [ex_test_cspline](../../problems/EX/ex_test_cspline.py) | cubic spline approximation | NLP | 2 | 0 | 1 | steady-state optimization; Gekko objects: cspline | -17.456059 | differ |
| [ex_test_cstr_sim](../../problems/EX/ex_test_cstr_sim.py) | stirred tank reactor simulation | NLP | 260 | 0 | 260 | dynamic simulation; differential equations; no objective; nonlinear equations; square system | 0 | agree |
| [ex_test_delay](../../problems/EX/ex_test_delay.py) | time delay | LP | 32 | 0 | 32 | dynamic simulation; Gekko objects: arx; no objective; square system | 0 | agree |
| [ex_test_fix_free](../../problems/EX/ex_test_fix_free.py) | fixing and freeing variables at time points | QP | 30 | 0 | 20 | dynamic optimization; differential equations | 5.3159997 | agree |
| [ex_test_function](../../problems/EX/ex_test_function.py) | objective written as a Python function | NLP | 18 | 0 | 13 | steady-state optimization; Gekko objects: sum; quadratic constraints | 2.3515152 | agree |
| [ex_test_hs071](../../problems/EX/ex_test_hs071.py) | Hock-Schittkowski problem 71 | NLP | 5 | 0 | 2 | steady-state optimization; nonlinear equations | 17.014017 | agree |
| [ex_test_if3](../../problems/EX/ex_test_if3.py) | conditional function with binary switching | MILP | 4 | 1 | 3 | steady-state optimization; no objective; 2 solves in sequence | 0 | agree |
| [ex_test_matrix](../../problems/EX/ex_test_matrix.py) | matrix equations with unknown matrices | NLP | 39 | 0 | 27 | steady-state optimization; Gekko objects: sum; quadratic constraints | 5 | agree |
| [ex_test_mixer](../../problems/EX/ex_test_mixer.py) | flowsheet with a mixer | NLP | 14 | 0 | 14 | steady-state optimization; Gekko objects: feed massflows mixer; no objective; square system | 0 | agree |
| [ex_test_pwl](../../problems/EX/ex_test_pwl.py) | piecewise linear function | NLP | 14 | 0 | 6 | steady-state optimization; Gekko objects: pwl; nonsmooth; no objective | 5.5 | agree |
| [ex_test_pwl_fit](../../problems/EX/ex_test_pwl_fit.py) | fit of a piecewise linear function | NLP | 2306 | 0 | 1500 | steady-state estimation; L1-norm objective; quadratic constraints | 459770.13 | agree |
| [ex_test_regression](../../problems/EX/ex_test_regression.py) | nonlinear regression | LP | 500 | 0 | 500 | steady-state estimation; L1-norm objective; square system; 3 solves in sequence | 12.420527 | differ |
| [ex_test_sigmoid](../../problems/EX/ex_test_sigmoid.py) | sigmoid function | QP | 2 | 0 | 1 | steady-state optimization | 0 | agree |
| [ex_test_sos1](../../problems/EX/ex_test_sos1.py) | special ordered set | MILP | 5 | 4 | 2 | steady-state optimization | 19.05 | agree |
| [ex_test_sum](../../problems/EX/ex_test_sum.py) | summation forms | MILP | 20 | 3 | 14 | steady-state optimization; Gekko objects: sum; no objective; square system | 0 | agree |
| [ex_test_summations](../../problems/EX/ex_test_summations.py) | three ways to state a large sum | LP | 5002 | 0 | 5002 | steady-state optimization; Gekko objects: sum; no objective; square system; 3 solves in sequence | 0 | agree |
| [ex_test_thermo](../../problems/EX/ex_test_thermo.py) | thermophysical properties | NLP | 3 | 0 | 3 | steady-state optimization; Gekko objects: thermo_lvp thermo_mw; no objective; square system | 0 | agree |
| [ex_test_vsum](../../problems/EX/ex_test_vsum.py) | regression with a sum over the data | NLP | 38 | 0 | 37 | steady-state estimation; Gekko objects: vsum; L1-norm objective; nonlinear equations | 9.8837207 | agree |
