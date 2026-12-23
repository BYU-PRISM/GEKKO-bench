"""wind-fac

Set:          X5, MacMINLP
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  15 variables (3 integer), 14 equations, 0 slacks
Model:        15 variables, 14 constraints (14 equalities), 18 linear or quadratic nonzeros
Features:     convexity not established; mixed integer; equality constraints only; quadratic constraints;
              nonlinear constraints; functions: trigonometric division
Reference:    0.254487298336, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       wind-fac.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1.5))
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(8)]
    x.append(m.Var(0, lb=1, ub=10, integer=integer))
    x += [m.Var(0, lb=1, integer=integer) for _ in range(2)]
    x.append(m.Var(0))
    x.append(m.Var(0, lb=0.8))
    m.Equation(x[0] - 12.566370616/x[11] == 0)
    m.Equation(x[2] - m.sin(x[10]*x[0]/2)/(x[10]*m.sin(x[0]/2)) == 0)
    m.Equation(x[5] - m.sin(3.141592654*x[12]/(2*x[1])) == 0)
    m.Equation(x[14] - x[5]*x[2] == 0)
    m.Equation(x[3] - m.sin(3*(x[10]*x[0])/2)/(x[10]*m.sin(3*x[0]/2)) == 0)
    m.Equation(x[6] - m.sin(9.424777962*x[12]/(2*x[1])) == 0)
    m.Equation(x[8] - x[6]*x[3] == 0)
    m.Equation(x[4] - m.sin(5*(x[10]*x[0])/2)/(x[10]*m.sin(5*x[0]/2)) == 0)
    m.Equation(x[7] - m.sin(15.70796327*x[12]/(2*x[1])) == 0)
    m.Equation(x[9] - x[7]*x[4] == 0)
    m.Equation(x[13] - x[9]*x[9] - x[8]*x[8] == 0)
    m.Equation(x[11] - 12*x[10] == 0)
    m.Equation(x[1] - 0.25*x[11] == 0)
    m.Equation(x[12] - x[1] == -1)
    m.Minimize(x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
