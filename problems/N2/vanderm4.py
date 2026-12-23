"""vanderm4

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear equation problem, subject to monotonicity constraints. The Jacobian is a dense
              Vandermonde matrix
Type:         NLP, minimize
Solver size:  17 variables (0 integer), 17 equations, 8 slacks
Model:        9 variables, 17 constraints (9 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; no objective (feasibility); quadratic constraints; nonlinear constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       vanderm4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(0.1111111111111111))
    x.append(m.Var(0.2222222222222222))
    x.append(m.Var(0.3333333333333333))
    x.append(m.Var(0.4444444444444444))
    x.append(m.Var(0.5555555555555556))
    x.append(m.Var(0.6666666666666666))
    x.append(m.Var(0.7777777777777778))
    x.append(m.Var(0.8888888888888888))
    m.Equation((x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] - 1.99609375)**2 == 0)
    m.Equation((x[0]**2 + x[1]**2 + x[2]**2 + x[3]**2 + x[4]**2 + x[5]**2 + x[6]**2 + x[7]**2 + x[8]**2 - 1.3333282470703125)**2 == 0)
    m.Equation((x[0]**3 + x[1]**3 + x[2]**3 + x[3]**3 + x[4]**3 + x[5]**3 + x[6]**3 + x[7]**3 + x[8]**3 - 1.1428571343421936)**2 == 0)
    m.Equation((x[0]**4 + x[1]**4 + x[2]**4 + x[3]**4 + x[4]**4 + x[5]**4 + x[6]**4 + x[7]**4 + x[8]**4 - 1.0666666666511446)**2 == 0)
    m.Equation((x[0]**5 + x[1]**5 + x[2]**5 + x[3]**5 + x[4]**5 + x[5]**5 + x[6]**5 + x[7]**5 + x[8]**5 - 1.0322580645160997)**2 == 0)
    m.Equation((x[0]**6 + x[1]**6 + x[2]**6 + x[3]**6 + x[4]**6 + x[5]**6 + x[6]**6 + x[7]**6 + x[8]**6 - 1.0158730158730158)**2 == 0)
    m.Equation((x[0]**7 + x[1]**7 + x[2]**7 + x[3]**7 + x[4]**7 + x[5]**7 + x[6]**7 + x[7]**7 + x[8]**7 - 1.0078740157480315)**2 == 0)
    m.Equation((x[0]**8 + x[1]**8 + x[2]**8 + x[3]**8 + x[4]**8 + x[5]**8 + x[6]**8 + x[7]**8 + x[8]**8 - 1.003921568627451)**2 == 0)
    m.Equation((x[0]**9 + x[1]**9 + x[2]**9 + x[3]**9 + x[4]**9 + x[5]**9 + x[6]**9 + x[7]**9 + x[8]**9 - 1.0019569471624266)**2 == 0)
    m.Equation(x[1] - x[0] >= 0)
    m.Equation(x[2] - x[1] >= 0)
    m.Equation(x[3] - x[2] >= 0)
    m.Equation(x[4] - x[3] >= 0)
    m.Equation(x[5] - x[4] >= 0)
    m.Equation(x[6] - x[5] >= 0)
    m.Equation(x[7] - x[6] >= 0)
    m.Equation(x[8] - x[7] >= 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
