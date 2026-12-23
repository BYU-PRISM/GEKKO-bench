"""robot

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  This program solves the displacement optimization problem in REDUNDANT ROBOTS. A redundant robot
              is one which has more links than the dimensions it moves in
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 9 equations, 0 slacks
Model:        14 variables, 9 constraints (9 equalities), 7 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric
Reference:    5.46284121814, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       robot.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(14)]
    m.Equation(m.cos(x[0]) + m.cos(x[1]) + m.cos(x[2]) + m.cos(x[3]) + m.cos(x[4]) + m.cos(x[5]) + 0.5*m.cos(x[6]) == 4)
    m.Equation(m.sin(x[0]) + m.sin(x[1]) + m.sin(x[2]) + m.sin(x[3]) + m.sin(x[4]) + m.sin(x[5]) + 0.5*m.sin(x[6]) == 4)
    m.Equation(x[7] == 0)
    m.Equation(x[8] == 0)
    m.Equation(x[9] == 0)
    m.Equation(x[10] == 0)
    m.Equation(x[11] == 0)
    m.Equation(x[12] == 0)
    m.Equation(x[13] == 0)
    m.Minimize((x[0] - x[7])**2 + (x[1] - x[8])**2 + (x[2] - x[9])**2 + (x[3] - x[10])**2 + (x[4] - x[11])**2
        + (x[5] - x[12])**2 + (x[6] - x[13])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
