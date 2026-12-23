"""fixed-binary

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  0 variables (0 integer), 0 equations, 0 slacks
Model:        0 variables, 0 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     unconstrained; fixed variables
Reference:    0.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       fixed-binary.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Param(0))
    m.Minimize(-x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
