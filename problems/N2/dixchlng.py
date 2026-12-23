"""dixchlng

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  constrained problem set as a challenge for SQP methods by L.C.W. Dixon at the APMOD91 Conference
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 5 equations, 0 slacks
Model:        10 variables, 5 constraints (5 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints
Reference:    652.407566577, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       dixchlng.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-2))
    x.append(m.Var(-0.5))
    x.append(m.Var(3))
    x.append(m.Var(0.33333))
    x.append(m.Var(-4))
    x.append(m.Var(-0.25))
    x.append(m.Var(5))
    x.append(m.Var(0.2))
    x.append(m.Var(-6))
    x.append(m.Var(-0.16667))
    m.Equation(x[0]*x[1] == 1)
    m.Equation(x[0]*x[1]*x[2]*x[3] == 1)
    m.Equation(x[0]*x[1]*x[2]*x[3]*x[4]*x[5] == 1)
    m.Equation(x[0]*x[1]*x[2]*x[3]*x[4]*x[5]*x[6]*x[7] == 1)
    m.Equation(x[0]*x[1]*x[2]*x[3]*x[4]*x[5]*x[6]*x[7]*x[8]*x[9] == 1)
    m.Minimize(100*(x[1] - x[0]**2)**2 + 100*(x[2] - x[1]**2)**2 + 100*(x[3] - x[2]**2)**2 + 100*(x[4] - x[3]**2)**2
        + 100*(x[5] - x[4]**2)**2 + 100*(x[6] - x[5]**2)**2 + 100*(x[7] - x[6]**2)**2 + (x[0] - 1)**2
        + (x[1] - 1)**2 + (x[2] - 1)**2 + (x[3] - 1)**2 + (x[4] - 1)**2 + (x[5] - 1)**2 + (x[6] - 1)**2
        + 90*(x[3] - x[2]**2)**2 + 90*(x[4] - x[3]**2)**2 + 90*(x[5] - x[4]**2)**2
        + 90*(x[6] - x[5]**2)**2 + 90*(x[7] - x[6]**2)**2 + 90*(x[8] - x[7]**2)**2
        + 90*(x[9] - x[8]**2)**2 + (x[2] - 1)**2 + (x[3] - 1)**2 + (x[4] - 1)**2 + (x[5] - 1)**2
        + (x[6] - 1)**2 + (x[7] - 1)**2 + (x[8] - 1)**2 + 10.1*(x[1] - 1)**2 + 10.1*(x[2] - 1)**2
        + 10.1*(x[3] - 1)**2 + 10.1*(x[4] - 1)**2 + 10.1*(x[5] - 1)**2 + 10.1*(x[6] - 1)**2
        + 10.1*(x[7] - 1)**2 + 10.1*(x[3] - 1)**2 + 10.1*(x[4] - 1)**2 + 10.1*(x[5] - 1)**2
        + 10.1*(x[6] - 1)**2 + 10.1*(x[7] - 1)**2 + 10.1*(x[8] - 1)**2 + 10.1*(x[9] - 1)**2
        + 19.8*((x[1] - 1)*(x[3] - 1)) + 19.8*((x[2] - 1)*(x[4] - 1)) + 19.8*((x[3] - 1)*(x[5] - 1))
        + 19.8*((x[4] - 1)*(x[6] - 1)) + 19.8*((x[5] - 1)*(x[7] - 1)) + 19.8*((x[6] - 1)*(x[8] - 1))
        + 19.8*((x[7] - 1)*(x[9] - 1)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
