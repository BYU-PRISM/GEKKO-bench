"""pool_m_42006_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  47 variables (0 integer), 31 equations, 22 slacks
Model:        25 variables, 31 constraints (9 equalities), 105 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1402.701729, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42006_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=59.393))
    x.append(m.Var(0, lb=0, ub=50.347))
    x.append(m.Var(0, lb=0, ub=129.848))
    x.append(m.Var(0, lb=0, ub=39.8))
    x.append(m.Var(0, lb=0, ub=92.32))
    x.append(m.Var(1.9425000000000001, lb=0.548, ub=3.337))
    x.append(m.Var(2.8975, lb=1.18, ub=4.615))
    x.append(m.Var(1.9425000000000001, lb=0.548, ub=3.337))
    x.append(m.Var(2.8975, lb=1.18, ub=4.615))
    x.append(m.Var(1.9425000000000001, lb=0.548, ub=3.337))
    x.append(m.Var(2.8975, lb=1.18, ub=4.615))
    x.append(m.Var(0, lb=0, ub=48.643))
    x.append(m.Var(0, lb=0, ub=36.626))
    x.append(m.Var(0, lb=0, ub=25.572))
    x.append(m.Var(0, lb=0, ub=37.138))
    x.append(m.Var(0, lb=0, ub=31.892))
    x.append(m.Var(0, lb=0, ub=38.452))
    x.append(m.Var(0, lb=0, ub=33.865))
    x.append(m.Var(0, lb=0, ub=34.66))
    x.append(m.Var(0, lb=0, ub=21.668))
    x.append(m.Var(0, lb=0, ub=29.372))
    x.append(m.Var(0, lb=0, ub=36.723))
    x.append(m.Var(0, lb=0, ub=19.968))
    x.append(m.Var(0, lb=0, ub=34.616))
    x.append(m.Var(0, lb=0, ub=15.571))
    m.Equation(2.143*x[12] + 3.337*x[15] + 0.73*x[17] + 1.668*x[19] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(2.674*x[12] + 3.842*x[15] + 1.18*x[17] + 2.878*x[19] - x[6]*(x[0] + x[1]) == 0)
    m.Equation(1.802*x[11] + 2.143*x[13] + 0.548*x[14] - x[7]*(x[2] + x[3]) == 0)
    m.Equation(2.065*x[11] + 2.674*x[13] + 3.624*x[14] - x[8]*(x[2] + x[3]) == 0)
    m.Equation(3.337*x[16] + 0.692*x[18] + 1.668*x[20] - x[9]*x[4] == 0)
    m.Equation(3.842*x[16] + 4.615*x[18] + 2.878*x[20] - x[10]*x[4] == 0)
    m.Equation(x[5]*x[0] - 1.762*x[0] - 1.762*x[2] - 1.032*x[21] + x[7]*x[2] <= 0)
    m.Equation(x[6]*x[0] - 3.069*x[0] - 3.069*x[2] - 1.889*x[21] + x[8]*x[2] <= 0)
    m.Equation(x[9]*x[4] - 1.878*x[4] - 1.186*x[22] <= 0)
    m.Equation(0.6059999999999999*x[22] - 4.009*x[4] + x[10]*x[4] <= 0)
    m.Equation(x[5]*x[1] - 1.327*x[1] - 0.635*x[23] <= 0)
    m.Equation(0.895*x[23] - 3.72*x[1] + x[6]*x[1] <= 0)
    m.Equation(x[7]*x[3] - 1.296*x[3] - 0.6040000000000001*x[24] <= 0)
    m.Equation(1.04*x[24] - 3.575*x[3] + x[8]*x[3] <= 0)
    m.Equation(x[11] <= 54.603)
    m.Equation(x[12] + x[13] <= 51.333)
    m.Equation(x[14] <= 28.901)
    m.Equation(x[15] + x[16] <= 42.521)
    m.Equation(x[17] + x[21] <= 27.818)
    m.Equation(x[18] + x[22] + x[23] + x[24] <= 80.814)
    m.Equation(x[19] + x[20] <= 54.503)
    m.Equation(x[0] + x[2] + x[21] <= 154.583)
    m.Equation(x[4] + x[22] <= 99.309)
    m.Equation(x[1] + x[23] <= 52.814)
    m.Equation(x[3] + x[24] <= 23.23)
    m.Equation(x[12] - x[0] - x[1] + x[15] + x[17] + x[19] == 0)
    m.Equation(x[11] - x[2] - x[3] + x[13] + x[14] == 0)
    m.Equation(x[16] - x[4] + x[18] + x[20] == 0)
    m.Equation(x[12] + x[15] + x[17] + x[19] <= 83.247)
    m.Equation(x[11] + x[13] + x[14] <= 97.377)
    m.Equation(x[16] + x[18] + x[20] <= 93.107)
    m.Minimize(7.567*x[11] - 12.032*x[0] - 12.097*x[1] - 12.032*x[2] - 12.132*x[3] - 10.198*x[4] + 6.687*x[12]
        + 6.687*x[13] + 7.129*x[14] + 4.938*x[15] + 4.938*x[16] + 9.691*x[17] + 5.796*x[18] + 6.689*x[19]
        + 6.689*x[20] - 2.3409999999999993*x[21] - 4.402*x[22] - 6.300999999999999*x[23]
        - 6.335999999999999*x[24] + 194.963)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
