"""prolog

Set:          X2, MINLPLib
Application:  Market Equilibrium
Type:         NLP, minimize
Solver size:  42 variables (0 integer), 22 equations, 22 slacks
Model:        20 variables, 22 constraints (0 equalities), 114 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -6.77034258842e-05, best known (Gekko with IPOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       prolog.nl
Also in:      N5/prolog
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5942, lb=0.2))
    x.append(m.Var(1.31077, lb=0.2))
    x.append(m.Var(352, lb=0))
    x.append(m.Var(430, lb=0))
    x.append(m.Var(222, lb=0))
    x.append(m.Var(292, lb=0))
    x.append(m.Var(1.6167, lb=0.2))
    x += [m.Var(0.130670360422406, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(9)]
    x.append(m.Var(500.14934, lb=0))
    x.append(m.Var(638.25084, lb=0))
    m.Equation(x[2]*x[0] - x[18] + x[4]*x[1] <= 0)
    m.Equation(x[3]*x[0] - x[19] + x[5]*x[1] <= 0)
    m.Equation(x[2] + x[3] - 0.94*x[9] - 0.94*x[10] - 0.94*x[11] + 0.244*x[15] + 0.244*x[16] + 0.244*x[17] <= 0)
    m.Equation(0.064*x[9] + 0.064*x[10] + 0.064*x[11] - 0.58*x[12] - 0.58*x[13] - 0.58*x[14] + 0.172*x[15]
        + 0.172*x[16] + 0.172*x[17] <= 0)
    m.Equation(x[4] + x[5] + 0.048*x[9] + 0.048*x[10] + 0.048*x[11] + 0.247*x[12] + 0.247*x[13] + 0.247*x[14]
        - 0.916*x[15] - 0.916*x[16] - 0.916*x[17] <= 0)
    m.Equation(x[9] + 1.2*x[10] + 0.8*x[11] + 2*x[12] + 1.8*x[13] + 2.4*x[14] + 3*x[15] + 2.7*x[16] + 3.2*x[17] <= 3712)
    m.Equation(2*x[9] + 1.8*x[10] + 2.2*x[11] + 3*x[12] + 3.5*x[13] + 2.3*x[14] + 3*x[15] + 3.2*x[16] + 2.7*x[17] <= 5000)
    m.Equation(356.474947137148*x[0] + 53.7083537310174*x[1] + x[2] - 0.564264890180399*x[18] <= 352)
    m.Equation(339.983422262764*x[0] + 43.5418249774113*x[1] + x[3] - 0.405939876920766*x[19] <= 430)
    m.Equation(106.946746119538*x[0] + 145.018955433089*x[1] + x[4] - 0.507117039797071*x[18] <= 222)
    m.Equation(173.929713444361*x[0] + 203.031384299627*x[1] + x[5] - 0.578889145413521*x[19] <= 292)
    m.Equation(x[18] - 3340.8*x[7] - 500*x[8] <= 0)
    m.Equation(x[19] - 371.2*x[7] - 4500*x[8] <= 0)
    m.Equation(0.94*x[0] - 0.048*x[1] - 0.064*x[6] - x[7] - 2*x[8] <= 0)
    m.Equation(0.94*x[0] - 0.048*x[1] - 0.064*x[6] - 1.2*x[7] - 1.8*x[8] <= 0)
    m.Equation(0.94*x[0] - 0.048*x[1] - 0.064*x[6] - 0.8*x[7] - 2.2*x[8] <= 0)
    m.Equation(0.58*x[6] - 0.247*x[1] - 2*x[7] - 3*x[8] <= 0)
    m.Equation(0.58*x[6] - 0.247*x[1] - 1.8*x[7] - 3.5*x[8] <= 0)
    m.Equation(0.58*x[6] - 0.247*x[1] - 2.4*x[7] - 2.3*x[8] <= 0)
    m.Equation(0.916*x[1] - 0.244*x[0] - 0.172*x[6] - 3*x[7] - 3*x[8] <= 0)
    m.Equation(0.916*x[1] - 0.244*x[0] - 0.172*x[6] - 2.7*x[7] - 3.2*x[8] <= 0)
    m.Equation(0.916*x[1] - 0.244*x[0] - 0.172*x[6] - 3.2*x[7] - 2.7*x[8] <= 0)
    m.Minimize(3712*x[7] + 5000*x[8] - x[2]*x[0] - x[3]*x[0] - x[4]*x[1] - x[5]*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
