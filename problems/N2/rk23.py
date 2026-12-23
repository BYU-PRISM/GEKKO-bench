"""rk23

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Find coefficients for an embedded pair of explicit 2nd and 3rd order Runge Kutta Method such
              that the leading term in the local truncation error is minimized
Type:         NLP, minimize
Solver size:  17 variables (0 integer), 11 equations, 0 slacks
Model:        17 variables, 11 constraints (11 equalities), 23 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints
Reference:    0.0833332858373, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       rk23.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(0.5))
    x.append(m.Var(0.25))
    x.append(m.Var(0.5))
    x.append(m.Var(0))
    x.append(m.Var(0.16666666666666666))
    x.append(m.Var(0.6666666666666666))
    x.append(m.Var(1))
    x.append(m.Var(0.25))
    x.append(m.Var(0.5))
    x.append(m.Var(0.16666666666666666))
    x += [m.Var(0, lb=0) for _ in range(6)]
    m.Equation(x[3]*x[0] + x[4]*x[1] == 0.5)
    m.Equation(x[5]*x[0] + x[6]*x[1] == 0.5)
    m.Equation(x[5]*x[0]**2 + x[6]*x[1]**2 == 0.3333333333333333)
    m.Equation(x[6]*x[2]*x[0] == 0.16666666666666666)
    m.Equation(x[11] - x[14] + 4*(x[5]*x[0]**3) + 4*(x[6]*x[1]**3) == 1)
    m.Equation(x[13] - x[14] + 8*(x[6]*x[1]*x[2]*x[0]) == 1)
    m.Equation(x[15] - x[16] + 12*(x[6]*x[2]*x[0]**2) == 1)
    m.Equation(x[7] - x[0] == 0)
    m.Equation(x[2] - x[1] + x[8] == 0)
    m.Equation(x[3] + x[4] + x[9] == 1)
    m.Equation(x[5] + x[6] + x[10] == 1)
    m.Minimize(x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
