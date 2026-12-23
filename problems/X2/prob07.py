"""prob07

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  50 variables (0 integer), 36 equations, 35 slacks
Model:        15 variables, 36 constraints (1 equalities), 48 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: division powers
Reference:    154990.2294, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       prob07.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1100.53862181846, lb=0))
    x.append(m.Var(1279.53722102267, lb=0))
    x.append(m.Var(913.955157873337, lb=0))
    x.append(m.Var(913.955157873337, lb=100))
    x.append(m.Var(733.692414545642, lb=100))
    x.append(m.Var(913.955157873337, lb=100))
    x.append(m.Var(1399.16837300491, lb=300))
    x += [m.Var(365.579732331283, lb=300) for _ in range(2)]
    x += [m.Var(459.625873931453, lb=300) for _ in range(2)]
    x.append(m.Var(6.78386433964926, lb=5))
    x.append(m.Var(10.3944267123785, lb=5))
    x.append(m.Var(7.13617632404846, lb=5))
    x.append(m.Var(155153.543657587))
    m.Equation(592*x[0]**0.65 - x[14] + 582*x[1]**0.39 + 1200*x[2]**0.52 + 370*x[6]**0.22 + 250*x[7]**0.4
        + 210*x[8]**0.62 + 250*x[9]**0.4 + 200*x[10]**0.83 <= 0)
    m.Equation(400000*x[11]/x[3] + 300000*x[12]/x[4] + 100000*x[13]/x[5] <= 8000)
    m.Equation(1.2*x[3]/x[6] - x[11] <= 0)
    m.Equation(1.2*x[3]/x[7] - x[11] <= 0)
    m.Equation(1.2*x[3]/x[8] - x[11] <= 0)
    m.Equation(1.4*x[3]/x[9] - x[11] <= 0)
    m.Equation(1.4*x[3]/x[10] - x[11] <= 0)
    m.Equation(1.5*x[4]/x[6] - x[12] <= 0)
    m.Equation(1.5*x[4]/x[7] - x[12] <= 0)
    m.Equation(1.5*x[4]/x[8] - x[12] <= 0)
    m.Equation(1.5*x[4]/x[10] - x[12] <= 0)
    m.Equation(1.1*x[5]/x[6] - x[13] <= 0)
    m.Equation(1.1*x[5]/x[7] - x[13] <= 0)
    m.Equation(1.1*x[5]/x[8] - x[13] <= 0)
    m.Equation(1.2*x[5]/x[9] - x[13] <= 0)
    m.Equation(1.2*x[5]/x[10] - x[13] <= 0)
    m.Equation(1.2*x[3]/x[6] - x[11] + 1.2*x[3]/x[7] <= -3)
    m.Equation(1.2*x[3]/x[8] - x[11] + 1.4*x[3]/x[9] <= -1)
    m.Equation(1.4*x[3]/x[10] - x[11] <= -4)
    m.Equation(1.5*x[4]/x[6] - x[12] + 1.5*x[4]/x[7] <= -6)
    m.Equation(1.5*x[4]/x[10] - x[12] <= -8)
    m.Equation(1.1*x[5]/x[6] - x[13] + 1.1*x[5]/x[7] <= -2)
    m.Equation(1.1*x[5]/x[8] - x[13] + 1.2*x[5]/x[9] <= -2)
    m.Equation(1.2*x[5]/x[10] - x[13] <= -4)
    m.Equation(x[0] - 1.2*x[3] >= 0)
    m.Equation(x[0] - 1.5*x[4] >= 0)
    m.Equation(x[0] - 1.1*x[5] >= 0)
    m.Equation(x[1] - 1.4*x[3] >= 0)
    m.Equation(x[1] - 1.2*x[5] >= 0)
    m.Equation(x[2] - x[3] >= 0)
    m.Equation(x[2] - x[4] >= 0)
    m.Equation(x[2] - x[5] >= 0)
    m.Equation(x[7] - x[8] <= 0)
    m.Equation(x[9] - x[10] <= 0)
    m.Equation(x[7] - x[10] <= 0)
    m.Equation(x[8] - x[7] == 0)
    m.Minimize(x[14])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
