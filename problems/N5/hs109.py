"""hs109

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  nonlinear programming test problem
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 19 equations, 6 slacks
Model:        9 variables, 19 constraints (13 equalities), 19 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions:
              trigonometric; two-sided rows
Reference:    5326.85132296, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs109.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(9)]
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
    m.Equation(x[0] >= 0)
    m.Equation(x[1] >= 0)
    r0 = m.Var(0, lb=-0.55, ub=0.55)
    m.Equation(r0 == x[2])
    r1 = m.Var(0, lb=-0.55, ub=0.55)
    m.Equation(r1 == x[3])
    r2 = m.Var(196, lb=196, ub=252)
    m.Equation(r2 == x[4])
    r3 = m.Var(196, lb=196, ub=252)
    m.Equation(r3 == x[5])
    r4 = m.Var(196, lb=196, ub=252)
    m.Equation(r4 == x[6])
    r5 = m.Var(0, lb=-400, ub=800)
    m.Equation(r5 == x[7])
    r6 = m.Var(0, lb=-400, ub=800)
    m.Equation(r6 == x[8])
    m.Minimize(3*x[0] + 2*x[1] + 1e-06*x[0]**3 + 5.22074e-07*x[1]**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
