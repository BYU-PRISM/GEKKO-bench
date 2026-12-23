"""hs112

Set:          N1, Hock-Schittkowski
Application:  chemical equilibrium problem involving 3 linear equality constraints
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 3 equations, 0 slacks
Model:        10 variables, 3 constraints (3 equalities), 14 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -47.7610908694, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs112.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1, lb=1e-06) for _ in range(10)]
    m.Equation(x[0] + 2*x[1] + 2*x[2] + x[5] + x[9] == 2)
    m.Equation(x[3] + 2*x[4] + x[5] + x[6] == 1)
    m.Equation(x[2] + x[6] + x[7] + 2*x[8] + x[9] == 1)
    m.Minimize(x[0]*(m.log(x[0]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 6.089)
        + x[1]*(m.log(x[1]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 17.164)
        + x[2]*(m.log(x[2]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 34.054)
        + x[3]*(m.log(x[3]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 5.914)
        + x[4]*(m.log(x[4]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 24.721)
        + x[5]*(m.log(x[5]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 14.986)
        + x[6]*(m.log(x[6]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 24.1)
        + x[7]*(m.log(x[7]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 10.708)
        + x[8]*(m.log(x[8]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 26.662)
        + x[9]*(m.log(x[9]/(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])) - 22.179))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
