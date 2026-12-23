"""kowalik

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  standard test function
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    0.00030747599325, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       kowalik.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.42, lb=0, ub=0.42) for _ in range(4)]
    m.Minimize((0.1957 - x[0]*(4*x[1] + 16)/(4*x[2] + x[3] + 16))**2
        + (0.1947 - x[0]*(2*x[1] + 4)/(2*x[2] + x[3] + 4))**2
        + (0.1735 - x[0]*(x[1] + 1)/(x[2] + x[3] + 1))**2
        + (0.16 - x[0]*(0.5*x[1] + 0.25)/(0.5*x[2] + x[3] + 0.25))**2
        + (0.0844 - x[0]*(0.25*x[1] + 0.0625)/(0.25*x[2] + x[3] + 0.0625))**2
        + (0.0627 - x[0]*(0.16666666666666666*x[1] + 0.027777777777777776)/(0.16666666666666666*x[2] + x[3] + 0.027777777777777776))**2
        + (0.0456 - x[0]*(0.125*x[1] + 0.015625)/(0.125*x[2] + x[3] + 0.015625))**2
        + (0.0342 - x[0]*(0.1*x[1] + 0.010000000000000002)/(0.1*x[2] + x[3] + 0.010000000000000002))**2
        + (0.0323 - x[0]*(0.08333333333333333*x[1] + 0.006944444444444444)/(0.08333333333333333*x[2] + x[3] + 0.006944444444444444))**2
        + (0.0235 - x[0]*(0.07142857142857142*x[1] + 0.00510204081632653)/(0.07142857142857142*x[2] + x[3] + 0.00510204081632653))**2
        + (0.0246 - x[0]*(0.0625*x[1] + 0.00390625)/(0.0625*x[2] + x[3] + 0.00390625))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
