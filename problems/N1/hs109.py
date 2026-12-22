"""hs109

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 109 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  13 variables (0 integer), 10 equations, 4 slacks
Model:        9 variables, 10 constraints (6 equalities), 10 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions:
              trigonometric
Reference:    5326.85132296, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs109.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=-0.55, ub=0.55) for _ in range(2)]
    x += [m.Var(0, lb=196, ub=252) for _ in range(3)]
    x += [m.Var(0, lb=-400, ub=800) for _ in range(2)]
    m.Equation(-x[7]**2 - x[0]**2 >= -2250000)
    m.Equation(-x[8]**2 - x[1]**2 >= -2250000)
    m.Equation(x[4]*x[5]*m.sin(-x[2] - 0.25) - 50.176*x[0] + x[4]*x[6]*m.sin(-x[3] - 0.25)
        + 0.4948079185090459*x[4]**2 == -20070.4)
    m.Equation(x[4]*x[5]*m.sin(x[2] - 0.25) - 50.176*x[1] + x[5]*x[6]*m.sin(x[2] - x[3] - 0.25)
        + 0.4948079185090459*x[5]**2 == -20070.4)
    m.Equation(x[4]*x[6]*m.sin(x[3] - 0.25) + x[5]*x[6]*m.sin(x[3] - x[2] - 0.25) + 0.4948079185090459*x[6]**2 == -44244.143104)
    m.Equation(50.176*x[7] + x[4]*x[5]*m.cos(-x[2] - 0.25) + x[4]*x[6]*m.cos(-x[3] - 0.25)
        - 1.9378248434212895*x[4]**2 + 0.0377975808*x[4]**2 == 10035.2)
    m.Equation(50.176*x[8] + x[4]*x[5]*m.cos(x[2] - 0.25) + x[5]*x[6]*m.cos(x[2] - x[3] - 0.25)
        - 1.9378248434212895*x[5]**2 + 0.0377975808*x[5]**2 == 10035.2)
    m.Equation(x[4]*x[6]*m.cos(x[3] - 0.25) + x[5]*x[6]*m.cos(x[3] - x[2] - 0.25) - 1.9378248434212895*x[6]**2
        + 0.0377975808*x[6]**2 == -1150.937088)
    m.Equation(x[3] - x[2] >= -0.55)
    m.Equation(x[2] - x[3] >= -0.55)
    m.Minimize(3*x[0] + 2*x[1] + 1e-06*x[0]**3 + 5.22074e-07*x[1]**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
