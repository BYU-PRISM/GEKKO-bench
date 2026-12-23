"""3322

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         QP, maximize
Solver size:  12 variables (0 integer), 3 equations, 0 slacks
Model:        12 variables, 3 constraints (3 equalities), 35 linear or quadratic nonzeros
Features:     convex; equality constraints only; fixed variables; wide coefficient range (2e+08)
Reference:    -0.0153392669536, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3322.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x += [m.Param(0) for _ in range(2)]
    x.append(m.Var(0))
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Param(0))
    x += [m.Var(0, lb=0) for _ in range(8)]
    m.Equation(x[0] + x[1] - x[2] == 1)
    m.Equation(x[6] - x[0] + 2.05180190919353e-05*x[7] + 2.05181177843192e-05*x[8] + 3.42995534290902e-05*x[9]
        + 0.000132194621708021*x[10] + 0.00030220365038542*x[11] + 0.000370124363750065*x[12]
        + 0.000347604032739213*x[13] + 0.000799020940383498*x[14] == 0)
    m.Equation(x[3] + x[4] - x[5] + 1797.35634311114*x[7] - 0.00483858476063246*x[8] + 1377.10573369115*x[9]
        + 2412.49746327259*x[10] + 3309.02687219242*x[11] + 2701.79458025431*x[12]
        + 1268.66054205703*x[13] - 0.188425204796894*x[14] == 0)
    m.Maximize(8.37729885461158e-12*x[8] - 57.1072724509965*x[4] - 999942.892727548*x[5] - 53905.2151686991*x[7]
        - 26325.1652341927*x[9] - 22199.0995786157*x[10] - 10343.8913476677*x[11] - 1159.73839015062*x[12]
        - 0.0825272315620604*x[13] - 5.6953125*x[3]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
