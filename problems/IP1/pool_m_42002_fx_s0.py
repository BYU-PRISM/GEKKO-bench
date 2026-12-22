"""pool_m_42002_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  58 variables (0 integer), 42 equations, 30 slacks
Model:        28 variables, 42 constraints (12 equalities), 124 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1104.32997383, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42002_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=39.796))
    x.append(m.Var(0, lb=0, ub=31.221))
    x.append(m.Var(0, lb=0, ub=150.465))
    x.append(m.Var(0, lb=0, ub=38.349))
    x.append(m.Var(3.5119999999999996, lb=2.049, ub=4.975))
    x.append(m.Var(2.634, lb=0.781, ub=4.487))
    x.append(m.Var(3.061, lb=1.223, ub=4.899))
    x.append(m.Var(3.5119999999999996, lb=2.049, ub=4.975))
    x.append(m.Var(2.634, lb=0.781, ub=4.487))
    x.append(m.Var(3.061, lb=1.223, ub=4.899))
    x.append(m.Var(3.5119999999999996, lb=2.049, ub=4.975))
    x.append(m.Var(2.634, lb=0.781, ub=4.487))
    x.append(m.Var(3.061, lb=1.223, ub=4.899))
    x.append(m.Var(0, lb=0, ub=24.417))
    x.append(m.Var(0, lb=0, ub=37.261))
    x.append(m.Var(0, lb=0, ub=26.055))
    x.append(m.Var(0, lb=0, ub=28.727))
    x.append(m.Var(0, lb=0, ub=34.359))
    x.append(m.Var(0, lb=0, ub=31.399))
    x.append(m.Var(0, lb=0, ub=22.12))
    x.append(m.Var(0, lb=0, ub=36.25))
    x.append(m.Var(0, lb=0, ub=41.546))
    x.append(m.Var(0, lb=0, ub=20.936))
    x.append(m.Var(0, lb=0, ub=22.324))
    x.append(m.Var(0, lb=0, ub=25.968))
    x.append(m.Var(0, lb=0, ub=16.694))
    x.append(m.Var(0, lb=0, ub=31.361))
    x.append(m.Var(0, lb=0, ub=39.568))
    m.Equation(2.049*x[14] + 2.628*x[15] + 4.965*x[18] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(2.996*x[14] + 1.661*x[15] + 1.939*x[18] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(1.242*x[14] + 2.321*x[15] + 1.223*x[18] - x[6]*(x[0] + x[1]) == 0)
    m.Equation(4.065*x[13] + 2.628*x[16] + 4.965*x[19] + 4.975*x[20] + 2.276*x[21] + 3.337*x[22] - x[7]*x[2] == 0)
    m.Equation(0.781*x[13] + 1.661*x[16] + 1.939*x[19] + 2.089*x[20] + 4.487*x[21] + 4.259*x[22] - x[8]*x[2] == 0)
    m.Equation(4.899*x[13] + 2.321*x[16] + 1.223*x[19] + 1.771*x[20] + 2.685*x[21] + 3.887*x[22] - x[9]*x[2] == 0)
    m.Equation(2.628*x[17] - x[10]*x[3] == 0)
    m.Equation(1.661*x[17] - x[11]*x[3] == 0)
    m.Equation(2.321*x[17] - x[12]*x[3] == 0)
    m.Equation(1.5729999999999995*x[27] - 3.402*x[0] + x[4]*x[0] <= 0)
    m.Equation(x[5]*x[0] - 2.43*x[0] - 0.3410000000000002*x[27] <= 0)
    m.Equation(x[6]*x[0] - 1.871*x[0] - 0.10000000000000009*x[27] <= 0)
    m.Equation(x[4]*x[1] - 3.24*x[1] <= 0)
    m.Equation(x[5]*x[1] - 2.453*x[1] <= 0)
    m.Equation(x[6]*x[1] - 1.665*x[1] <= 0)
    m.Equation(x[7]*x[2] - 3.292*x[2] - 1.2429999999999999*x[24] <= 0)
    m.Equation(0.3420000000000001*x[24] - 2.654*x[2] + x[8]*x[2] <= 0)
    m.Equation(x[9]*x[2] - 2.337*x[2] - 1.0950000000000002*x[24] <= 0)
    m.Equation(0.8549999999999995*x[26] - 4.11*x[3] + x[10]*x[3] <= 0)
    m.Equation(x[11]*x[3] - 2.21*x[3] - 0.2709999999999999*x[26] <= 0)
    m.Equation(x[12]*x[3] - 1.824*x[3] - 0.601*x[26] <= 0)
    m.Equation(x[13] + x[23] <= 23.064)
    m.Equation(x[14] + x[24] + x[25] <= 60.103)
    m.Equation(x[15] + x[16] + x[17] <= 64.779)
    m.Equation(x[18] + x[19] + x[26] <= 34.866)
    m.Equation(x[20] + x[27] <= 47.285)
    m.Equation(x[21] <= 30.328)
    m.Equation(x[22] <= 10.001)
    m.Equation(x[0] + x[27] <= 44.352)
    m.Equation(x[1] <= 22.218)
    m.Equation(x[2] + x[24] <= 141.72)
    m.Equation(x[3] + x[26] <= 42.791)
    m.Equation(x[23] + x[25] <= 14.178)
    m.Equation(x[14] - x[0] - x[1] + x[15] + x[18] == 0)
    m.Equation(x[13] - x[2] + x[16] + x[19] + x[20] + x[21] + x[22] == 0)
    m.Equation(x[17] - x[3] == 0)
    m.Equation(x[14] + x[15] + x[18] <= 72.835)
    m.Equation(x[13] + x[16] + x[19] + x[20] + x[21] + x[22] <= 135.802)
    m.Equation(x[17] <= 22.112)
    m.Equation(-(0.09799999999999986*x[23]) - 2.1140000000000003*x[25] <= 0)
    m.Equation(1.349*x[25] - 0.866*x[23] <= 0)
    m.Equation(1.2799999999999998*x[23] - 2.3770000000000002*x[25] <= 0)
    m.Minimize(5.546*x[13] - 11.117*x[0] - 12.665*x[1] - 10.695*x[2] - 11.722*x[3] + 6.964*x[14] + 6.71*x[15]
        + 6.71*x[16] + 6.71*x[17] + 5.776*x[18] + 5.776*x[19] + 5.221*x[20] + 5.096*x[21] + 4.476*x[22]
        - 4.905*x[23] - 3.731*x[24] - 3.487*x[25] - 5.946*x[26] - 5.896000000000001*x[27] + 235.201)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
