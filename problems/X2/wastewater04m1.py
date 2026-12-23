"""wastewater04m1

Set:          X2, MINLPLib
Application:  Waste Water Treatment
Type:         NLP, minimize
Solver size:  29 variables (0 integer), 21 equations, 6 slacks
Model:        23 variables, 21 constraints (15 equalities), 57 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    89.83606557, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       wastewater04m1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(23)]
    m.Equation(100*x[18] + 15*x[20] + x[8]*x[4] + x[10]*x[6] - x[14]*x[0] == 0)
    m.Equation(20*x[18] + 200*x[20] + x[8]*x[5] + x[10]*x[7] - x[14]*x[1] == 0)
    m.Equation(100*x[19] + 15*x[21] + x[9]*x[4] + x[11]*x[6] - x[15]*x[2] == 0)
    m.Equation(20*x[19] + 200*x[21] + x[9]*x[5] + x[11]*x[7] - x[15]*x[3] == 0)
    m.Equation(100*x[16] + 15*x[17] - 10*x[22] + x[12]*x[4] + x[13]*x[6] <= 0)
    m.Equation(20*x[16] + 200*x[17] - 10*x[22] + x[12]*x[5] + x[13]*x[7] <= 0)
    m.Equation(-x[16] - x[18] - x[19] == -40)
    m.Equation(-x[17] - x[20] - x[21] == -40)
    m.Equation(x[14] - x[8] - x[10] - x[18] - x[20] == 0)
    m.Equation(x[15] - x[9] - x[11] - x[19] - x[21] == 0)
    m.Equation(x[14] - x[8] - x[9] - x[12] == 0)
    m.Equation(x[15] - x[10] - x[11] - x[13] == 0)
    m.Equation(x[22] - x[12] - x[13] - x[16] - x[17] == 0)
    m.Equation(x[0] <= 200)
    m.Equation(x[1] <= 200)
    m.Equation(x[2] <= 200)
    m.Equation(x[3] <= 200)
    m.Equation(x[4] - 0.05*x[0] == 0)
    m.Equation(x[5] - x[1] == 0)
    m.Equation(x[6] - x[2] == 0)
    m.Equation(x[7] - 0.024*x[3] == 0)
    m.Minimize(x[14] + x[15])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
