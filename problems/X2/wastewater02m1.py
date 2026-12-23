"""wastewater02m1

Set:          X2, MINLPLib
Application:  Waste Water Treatment
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 14 equations, 3 slacks
Model:        19 variables, 14 constraints (11 equalities), 44 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    130.7025443, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       wastewater02m1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(19)]
    m.Equation(400*x[14] + 800*x[16] + x[4]*x[2] + x[6]*x[3] - x[10]*x[0] == 0)
    m.Equation(400*x[15] + 800*x[17] + x[5]*x[2] + x[7]*x[3] - x[11]*x[1] == 0)
    m.Equation(400*x[12] + 800*x[13] - 10*x[18] + x[8]*x[2] + x[9]*x[3] <= 0)
    m.Equation(-x[12] - x[14] - x[15] == -60)
    m.Equation(-x[13] - x[16] - x[17] == -20)
    m.Equation(x[10] - x[4] - x[6] - x[14] - x[16] == 0)
    m.Equation(x[11] - x[5] - x[7] - x[15] - x[17] == 0)
    m.Equation(x[10] - x[4] - x[5] - x[8] == 0)
    m.Equation(x[11] - x[6] - x[7] - x[9] == 0)
    m.Equation(x[18] - x[8] - x[9] - x[12] - x[13] == 0)
    m.Equation(x[0] <= 200)
    m.Equation(x[1] <= 1000)
    m.Equation(x[2] - 0.01*x[0] == 0)
    m.Equation(x[3] - 0.2*x[1] == 0)
    m.Minimize(x[10] + x[11])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
