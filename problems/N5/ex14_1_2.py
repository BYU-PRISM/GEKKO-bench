"""ex14_1_2

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 9 equations, 8 slacks
Model:        6 variables, 9 constraints (1 equalities), 29 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; wide coefficient range (9e+07)
Reference:    -9.90999253029e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex14_1_2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.0001, lb=0.0001, ub=100) for _ in range(5)]
    x.append(m.Var(0))
    m.Equation(x[0] - 3*x[4] + x[0]*x[1] == 0)
    m.Equation(x[0] + 4.4975e-07*x[1] - 10*x[4] - x[5] + 2.8845e-06*x[1]**2 + 2*(x[0]*x[1])
        + 0.000545176668613029*(x[1]*x[2]) + 3.40735417883143e-05*(x[1]*x[3]) + x[1]*x[2]**2 <= 0)
    m.Equation(10*x[4] - x[0] - 4.4975e-07*x[1] - x[5] - 2.8845e-06*x[1]**2 - 2*(x[0]*x[1])
        - 0.000545176668613029*(x[1]*x[2]) - 3.40735417883143e-05*(x[1]*x[3]) - x[1]*x[2]**2 <= 0)
    m.Equation(0.000410621754172864*x[2] - 8*x[4] - x[5] + 0.386*x[2]**2 + 0.000545176668613029*(x[1]*x[2])
        + 2*(x[1]*x[2]**2) <= 0)
    m.Equation(8*x[4] - 0.000410621754172864*x[2] - x[5] - 0.386*x[2]**2 - 0.000545176668613029*(x[1]*x[2])
        - 2*(x[1]*x[2]**2) <= 0)
    m.Equation(2*x[3]**2 - 40*x[4] - x[5] + 3.40735417883143e-05*(x[1]*x[3]) <= 0)
    m.Equation(40*x[4] - x[5] - 2*x[3]**2 - 3.40735417883143e-05*(x[1]*x[3]) <= 0)
    m.Equation(x[0] + 4.4975e-07*x[1] + 0.000410621754172864*x[2] - x[5] + 9.615e-07*x[1]**2 + 0.193*x[2]**2 + x[3]**2
        + x[0]*x[1] + 0.000545176668613029*(x[1]*x[2]) + 3.40735417883143e-05*(x[1]*x[3]) + x[1]*x[2]**2 <= 1)
    m.Equation(-x[0] - 4.4975e-07*x[1] - 0.000410621754172864*x[2] - x[5] - 9.615e-07*x[1]**2 - 0.193*x[2]**2
        - x[3]**2 - x[0]*x[1] - 0.000545176668613029*(x[1]*x[2]) - 3.40735417883143e-05*(x[1]*x[3])
        - x[1]*x[2]**2 <= -1)
    m.Minimize(x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
