"""odfits

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple Origin/Destination matrix fit using a minimum entropy approach
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 6 equations, 0 slacks
Model:        10 variables, 6 constraints (6 equalities), 25 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log
Reference:    -2380.02677438, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       odfits.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(90, lb=0.1))
    x.append(m.Var(450, lb=0.1))
    x.append(m.Var(360, lb=0.1))
    x.append(m.Var(1, lb=0.1))
    x.append(m.Var(100, lb=0.1))
    x.append(m.Var(500, lb=0.1))
    x.append(m.Var(400, lb=0.1))
    x.append(m.Var(1100, lb=0.1))
    x.append(m.Var(600, lb=0.1))
    x.append(m.Var(700, lb=0.1))
    m.Equation(x[0] - x[4] == 0)
    m.Equation(x[1] - x[5] == 0)
    m.Equation(x[2] - x[6] == 0)
    m.Equation(x[1] + x[2] + x[3] - x[7] == 0)
    m.Equation(x[2] + x[3] - x[8] == 0)
    m.Equation(x[3] - x[9] == 0)
    m.Minimize(0.5*(x[0]*m.log(x[0]/90)) - 0.5*x[0] - 0.5*x[1] - 0.5*x[2] - 0.2*x[3] - 0.6666666666666666*x[4]
        - 0.6666666666666666*x[5] - 0.6666666666666666*x[6] - 0.6666666666666666*x[7]
        - 0.6666666666666666*x[8] - 0.6666666666666666*x[9] + 0.5*(x[1]*m.log(x[1]/450))
        + 0.5*(x[2]*m.log(x[2]/360)) + 0.2*(x[3]*m.log(x[3])) + 0.6666666666666666*(x[4]*m.log(x[4]/100))
        + 0.6666666666666666*(x[5]*m.log(x[5]/500)) + 0.6666666666666666*(x[6]*m.log(x[6]/400))
        + 0.6666666666666666*(x[7]*m.log(x[7]/1100)) + 0.6666666666666666*(x[8]*m.log(x[8]/600))
        + 0.6666666666666666*(x[9]*m.log(x[9]/700)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
