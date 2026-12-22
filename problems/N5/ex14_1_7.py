"""ex14_1_7

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  26 variables (0 integer), 17 equations, 16 slacks
Model:        10 variables, 17 constraints (1 equalities), 33 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions: exp
Reference:    2.026432708e-06, best known (Gekko with IPOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       ex14_1_7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=10) for _ in range(9)]
    x.append(m.Var(0))
    m.Equation(23.3037*x[1] - x[9] + (1 - x[0]*x[1])*x[2]*(m.exp(x[4]*(0.485 - 0.0052095*x[6] - 0.0285132*x[7])) - 1) <= 28.5132)
    m.Equation(101.779*x[1] - x[9] + (1 - x[0]*x[1])*x[2]*(m.exp(x[4]*(0.752 - 0.0100677*x[6] - 0.1118467*x[7])) - 1) <= 111.8467)
    m.Equation(111.461*x[1] - x[9] + (1 - x[0]*x[1])*x[2]*(m.exp(x[4]*(0.869 - 0.0229274*x[6] - 0.1343884*x[7])) - 1) <= 134.3884)
    m.Equation(191.267*x[1] - x[9] + (1 - x[0]*x[1])*x[2]*(m.exp(x[4]*(0.982 - 0.0202153*x[6] - 0.2114823*x[7])) - 1) <= 211.4823)
    m.Equation(-(23.3037*x[1]) - x[9]
        - (1 - x[0]*x[1])*x[2]*(m.exp(x[4]*(0.485 - 0.0052095*x[6] - 0.0285132*x[7])) - 1) <= -28.5132)
    m.Equation(-(101.779*x[1]) - x[9]
        - (1 - x[0]*x[1])*x[2]*(m.exp(x[4]*(0.752 - 0.0100677*x[6] - 0.1118467*x[7])) - 1) <= -111.8467)
    m.Equation(-(111.461*x[1]) - x[9]
        - (1 - x[0]*x[1])*x[2]*(m.exp(x[4]*(0.869 - 0.0229274*x[6] - 0.1343884*x[7])) - 1) <= -134.3884)
    m.Equation(-(191.267*x[1]) - x[9]
        - (1 - x[0]*x[1])*x[2]*(m.exp(x[4]*(0.982 - 0.0202153*x[6] - 0.2114823*x[7])) - 1) <= -211.4823)
    m.Equation((1 - x[0]*x[1])*x[3]*(m.exp(x[5]*(0.0233037*x[8] - 0.0052095*x[6] + 0.116)) - 1) - 28.5132*x[0] - x[9] <= -23.3037)
    m.Equation((1 - x[0]*x[1])*x[3]*(m.exp(x[5]*(0.101779*x[8] - 0.0100677*x[6] - 0.502)) - 1) - 111.8467*x[0] - x[9] <= -101.779)
    m.Equation((1 - x[0]*x[1])*x[3]*(m.exp(x[5]*(0.111461*x[8] - 0.0229274*x[6] + 0.166)) - 1) - 134.3884*x[0] - x[9] <= -111.461)
    m.Equation((1 - x[0]*x[1])*x[3]*(m.exp(x[5]*(0.191267*x[8] - 0.0202153*x[6] - 0.473)) - 1) - 211.4823*x[0] - x[9] <= -191.267)
    m.Equation(28.5132*x[0] - x[9] - (1 - x[0]*x[1])*x[3]*(m.exp(x[5]*(0.0233037*x[8] - 0.0052095*x[6] + 0.116)) - 1) <= 23.3037)
    m.Equation(111.8467*x[0] - x[9] - (1 - x[0]*x[1])*x[3]*(m.exp(x[5]*(0.101779*x[8] - 0.0100677*x[6] - 0.502)) - 1) <= 101.779)
    m.Equation(134.3884*x[0] - x[9] - (1 - x[0]*x[1])*x[3]*(m.exp(x[5]*(0.111461*x[8] - 0.0229274*x[6] + 0.166)) - 1) <= 111.461)
    m.Equation(211.4823*x[0] - x[9] - (1 - x[0]*x[1])*x[3]*(m.exp(x[5]*(0.191267*x[8] - 0.0202153*x[6] - 0.473)) - 1) <= 191.267)
    m.Equation(x[0]*x[2] - x[1]*x[3] == 0)
    m.Minimize(x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
