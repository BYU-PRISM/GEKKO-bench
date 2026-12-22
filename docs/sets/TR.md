# TR: Gekko documentation examples (set N7)

Source: https://github.com/BYU-PRISM/GEKKO. Terms: MIT. Read from: Gekko, unchanged.

92 problems. Column meanings are in the [main page](../../README.md#catalog).

| Problem | Application | Type | Variables | Integer | Equations | Characteristics | Reference | Check |
|---|---|---|---:|---:|---:|---|---:|---|
| [tr_q169](../../problems/TR/tr_q169.py) | small mixed-integer nonlinear program | MINLP | 7 | 2 | 4 | steady-state optimization; quadratic constraints; square system | 1.5537617e-27 | agree |
| [tr_q171](../../problems/TR/tr_q171.py) | stochastic program with sampled parameters | LP | 101 | 0 | 100 | steady-state estimation | 364.41238 | differ |
| [tr_q172](../../problems/TR/tr_q172.py) | differential-algebraic equation system | NLP | 3 | 0 | 2 | steady-state optimization; differential equations; quadratic constraints; no objective | 0 | agree |
| [tr_q174](../../problems/TR/tr_q174.py) | optimal control with terminal constraints | QP | 133 | 0 | 133 | dynamic optimization; differential equations; square system | 19.000027 | agree |
| [tr_q175](../../problems/TR/tr_q175.py) | bilevel optimization | NLP | 3 | 0 | 1 | steady-state optimization; quadratic constraints | -0.25000001 | agree |
| [tr_q176](../../problems/TR/tr_q176.py) | objective written as a Python function | NLP | 1 | 0 | 0 | steady-state optimization | -0.23246558 | agree |
| [tr_q177](../../problems/TR/tr_q177.py) | robust optimization with an uncertain parameter | QP | 5 | 0 | 4 | steady-state estimation | 16 | agree |
| [tr_q179](../../problems/TR/tr_q179.py) | network flow | LP | 3 | 0 | 3 | steady-state optimization; square system | 3.659312e-08 | agree |
| [tr_q180](../../problems/TR/tr_q180.py) | multi-objective optimization | QP | 2 | 0 | 0 | steady-state optimization | 0 | agree |
| [tr_q181](../../problems/TR/tr_q181.py) | supply chain transportation | LP | 6 | 0 | 4 | steady-state optimization | 250 | agree |
| [tr_q182](../../problems/TR/tr_q182.py) | large linear program | LP | 2001 | 0 | 1001 | steady-state optimization; Gekko objects: sum; square system | 999.99999 | agree |
| [tr_q184](../../problems/TR/tr_q184.py) | dynamic resource allocation | QP | 7 | 0 | 6 | steady-state optimization | 91 | agree |
| [tr_q185](../../problems/TR/tr_q185.py) | multimodal objective | NLP | 1 | 0 | 0 | steady-state optimization; 20 solves in sequence | -1.9576885 | agree |
| [tr_q186](../../problems/TR/tr_q186.py) | custom heuristic function | MINLP | 6 | 1 | 3 | steady-state optimization; nonlinear equations | 0 | agree |
| [tr_q188](../../problems/TR/tr_q188.py) | thermal system optimization | QP | 15 | 0 | 10 | dynamic optimization; differential equations | 0 | agree |
| [tr_q189](../../problems/TR/tr_q189.py) | two-stage optimization solved in sequence | QP | 3 | 0 | 0 | steady-state optimization; 2 solves in sequence | 0 | agree |
| [tr_q190](../../problems/TR/tr_q190.py) | chemical reaction process with adjustable feed | NLP | 55 | 0 | 50 | dynamic optimization; differential equations; quadratic constraints | 2.2405131e-06 | agree |
| [tr_q191](../../problems/TR/tr_q191.py) | machine scheduling with time slots | MILP | 119 | 25 | 96 | steady-state optimization; Gekko objects: sum | 11 | differ |
| [tr_q192](../../problems/TR/tr_q192.py) | energy system with storage limits | NLP | 1601 | 0 | 1401 | dynamic optimization; differential equations; Gekko objects: periodic | 2045.2246 | agree |
| [tr_q193](../../problems/TR/tr_q193.py) | manufacturing with limited resources | NLP | 5 | 0 | 2 | steady-state optimization; nonlinear equations | 17.014017 | agree |
| [tr_q194](../../problems/TR/tr_q194.py) | multi-echelon supply chain | LP | 4 | 0 | 2 | steady-state optimization; square system | -775 | agree |
| [tr_q195](../../problems/TR/tr_q195.py) | dynamic portfolio rebalancing | QP | 29 | 0 | 18 | steady-state optimization | -1 | agree |
| [tr_q197](../../problems/TR/tr_q197.py) | multi-objective trade-off | QP | 2 | 0 | 0 | steady-state optimization | -50.000001 | differ |
| [tr_q198](../../problems/TR/tr_q198.py) | renewable and dispatchable power balance | LP | 49 | 0 | 49 | dynamic optimization; square system | 79.515637 | agree |
| [tr_q199](../../problems/TR/tr_q199.py) | robot arm trajectory with joint limits | QP | 60 | 0 | 60 | dynamic optimization; differential equations; square system | 5 | agree |
| [tr_q200](../../problems/TR/tr_q200.py) | environmental system control | LP | 20 | 0 | 20 | dynamic optimization; differential equations; square system | 15.5625 | agree |
| [tr_q201](../../problems/TR/tr_q201.py) | sequential batch operations | LP | 28 | 0 | 10 | steady-state optimization | 2 | agree |
| [tr_q202](../../problems/TR/tr_q202.py) | nonlinear system with several local minima | NLP | 1 | 0 | 0 | steady-state optimization; 20 solves in sequence | 1 | agree |
| [tr_q203](../../problems/TR/tr_q203.py) | microgrid dispatch | LP | 1900 | 0 | 1800 | dynamic optimization; differential equations; L1-norm objective | 76.206789 | one |
| [tr_q205](../../problems/TR/tr_q205.py) | vehicle routing | MILP | 9 | 6 | 5 | steady-state optimization | 3 | agree |
| [tr_q206](../../problems/TR/tr_q206.py) | reaction network in a chemical plant | NLP | 9000 | 0 | 8500 | dynamic optimization; differential equations; nonlinear equations | -0.61037685 | agree |
| [tr_q208](../../problems/TR/tr_q208.py) | power generation portfolio | LP | 3100 | 0 | 3000 | dynamic optimization; differential equations; L1-norm objective | 356.26461 | agree |
| [tr_q214](../../problems/TR/tr_q214.py) | resource allocation with nonlinear constraints (economic optimal control) | NLP | 7000 | 0 | 6500 | dynamic optimization; differential equations; nonlinear equations | -106906.08 | agree |
| [tr_q215](../../problems/TR/tr_q215.py) | process with several operating modes | NLP | 6501 | 0 | 6000 | dynamic optimization; differential equations; nonlinear equations | 2158.1282 | one |
| [tr_q216](../../problems/TR/tr_q216.py) | dynamic pricing | LP | 5 | 0 | 3 | steady-state optimization; square system | -775 | agree |
| [tr_q217](../../problems/TR/tr_q217.py) | linear equations | LP | 2 | 0 | 2 | steady-state optimization; no objective; square system | 0 | agree |
| [tr_q218](../../problems/TR/tr_q218.py) | nonlinear equations | NLP | 2 | 0 | 2 | steady-state optimization; quadratic constraints; no objective; square system | 0 | agree |
| [tr_q219](../../problems/TR/tr_q219.py) | cubic spline interpolation | NLP | 50 | 0 | 50 | steady-state estimation; Gekko objects: cspline; no objective; square system; 2 solves in sequence | -1.0345481 | agree |
| [tr_q220](../../problems/TR/tr_q220.py) | polynomial regression | LP | 34 | 0 | 30 | steady-state estimation; L1-norm objective; 3 solves in sequence | 5.0953321 | agree |
| [tr_q221](../../problems/TR/tr_q221.py) | nonlinear regression | NLP | 31 | 0 | 30 | steady-state estimation; L1-norm objective; nonlinear equations | 9.8837207 | agree |
| [tr_q222](../../problems/TR/tr_q222.py) | differential equation simulation | LP | 198 | 0 | 198 | dynamic simulation; differential equations; no objective; square system | 0 | agree |
| [tr_q223](../../problems/TR/tr_q223.py) | Hock-Schittkowski problem 71 | NLP | 5 | 0 | 2 | steady-state optimization; nonlinear equations | 17.014017 | agree |
| [tr_q225](../../problems/TR/tr_q225.py) | optimal control with an integral objective | NLP | 500 | 0 | 400 | dynamic optimization; differential equations; quadratic constraints | 0.16170001 | agree |
| [tr_q226](../../problems/TR/tr_q226.py) | optimal control with an economic objective, fishing | NLP | 7000 | 0 | 6500 | dynamic optimization; differential equations; nonlinear equations | -106906.08 | agree |
| [tr_q227](../../problems/TR/tr_q227.py) | minimum-time optimal control | NLP | 6501 | 0 | 6000 | dynamic optimization; differential equations; nonlinear equations | 2158.1282 | one |
| [tr_q228](../../problems/TR/tr_q228.py) | PID control simulation | LP | 400 | 0 | 400 | dynamic simulation; differential equations; no objective; square system | 0 | agree |
| [tr_q229](../../problems/TR/tr_q229.py) | process simulation with input steps | LP | 150 | 0 | 150 | dynamic simulation; differential equations; no objective; square system | 0 | agree |
| [tr_q230](../../problems/TR/tr_q230.py) | moving horizon estimation | NLP | 552 | 0 | 550 | dynamic estimation; differential equations; L1-norm objective; quadratic constraints | 4.6465361 | differ |
| [tr_q231](../../problems/TR/tr_q231.py) | model predictive control | LP | 360 | 0 | 320 | dynamic optimization; differential equations; L1-norm objective | 2862.013 | agree |
| [tr_q232](../../problems/TR/tr_q232.py) | single-equation test of the installation | LP | 1 | 0 | 1 | steady-state optimization; no objective; square system | 0 | agree |
| [tr_q233](../../problems/TR/tr_q233.py) | distillation column simulation | NLP | 3840 | 0 | 3840 | dynamic simulation; differential equations; no objective; nonlinear equations; square system; 2 solves in sequence | 0 | agree |
| [tr_q237](../../problems/TR/tr_q237.py) | pendulum, index-3 differential-algebraic equations | NLP | 1782 | 0 | 1782 | dynamic simulation; differential equations; quadratic constraints; no objective; square system | 0 | agree |
| [tr_q238](../../problems/TR/tr_q238.py) | periodic energy storage | NLP | 720 | 0 | 642 | dynamic optimization; differential equations; Gekko objects: periodic; nonlinear equations | 33.713562 | agree |
| [tr_q241](../../problems/TR/tr_q241.py) | stochastic model predictive control | LP | 2520 | 0 | 2480 | dynamic optimization; differential equations; L1-norm objective | 1203356 | differ |
| [tr_q242](../../problems/TR/tr_q242.py) | second-order differential equation | NLP | 480 | 0 | 480 | dynamic simulation; differential equations; quadratic constraints; no objective; square system | 0 | agree |
| [tr_q246](../../problems/TR/tr_q246.py) | two-dimensional B-spline approximation | NLP | 3 | 0 | 1 | steady-state optimization; Gekko objects: bspline | -1 | differ |
| [tr_q249](../../problems/TR/tr_q249.py) | cubic spline approximation | NLP | 2 | 0 | 1 | steady-state optimization; Gekko objects: cspline | -17.471541 | differ |
| [tr_q250](../../problems/TR/tr_q250.py) | stirred tank reactor simulation | NLP | 260 | 0 | 260 | dynamic simulation; differential equations; no objective; nonlinear equations; square system | 0 | agree |
| [tr_q251](../../problems/TR/tr_q251.py) | time delay | LP | 32 | 0 | 32 | dynamic simulation; Gekko objects: arx; no objective; square system | 0 | agree |
| [tr_q252](../../problems/TR/tr_q252.py) | repeated solve after clearing the run directory | NLP | 2 | 0 | 1 | steady-state optimization; quadratic constraints; 2 solves in sequence | 5.469914e-18 | agree |
| [tr_q253](../../problems/TR/tr_q253.py) | fixing and freeing variables at time points | QP | 30 | 0 | 20 | dynamic optimization; differential equations | 5.3159997 | agree |
| [tr_q259](../../problems/TR/tr_q259.py) | flowsheet with a mixer | NLP | 14 | 0 | 14 | steady-state optimization; Gekko objects: feed massflows mixer; no objective; square system | 0 | agree |
| [tr_q260](../../problems/TR/tr_q260.py) | piecewise linear function | NLP | 14 | 0 | 6 | steady-state optimization; Gekko objects: pwl; nonsmooth; no objective | 5.5 | agree |
| [tr_q261](../../problems/TR/tr_q261.py) | fit of a piecewise linear function | NLP | 2306 | 0 | 1500 | steady-state estimation; L1-norm objective; quadratic constraints | 459770.13 | agree |
| [tr_q493](../../problems/TR/tr_q493.py) | small constrained optimization problem | QP | 2 | 0 | 1 | steady-state optimization | 50 | agree |
| [tr_q499](../../problems/TR/tr_q499.py) | differential equation simulation | LP | 98 | 0 | 98 | dynamic simulation; differential equations; no objective; square system | 0 | agree |
| [tr_q500](../../problems/TR/tr_q500.py) | differential equation solved for several parameter values | LP | 98 | 0 | 98 | dynamic simulation; differential equations; no objective; square system; 3 solves in sequence | 0 | agree |
| [tr_q501](../../problems/TR/tr_q501.py) | dynamic optimization with an integral objective | NLP | 500 | 0 | 400 | dynamic optimization; differential equations; quadratic constraints | 0.75869385 | one |
| [tr_q502](../../problems/TR/tr_q502.py) | dynamic optimization with a terminal constraint | NLP | 500 | 0 | 500 | dynamic optimization; differential equations; quadratic constraints; square system | 0.92424259 | one |
| [tr_q504](../../problems/TR/tr_q504.py) | tubular reactor with parallel reactions | NLP | 900 | 0 | 800 | dynamic optimization; differential equations; nonlinear equations | -0.57047052 | agree |
| [tr_q505](../../problems/TR/tr_q505.py) | batch reactor temperature profile, consecutive reactions | NLP | 900 | 0 | 800 | dynamic optimization; differential equations; nonlinear equations | -0.60754208 | agree |
| [tr_q506](../../problems/TR/tr_q506.py) | catalyst mixing profile, reversible and irreversible reactions | NLP | 900 | 0 | 800 | dynamic optimization; differential equations; quadratic constraints | -0.47480169 | agree |
| [tr_q507](../../problems/TR/tr_q507.py) | singular optimal control | NLP | 25000 | 0 | 24000 | dynamic optimization; differential equations; quadratic constraints | 1.2444169e-08 | one |
| [tr_q508](../../problems/TR/tr_q508.py) | energy load following with ramp limits | LP | 1900 | 0 | 1800 | dynamic optimization; differential equations; L1-norm objective | 76.206789 | one |
| [tr_q509](../../problems/TR/tr_q509.py) | cogeneration of heat and power | LP | 3100 | 0 | 3000 | dynamic optimization; differential equations; L1-norm objective | 356.26461 | agree |
| [tr_q510](../../problems/TR/tr_q510.py) | trigeneration of heat, power and hydrogen | LP | 5200 | 0 | 5000 | dynamic optimization; differential equations; L1-norm objective | 294.62595 | agree |
| [tr_q511](../../problems/TR/tr_q511.py) | energy production with storage for cyclic demand | NLP | 1601 | 0 | 1401 | dynamic optimization; differential equations; Gekko objects: periodic | 2045.2246 | agree |
| [tr_q512](../../problems/TR/tr_q512.py) | load following with renewable energy and storage | NLP | 2600 | 0 | 2401 | dynamic optimization; differential equations; Gekko objects: periodic; L1-norm objective | 221804.15 | differ |
| [tr_q514](../../problems/TR/tr_q514.py) | minimum-time rocket launch | NLP | 3897 | 0 | 3800 | dynamic optimization; differential equations; nonlinear equations | 3747.1312 | agree |
| [tr_q519](../../problems/TR/tr_q519.py) | regression over two joined data sets | NLP | 43 | 0 | 40 | dynamic estimation; differential equations; quadratic constraints | 0.017232166 | agree |
| [tr_q521](../../problems/TR/tr_q521.py) | moving horizon estimation | NLP | 402 | 0 | 400 | dynamic estimation; differential equations; L1-norm objective; quadratic constraints; 40 solves in sequence | 0.56959368 | differ |
| [tr_q523](../../problems/TR/tr_q523.py) | estimation tuning with dynamic data | NLP | 442 | 0 | 440 | dynamic estimation; differential equations; L1-norm objective; quadratic constraints; 40 solves in sequence | 21.281641 | differ |
| [tr_q524](../../problems/TR/tr_q524.py) | model predictive control of vehicle speed | LP | 360 | 0 | 320 | dynamic optimization; differential equations; L1-norm objective | 2862.013 | agree |
| [tr_q525](../../problems/TR/tr_q525.py) | overhead crane with pendulum load, predictive control | QP | 630 | 0 | 560 | dynamic optimization; differential equations | 0.0016754596 | agree |
| [tr_q527](../../problems/TR/tr_q527.py) | predictive control with a dead-band trajectory | LP | 720 | 0 | 680 | dynamic optimization; differential equations; L1-norm objective | 312.44218 | agree |
| [tr_q528](../../problems/TR/tr_q528.py) | predictive control with a sinusoidal reference | LP | 760 | 0 | 720 | dynamic optimization; differential equations; L1-norm objective | 124.05114 | agree |
| [tr_q535](../../problems/TR/tr_q535.py) | small mixed-integer problem | MINLP | 2 | 2 | 0 | steady-state optimization | 1 | differ |
| [tr_q536](../../problems/TR/tr_q536.py) | optimal control with ranked objectives | LP | 8000 | 0 | 7900 | dynamic optimization; differential equations; L1-norm objective | 10548.119 | agree |
| [tr_q537](../../problems/TR/tr_q537.py) | model predictive control with uncertain parameters | LP | 2520 | 0 | 2480 | dynamic optimization; differential equations; L1-norm objective | 1397369.2 | differ |
| [tr_q538](../../problems/TR/tr_q538.py) | skydiver equations of motion | NLP | 990 | 0 | 990 | dynamic simulation; differential equations; no objective; nonlinear equations; square system | 0 | agree |
| [tr_q539](../../problems/TR/tr_q539.py) | differential equation simulation | LP | 98 | 0 | 98 | dynamic simulation; differential equations; no objective; square system | 0 | agree |
| [tr_q540](../../problems/TR/tr_q540.py) | aircraft longitudinal control, Boeing 747 model | NLP | 1140 | 0 | 1110 | dynamic optimization; Gekko objects: lti; L1-norm objective | 8.9326975 | agree |
