"""pool_m_42013_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  53 variables (0 integer), 34 equations, 25 slacks
Model:        28 variables, 34 constraints (9 equalities), 121 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -2200.66338692, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42013_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=36.06))
    x.append(m.Var(0, lb=0, ub=101.023))
    x.append(m.Var(0, lb=0, ub=108.932))
    x.append(m.Var(0, lb=0, ub=214.976))
    x.append(m.Var(2.3755, lb=1.067, ub=3.684))
    x.append(m.Var(2.9215, lb=0.906, ub=4.937))
    x.append(m.Var(2.3755, lb=1.067, ub=3.684))
    x.append(m.Var(2.9215, lb=0.906, ub=4.937))
    x.append(m.Var(2.3755, lb=1.067, ub=3.684))
    x.append(m.Var(2.9215, lb=0.906, ub=4.937))
    x.append(m.Var(0, lb=0, ub=48.3))
    x.append(m.Var(0, lb=0, ub=26.548))
    x.append(m.Var(0, lb=0, ub=48.503))
    x.append(m.Var(0, lb=0, ub=37.609))
    x.append(m.Var(0, lb=0, ub=30.42))
    x.append(m.Var(0, lb=0, ub=34.32))
    x.append(m.Var(0, lb=0, ub=32.708))
    x.append(m.Var(0, lb=0, ub=34.978))
    x.append(m.Var(0, lb=0, ub=33.416))
    x.append(m.Var(0, lb=0, ub=15.434))
    x.append(m.Var(0, lb=0, ub=32.854))
    x.append(m.Var(0, lb=0, ub=22.451))
    x.append(m.Var(0, lb=0, ub=26.671))
    x.append(m.Var(0, lb=0, ub=29.789))
    x.append(m.Var(0, lb=0, ub=39.576))
    x.append(m.Var(0, lb=0, ub=23.641))
    x.append(m.Var(0, lb=0, ub=26.214))
    x.append(m.Var(0, lb=0, ub=31.104))
    m.Equation(1.324*x[10] + 3.137*x[13] + 1.896*x[15] + 3.684*x[18] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(2.203*x[10] + 0.906*x[13] + 3.193*x[15] + 4.719*x[18] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(1.324*x[11] + 1.896*x[16] - x[6]*x[2] == 0)
    m.Equation(2.203*x[11] + 3.193*x[16] - x[7]*x[2] == 0)
    m.Equation(1.324*x[12] + 1.237*x[14] + 1.896*x[17] + 3.684*x[19] + 1.317*x[20] - x[8]*x[3] == 0)
    m.Equation(2.203*x[12] + 3.325*x[14] + 3.193*x[17] + 4.719*x[19] + 2.062*x[20] - x[9]*x[3] == 0)
    m.Equation(x[4]*x[0] - 2.008*x[0] - 0.7709999999999999*x[25] <= 0)
    m.Equation(0.6480000000000001*x[25] - 2.677*x[0] + x[5]*x[0] <= 0)
    m.Equation(x[8]*x[3] - 1.664*x[3] - 0.597*x[22] <= 0)
    m.Equation(1.8910000000000005*x[22] - 3.046*x[3] + x[9]*x[3] <= 0)
    m.Equation(x[4]*x[1] - 2.112*x[1] - 1.0450000000000002*x[23] - 0.7950000000000002*x[27] <= 0)
    m.Equation(2.2580000000000005*x[23] - 2.679*x[1] - 0.617*x[27] + x[5]*x[1] <= 0)
    m.Equation(x[6]*x[2] - 1.469*x[2] - 0.40200000000000014*x[24] <= 0)
    m.Equation(0.9340000000000002*x[24] - 4.003*x[2] + x[7]*x[2] <= 0)
    m.Equation(x[10] + x[11] + x[12] <= 94.851)
    m.Equation(x[13] + x[21] <= 40.416)
    m.Equation(x[22] + x[23] + x[24] <= 69.775)
    m.Equation(x[14] + x[25] + x[26] <= 66.499)
    m.Equation(x[15] + x[16] + x[17] <= 98.932)
    m.Equation(x[18] + x[19] <= 22.748)
    m.Equation(x[20] + x[27] <= 57.024)
    m.Equation(x[0] + x[25] <= 59.987)
    m.Equation(x[3] + x[22] <= 170.241)
    m.Equation(x[21] + x[26] <= 49.942)
    m.Equation(x[1] + x[23] + x[27] <= 116.248)
    m.Equation(x[2] + x[24] <= 83.691)
    m.Equation(x[10] - x[0] - x[1] + x[13] + x[15] + x[18] == 0)
    m.Equation(x[11] - x[2] + x[16] == 0)
    m.Equation(x[12] - x[3] + x[14] + x[17] + x[19] + x[20] == 0)
    m.Equation(x[10] + x[13] + x[15] + x[18] <= 115.516)
    m.Equation(x[11] + x[16] <= 86.995)
    m.Equation(x[12] + x[14] + x[17] + x[19] + x[20] <= 151.42)
    m.Equation(1.496*x[21] - 0.4039999999999999*x[26] <= 0)
    m.Equation(-(2.461*x[21]) - 0.041999999999999815*x[26] <= 0)
    m.Minimize(7.732*x[10] - 12.398*x[0] - 12.04*x[1] - 11.501*x[2] - 11.984*x[3] + 7.732*x[11] + 7.732*x[12]
        + 6.859*x[13] + 6.861*x[14] + 6.745*x[15] + 6.745*x[16] + 6.745*x[17] + 3.775*x[18] + 3.775*x[19]
        + 7.534*x[20] - 4.6579999999999995*x[21] - 6.917*x[22] - 6.972999999999999*x[23]
        - 6.433999999999999*x[24] - 5.537*x[25] - 4.656*x[26] - 4.505999999999999*x[27] + 173.337)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
