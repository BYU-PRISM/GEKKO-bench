# IM1: Open Energy Benchmark, MILP

Source: https://github.com/open-energy-transition/solver-benchmark. Terms: CC BY 4.0. Read from: MPS.

13 problems. Column meanings are in the [main page](../../README.md#catalog).

| Problem | Application | Type | Variables | Integer | Equations | Characteristics | Reference | Check |
|---|---|---|---:|---:|---:|---|---:|---|
| [FINE-hydrogen-partload-1-168ts](../../problems/IM1/FINE-hydrogen-partload-1-168ts.py) | energy system planning, FINE-hydrogen-partload-1-168ts | MILP | 5062 | 337 | 3883 | mixed binary; fixed variables; wide coefficient range (1e+08) | 1444.3844 | match |
| [genx-7_three_zones_w_colocated_VRE_storage-3-24h](../../problems/IM1/genx-7_three_zones_w_colocated_VRE_storage-3-24h.py) | energy system planning, genx-7_three_zones_w_colocated_VRE_storage-3-24h | MILP | 7406 | 267 | 4325 | mixed binary and integer; fixed variables | 443334.43 | match |
| [OEMOF-diesel-genset-nonconvex-investment-1-240ts](../../problems/IM1/OEMOF-diesel-genset-nonconvex-investment-1-240ts.py) | energy system planning, OEMOF-diesel-genset-nonconvex-investment-1-240ts | MILP | 5775 | 240 | 4331 | mixed binary | 1225.361 | not-solved |
| [OEMOF-house-with-nonconvex-investment-1-365ts](../../problems/IM1/OEMOF-house-with-nonconvex-investment-1-365ts.py) | energy system planning, OEMOF-house-with-nonconvex-investment-1-365ts | MILP | 3998 | 364 | 2541 | mixed binary | 10566.886 | match |
| [OEMOF-house-without-nonconvex-investment-1-365ts](../../problems/IM1/OEMOF-house-without-nonconvex-investment-1-365ts.py) | energy system planning, OEMOF-house-without-nonconvex-investment-1-365ts | MILP | 3272 | 362 | 2181 | mixed binary | 5544.6786 | not-solved |
| [OEMOF-offset-diesel-genset-nonconvex-investment-1-8760ts](../../problems/IM1/OEMOF-offset-diesel-genset-nonconvex-investment-1-8760ts.py) | energy system planning, OEMOF-offset-diesel-genset-nonconvex-investment-1-8760ts | MILP | 2871 | 119 | 2153 | mixed binary | 623.7156 | not-solved |
| [pglib_opf_case162_ieee_dtc-162-NA](../../problems/IM1/pglib_opf_case162_ieee_dtc-162-NA.py) | energy system planning, pglib_opf_case162_ieee_dtc-162-NA | MILP | 2446 | 284 | 1867 | mixed binary | 97703.856 | not-solved |
| [SWITCH-3-zone-tiny-3-6ts](../../problems/IM1/SWITCH-3-zone-tiny-3-6ts.py) | energy system planning, SWITCH-3-zone-tiny-3-6ts | MILP | 990 | 2 | 795 | mixed binary; fixed variables; wide coefficient range (2e+06) | 1.2675049e+08 | match |
| [SWITCH-3-zone-toy-3-6ts](../../problems/IM1/SWITCH-3-zone-toy-3-6ts.py) | energy system planning, SWITCH-3-zone-toy-3-6ts | MILP | 1036 | 2 | 775 | mixed binary; fixed variables; wide coefficient range (2e+06) | 1.3473309e+08 | match |
| [SWITCH-3zone-toy-stochastic-PySP-3-6ts](../../problems/IM1/SWITCH-3zone-toy-stochastic-PySP-3-6ts.py) | energy system planning, SWITCH-3zone-toy-stochastic-PySP-3-6ts | MILP | 998 | 2 | 716 | mixed binary; fixed variables; wide coefficient range (2e+06) | 1.3464006e+08 | match |
| [SWITCH-planning-reserves-3-6ts](../../problems/IM1/SWITCH-planning-reserves-3-6ts.py) | energy system planning, SWITCH-planning-reserves-3-6ts | MILP | 1045 | 2 | 784 | mixed binary; fixed variables; wide coefficient range (2e+06) | 1.3590192e+08 | match |
| [SWITCH-retrofits-3-6ts](../../problems/IM1/SWITCH-retrofits-3-6ts.py) | energy system planning, SWITCH-retrofits-3-6ts | MILP | 2588 | 2 | 1597 | mixed binary; fixed variables; wide coefficient range (2e+06) | 1.4040571e+08 | loose |
| [SWITCH-rps-simple-3-6ts](../../problems/IM1/SWITCH-rps-simple-3-6ts.py) | energy system planning, SWITCH-rps-simple-3-6ts | MILP | 1038 | 2 | 777 | mixed binary; fixed variables; wide coefficient range (2e+06) | 1.4034302e+08 | match |
