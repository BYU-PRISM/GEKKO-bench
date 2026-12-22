"""cresc4

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  This problem consists in finding the crescent of smallest area containing a set of points given
              in the plane
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 8 equations, 8 slacks
Model:        6 variables, 8 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              trigonometric division
Reference:    0.87189753926, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       cresc4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=1e-08))
    x.append(m.Var(2, lb=1))
    x.append(m.Var(0.75, lb=0.39))
    x.append(m.Var(-40))
    x.append(m.Var(5))
    x.append(m.Var(1.5, lb=0, ub=6.2831852))
    m.Equation((x[3] + x[1]*x[0]*m.cos(x[5]) - 1)**2 + (x[4] + x[1]*x[0]*m.sin(x[5]))**2 - (x[0] + x[2])**2 <= 0)
    m.Equation((x[3] + x[1]*x[0]*m.cos(x[5]))**2 + (x[4] + x[1]*x[0]*m.sin(x[5]) - 1)**2 - (x[0] + x[2])**2 <= 0)
    m.Equation((x[3] + x[1]*x[0]*m.cos(x[5]))**2 + (x[4] + x[1]*x[0]*m.sin(x[5]) + 1)**2 - (x[0] + x[2])**2 <= 0)
    m.Equation((x[3] + x[1]*x[0]*m.cos(x[5]) - 0.5)**2 + (x[4] + x[1]*x[0]*m.sin(x[5]))**2 - (x[0] + x[2])**2 <= 0)
    m.Equation((x[3] - 1)**2 + x[4]**2 - (x[1]*x[0] + x[2])**2 >= 0)
    m.Equation(x[3]**2 + (x[4] - 1)**2 - (x[1]*x[0] + x[2])**2 >= 0)
    m.Equation(x[3]**2 + (x[4] + 1)**2 - (x[1]*x[0] + x[2])**2 >= 0)
    m.Equation((x[3] - 0.5)**2 + x[4]**2 - (x[1]*x[0] + x[2])**2 >= 0)
    m.Minimize((x[0] + x[2])**2*m.acos(-(((x[1]*x[0])**2 - (x[1]*x[0] + x[2])**2 + (x[0] + x[2])**2)/(2*((x[0] + x[2])*x[1]*x[0]))))
        - (x[1]*x[0] + x[2])**2*m.acos(((x[1]*x[0])**2 + (x[1]*x[0] + x[2])**2 - (x[0] + x[2])**2)/(2*((x[1]*x[0] + x[2])*x[1]*x[0])))
        + (x[0] + x[2])*x[1]*x[0]*m.sin(m.acos(-(((x[1]*x[0])**2 - (x[1]*x[0] + x[2])**2 + (x[0] + x[2])**2)/(2*((x[0] + x[2])*x[1]*x[0]))))))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
