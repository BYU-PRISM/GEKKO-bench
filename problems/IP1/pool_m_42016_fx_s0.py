"""pool_m_42016_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  57 variables (0 integer), 42 equations, 30 slacks
Model:        27 variables, 42 constraints (12 equalities), 115 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1090.56161155, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42016_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=38.025))
    x.append(m.Var(0, lb=0, ub=33.68))
    x.append(m.Var(0, lb=0, ub=60.674))
    x.append(m.Var(0, lb=0, ub=20.851))
    x.append(m.Var(0, lb=0, ub=92.917))
    x.append(m.Var(3.599, lb=2.24, ub=4.958))
    x.append(m.Var(2.651, lb=0.672, ub=4.63))
    x.append(m.Var(2.614, lb=0.822, ub=4.406))
    x.append(m.Var(3.599, lb=2.24, ub=4.958))
    x.append(m.Var(2.651, lb=0.672, ub=4.63))
    x.append(m.Var(2.614, lb=0.822, ub=4.406))
    x.append(m.Var(3.599, lb=2.24, ub=4.958))
    x.append(m.Var(2.651, lb=0.672, ub=4.63))
    x.append(m.Var(2.614, lb=0.822, ub=4.406))
    x.append(m.Var(0, lb=0, ub=23.298))
    x.append(m.Var(0, lb=0, ub=24.752))
    x.append(m.Var(0, lb=0, ub=32.522))
    x.append(m.Var(0, lb=0, ub=36.963))
    x.append(m.Var(0, lb=0, ub=39.561))
    x.append(m.Var(0, lb=0, ub=29.18))
    x.append(m.Var(0, lb=0, ub=39.717))
    x.append(m.Var(0, lb=0, ub=43.35))
    x.append(m.Var(0, lb=0, ub=29.498))
    x.append(m.Var(0, lb=0, ub=46.608))
    x.append(m.Var(0, lb=0, ub=32.932))
    x.append(m.Var(0, lb=0, ub=38.102))
    x.append(m.Var(0, lb=0, ub=32.014))
    m.Equation(2.431*x[20] + 4.125*x[22] - x[5]*x[0] == 0)
    m.Equation(4.344*x[20] + 4.2*x[22] - x[6]*x[0] == 0)
    m.Equation(0.822*x[20] + 4.406*x[22] - x[7]*x[0] == 0)
    m.Equation(2.431*x[21] + 2.24*x[23] + 4.958*x[24] - x[8]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(4.344*x[21] + 2.679*x[23] + 4.549*x[24] - x[9]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(0.822*x[21] + 1.46*x[23] + 1.754*x[24] - x[10]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(4.958*x[25] + 4.431*x[26] - x[11]*x[4] == 0)
    m.Equation(4.549*x[25] + 4.63*x[26] - x[12]*x[4] == 0)
    m.Equation(1.754*x[25] + 2.632*x[26] - x[13]*x[4] == 0)
    m.Equation(0.7829999999999999*x[19] - 3.648*x[1] - 0.621*x[15] + x[8]*x[1] <= 0)
    m.Equation(1.149*x[19] - 3.481*x[1] - 2.8089999999999997*x[15] + x[9]*x[1] <= 0)
    m.Equation(0.7990000000000002*x[19] - 1.833*x[1] - 0.8260000000000001*x[15] + x[10]*x[1] <= 0)
    m.Equation(x[8]*x[2] - 3.468*x[2] - 0.44099999999999984*x[16] <= 0)
    m.Equation(x[9]*x[2] - 3.761*x[2] - 3.089*x[16] <= 0)
    m.Equation(x[10]*x[2] - 1.458*x[2] - 0.45100000000000007*x[16] <= 0)
    m.Equation(x[8]*x[3] - 2.977*x[3] - 0.7369999999999997*x[18] <= 0)
    m.Equation(x[9]*x[3] - 3.52*x[3] - 0.8410000000000002*x[18] <= 0)
    m.Equation(0.11099999999999999*x[18] - 1.349*x[3] + x[10]*x[3] <= 0)
    m.Equation(x[5]*x[0] - 3.88*x[0] - 3.88*x[4] - 0.8529999999999998*x[17] + x[11]*x[4] <= 0)
    m.Equation(x[6]*x[0] - 3.731*x[0] - 3.731*x[4] - 3.0589999999999997*x[17] + x[12]*x[4] <= 0)
    m.Equation(x[7]*x[0] - 1.89*x[0] - 1.89*x[4] - 0.883*x[17] + x[13]*x[4] <= 0)
    m.Equation(x[14] <= 18.219)
    m.Equation(x[20] + x[21] <= 54.048)
    m.Equation(x[22] <= 11.865)
    m.Equation(x[15] + x[16] + x[17] <= 43.401)
    m.Equation(x[18] + x[23] <= 42.675)
    m.Equation(x[24] + x[25] <= 49.836)
    m.Equation(x[19] + x[26] <= 31.46)
    m.Equation(x[14] <= 15.046)
    m.Equation(x[1] + x[15] + x[19] <= 35.358)
    m.Equation(x[2] + x[16] <= 71.082)
    m.Equation(x[3] + x[18] <= 29.963)
    m.Equation(x[0] + x[4] + x[17] <= 89.837)
    m.Equation(x[20] - x[0] + x[22] == 0)
    m.Equation(x[21] - x[1] - x[2] - x[3] + x[23] + x[24] == 0)
    m.Equation(x[25] - x[4] + x[26] == 0)
    m.Equation(x[20] + x[22] <= 37.742)
    m.Equation(x[21] + x[23] + x[24] <= 90.518)
    m.Equation(x[25] + x[26] <= 69.617)
    m.Equation(-(0.08499999999999996*x[14]) <= 0)
    m.Equation(-(0.847*x[14]) <= 0)
    m.Equation(-(0.19300000000000006*x[14]) <= 0)
    m.Minimize(6.805*x[20] - 11.502*x[0] - 10.235*x[1] - 11.738*x[2] - 11.612*x[3] - 11.502*x[4] - 4.132*x[14]
        - 2.547999999999999*x[15] - 4.050999999999999*x[16] - 3.8150000000000004*x[17] - 4.831*x[18]
        - 5.973*x[19] + 6.805*x[21] + 3.669*x[22] + 6.781*x[23] + 4.476*x[24] + 4.476*x[25] + 4.262*x[26] + 208.53300000000002)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
