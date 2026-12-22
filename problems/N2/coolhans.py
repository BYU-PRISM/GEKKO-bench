"""coolhans

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  problem arising from the analysis of a Cooley-Hansen economy with loglinear approximation. The
              problem is to solve the matrix equation
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 9 equations, 0 slacks
Model:        9 variables, 9 constraints (9 equalities), 27 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints; wide
              coefficient range (1e+10)
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       coolhans.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(9)]
    d0 = m.Intermediate((1.3725e-07*x[0] + 937.62*x[3] - 42.207*x[6])*x[0] + (1.3725e-07*x[1] + 937.62*x[4] - 42.207*x[7])*x[3]
        + (1.3725e-07*x[2] + 937.62*x[5] - 42.207*x[8])*x[6])
    d1 = m.Intermediate((1.3725e-07*x[0] + 937.62*x[3] - 42.207*x[6])*x[1] + (1.3725e-07*x[1] + 937.62*x[4] - 42.207*x[7])*x[4]
        + (1.3725e-07*x[2] + 937.62*x[5] - 42.207*x[8])*x[7])
    d2 = m.Intermediate((1.3725e-07*x[0] + 937.62*x[3] - 42.207*x[6])*x[2] + (1.3725e-07*x[1] + 937.62*x[4] - 42.207*x[7])*x[5]
        + (1.3725e-07*x[2] + 937.62*x[5] - 42.207*x[8])*x[8])
    m.Equation(1.388e-07*x[0] - 1886*x[3] + 42.362*x[6] + d0 == 0)
    m.Equation(1.388e-07*x[1] - 1886*x[4] + 42.362*x[7] + d1 == -948.21)
    m.Equation(1.388e-07*x[2] - 1886*x[5] + 42.362*x[8] + d2 == 0)
    m.Equation(0.0060893*x[0] - 44.292*x[3] + 2.0011*x[6] == 0)
    m.Equation(0.0060893*x[1] - 44.292*x[4] + 2.0011*x[7] == -44.792)
    m.Equation(0.0060893*x[2] - 44.292*x[5] + 2.0011*x[8] == 0)
    m.Equation(42.362*x[3] - 1.3877e-07*x[0] - 2.0705*x[6] == 0)
    m.Equation(42.362*x[4] - 1.3877e-07*x[1] - 2.0705*x[7] == 42.684)
    m.Equation(42.362*x[5] - 1.3877e-07*x[2] - 2.0705*x[8] == 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
