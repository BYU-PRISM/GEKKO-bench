"""pool_m_42003_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  42 variables (0 integer), 31 equations, 22 slacks
Model:        20 variables, 31 constraints (9 equalities), 77 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -804.245535, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42003_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=46.232))
    x.append(m.Var(0, lb=0, ub=27.625))
    x.append(m.Var(0, lb=0, ub=15.386))
    x.append(m.Var(0, lb=0, ub=80.499))
    x.append(m.Var(2.883, lb=1.205, ub=4.561))
    x.append(m.Var(2.517, lb=0.515, ub=4.519))
    x.append(m.Var(2.883, lb=1.205, ub=4.561))
    x.append(m.Var(2.517, lb=0.515, ub=4.519))
    x.append(m.Var(2.883, lb=1.205, ub=4.561))
    x.append(m.Var(2.517, lb=0.515, ub=4.519))
    x.append(m.Var(0, lb=0, ub=37.271))
    x.append(m.Var(0, lb=0, ub=24.134))
    x.append(m.Var(0, lb=0, ub=45.376))
    x.append(m.Var(0, lb=0, ub=25.322))
    x.append(m.Var(0, lb=0, ub=32.849))
    x.append(m.Var(0, lb=0, ub=32.608))
    x.append(m.Var(0, lb=0, ub=29.618))
    x.append(m.Var(0, lb=0, ub=19.324))
    x.append(m.Var(0, lb=0, ub=18.953))
    x.append(m.Var(0, lb=0, ub=26.52))
    m.Equation(1.205*x[13] + 4.561*x[15] - x[4]*x[0] == 0)
    m.Equation(0.515*x[13] + 1.993*x[15] - x[5]*x[0] == 0)
    m.Equation(1.218*x[10] + 3.248*x[14] - x[6]*(x[1] + x[2]) == 0)
    m.Equation(4.094*x[10] + 4.519*x[14] - x[7]*(x[1] + x[2]) == 0)
    m.Equation(1.218*x[11] + 3.608*x[12] + 1.609*x[16] - x[8]*x[3] == 0)
    m.Equation(4.094*x[11] + 3.348*x[12] + 2.08*x[16] - x[9]*x[3] == 0)
    m.Equation(x[6]*x[1] - 1.765*x[1] - 0.5599999999999998*x[18] <= 0)
    m.Equation(x[7]*x[1] - 3.68*x[1] - 3.165*x[18] <= 0)
    m.Equation(x[4]*x[0] - 2.727*x[0] - 2.727*x[2] - 1.509*x[17] + x[6]*x[2] <= 0)
    m.Equation(1.3380000000000005*x[17] - 2.756*x[0] - 2.756*x[2] + x[5]*x[0] + x[7]*x[2] <= 0)
    m.Equation(x[8]*x[3] - 2.534*x[3] <= 0)
    m.Equation(x[9]*x[3] - 3.253*x[3] <= 0)
    m.Equation(x[10] + x[11] + x[17] <= 60.897)
    m.Equation(x[12] <= 29.467)
    m.Equation(x[13] + x[18] <= 21.185)
    m.Equation(x[14] <= 12.488)
    m.Equation(x[15] <= 28.64)
    m.Equation(x[19] <= 12.959)
    m.Equation(x[16] <= 21.784)
    m.Equation(x[1] + x[18] <= 39.296)
    m.Equation(x[19] <= 17.145)
    m.Equation(x[0] + x[2] + x[17] <= 69.019)
    m.Equation(x[3] <= 85.763)
    m.Equation(x[13] - x[0] + x[15] == 0)
    m.Equation(x[10] - x[1] - x[2] + x[14] == 0)
    m.Equation(x[11] - x[3] + x[12] + x[16] == 0)
    m.Equation(x[13] + x[15] <= 47.85)
    m.Equation(x[10] + x[14] <= 33.603)
    m.Equation(x[11] + x[12] + x[16] <= 87.95)
    m.Equation(-(0.06699999999999973*x[19]) <= 0)
    m.Equation(-(0.4630000000000001*x[19]) <= 0)
    m.Minimize(5.964*x[10] - 11.592*x[0] - 11.103*x[1] - 11.592*x[2] - 10.305*x[3] + 5.964*x[11] + 5.013*x[12]
        + 9.684*x[13] + 3.689*x[14] + 4.765*x[15] + 7.352*x[16] - 5.628*x[17] - 1.4190000000000005*x[18]
        - 5.618000000000001*x[19] + 123.368)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
