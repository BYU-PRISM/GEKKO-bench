"""pool_l_43019_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  85 variables (0 integer), 54 equations, 39 slacks
Model:        46 variables, 54 constraints (15 equalities), 196 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -2771.502036, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_l_43019_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=57.014))
    x.append(m.Var(0, lb=0, ub=42.628))
    x.append(m.Var(0, lb=0, ub=38.42))
    x.append(m.Var(0, lb=0, ub=79.64))
    x.append(m.Var(0, lb=0, ub=48.644))
    x.append(m.Var(0, lb=0, ub=45.624))
    x.append(m.Var(0, lb=0, ub=19.702))
    x.append(m.Var(0, lb=0, ub=35.047))
    x.append(m.Var(0, lb=0, ub=56.863))
    x.append(m.Var(0, lb=0, ub=39.844))
    x.append(m.Var(0, lb=0, ub=39.262))
    x.append(m.Var(2.9240000000000004, lb=1.102, ub=4.746))
    x.append(m.Var(2.476, lb=0.506, ub=4.446))
    x.append(m.Var(2.9240000000000004, lb=1.102, ub=4.746))
    x.append(m.Var(2.476, lb=0.506, ub=4.446))
    x.append(m.Var(2.9240000000000004, lb=1.102, ub=4.746))
    x.append(m.Var(2.476, lb=0.506, ub=4.446))
    x.append(m.Var(2.9240000000000004, lb=1.102, ub=4.746))
    x.append(m.Var(2.476, lb=0.506, ub=4.446))
    x.append(m.Var(2.9240000000000004, lb=1.102, ub=4.746))
    x.append(m.Var(2.476, lb=0.506, ub=4.446))
    x.append(m.Var(0, lb=0, ub=28.798))
    x.append(m.Var(0, lb=0, ub=41.709))
    x.append(m.Var(0, lb=0, ub=31.712))
    x.append(m.Var(0, lb=0, ub=34.589))
    x.append(m.Var(0, lb=0, ub=16.943))
    x.append(m.Var(0, lb=0, ub=24.437))
    x.append(m.Var(0, lb=0, ub=28.626))
    x.append(m.Var(0, lb=0, ub=33.094))
    x.append(m.Var(0, lb=0, ub=39.919))
    x.append(m.Var(0, lb=0, ub=35.62))
    x.append(m.Var(0, lb=0, ub=31.74))
    x.append(m.Var(0, lb=0, ub=42.538))
    x.append(m.Var(0, lb=0, ub=38.075))
    x.append(m.Var(0, lb=0, ub=23.629))
    x.append(m.Var(0, lb=0, ub=38.192))
    x.append(m.Var(0, lb=0, ub=36.927))
    x.append(m.Var(0, lb=0, ub=30.678))
    x.append(m.Var(0, lb=0, ub=20.963))
    x.append(m.Var(0, lb=0, ub=15.711))
    x.append(m.Var(0, lb=0, ub=19.683))
    x.append(m.Var(0, lb=0, ub=37.082))
    x.append(m.Var(0, lb=0, ub=19.086))
    x.append(m.Var(0, lb=0, ub=16.905))
    x.append(m.Var(0, lb=0, ub=39.633))
    x.append(m.Var(0, lb=0, ub=21.749))
    m.Equation(3.8*x[22] + 2.389*x[25] + 1.102*x[34] - x[11]*(x[0] + x[1]) == 0)
    m.Equation(3.231*x[22] + 2.764*x[25] + 3.196*x[34] - x[12]*(x[0] + x[1]) == 0)
    m.Equation(4.746*x[23] + 4.33*x[30] + 3.985*x[31] - x[13]*(x[2] + x[3]) == 0)
    m.Equation(0.688*x[23] + 0.506*x[30] + 1.682*x[31] - x[14]*(x[2] + x[3]) == 0)
    m.Equation(4.746*x[24] + 4.425*x[27] + 3.985*x[32] + 1.102*x[35] - x[15]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(0.688*x[24] + 0.759*x[27] + 1.682*x[32] + 3.196*x[35] - x[16]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(2.97*x[21] + 2.423*x[28] + 3.985*x[33] + 1.102*x[36] - x[17]*(x[7] + x[8]) == 0)
    m.Equation(1.861*x[21] + 1.963*x[28] + 1.682*x[33] + 3.196*x[36] - x[18]*(x[7] + x[8]) == 0)
    m.Equation(2.389*x[26] + 2.423*x[29] - x[19]*(x[9] + x[10]) == 0)
    m.Equation(2.764*x[26] + 1.963*x[29] - x[20]*(x[9] + x[10]) == 0)
    m.Equation(1.2490000000000006*x[40] - 3.497*x[7] - 0.43500000000000005*x[41] + x[17]*x[7] <= 0)
    m.Equation(2.3669999999999995*x[41] - 2.079*x[7] - 1.3910000000000002*x[40] + x[18]*x[7] <= 0)
    m.Equation(1.0140000000000002*x[44] - 3.316*x[0] - 3.316*x[9] + x[11]*x[0] + x[19]*x[9] <= 0)
    m.Equation(x[12]*x[0] - 2.293*x[0] - 2.293*x[9] - 1.7870000000000001*x[44] + x[20]*x[9] <= 0)
    m.Equation(x[15]*x[4] - 3.98*x[4] <= 0)
    m.Equation(x[16]*x[4] - 1.619*x[4] <= 0)
    m.Equation(x[15]*x[5] - 4.114*x[5] <= 0)
    m.Equation(x[16]*x[5] - 1.553*x[5] <= 0)
    m.Equation(x[11]*x[1] - 3.772*x[1] - 3.772*x[2] + x[13]*x[2] <= 0)
    m.Equation(x[12]*x[1] - 2.06*x[1] - 2.06*x[2] + x[14]*x[2] <= 0)
    m.Equation(x[13]*x[3] - 3.851*x[3] - 3.851*x[10] - 0.8809999999999998*x[37] - 0.051000000000000156*x[38]
        + x[19]*x[10] <= 0)
    m.Equation(0.02499999999999991*x[37] - 1.836*x[3] - 1.836*x[10] + 1.3949999999999998*x[38] + x[14]*x[3]
        + x[20]*x[10] <= 0)
    m.Equation(x[15]*x[6] - 4.202*x[6] - 1.779*x[43] - 0.21700000000000008*x[45] <= 0)
    m.Equation(0.2570000000000001*x[43] - 1.706*x[6] - 0.02400000000000002*x[45] + x[16]*x[6] <= 0)
    m.Equation(0.79*x[39] - 3.01*x[8] - 0.621*x[42] + x[17]*x[8] <= 0)
    m.Equation(0.7769999999999997*x[39] - 2.454*x[8] + 0.3099999999999996*x[42] + x[18]*x[8] <= 0)
    m.Equation(x[21] + x[37] <= 61.851)
    m.Equation(x[22] + x[38] + x[39] <= 73.735)
    m.Equation(x[23] + x[24] + x[40] <= 56.301)
    m.Equation(x[41] <= 10.001)
    m.Equation(x[25] + x[26] + x[42] <= 55.809)
    m.Equation(x[27] <= 21.66)
    m.Equation(x[28] + x[29] + x[43] <= 63.892)
    m.Equation(x[30] + x[44] <= 74.626)
    m.Equation(x[31] + x[32] + x[33] + x[45] <= 129.226)
    m.Equation(x[34] + x[35] + x[36] <= 30.095)
    m.Equation(x[7] + x[40] + x[41] <= 58.802)
    m.Equation(x[0] + x[9] + x[44] <= 119.944)
    m.Equation(x[4] <= 51.672)
    m.Equation(x[5] <= 71.185)
    m.Equation(x[1] + x[2] <= 31.547)
    m.Equation(x[3] + x[10] + x[37] + x[38] <= 163.623)
    m.Equation(x[6] + x[43] + x[45] <= 31.578)
    m.Equation(x[8] + x[39] + x[42] <= 90.797)
    m.Equation(x[22] - x[0] - x[1] + x[25] + x[34] == 0)
    m.Equation(x[23] - x[2] - x[3] + x[30] + x[31] == 0)
    m.Equation(x[24] - x[4] - x[5] - x[6] + x[27] + x[32] + x[35] == 0)
    m.Equation(x[21] - x[7] - x[8] + x[28] + x[33] + x[36] == 0)
    m.Equation(x[26] - x[9] - x[10] + x[29] == 0)
    m.Equation(x[22] + x[25] + x[34] <= 149.956)
    m.Equation(x[23] + x[30] + x[31] <= 120.458)
    m.Equation(x[24] + x[27] + x[32] + x[35] <= 87.056)
    m.Equation(x[21] + x[28] + x[33] + x[36] <= 91.529)
    m.Equation(x[26] + x[29] <= 64.355)
    m.Minimize(6.92*x[21] - 11.37*x[0] - 11.416*x[1] - 11.416*x[2] - 12.25*x[3] - 11.804*x[4] - 10.798*x[5]
        - 11.207*x[6] - 11.801*x[7] - 12.287*x[8] - 11.37*x[9] - 12.25*x[10] + 4.501*x[22] + 6.533*x[23]
        + 6.533*x[24] + 6.726*x[25] + 6.726*x[26] + 6.317*x[27] + 6.959*x[28] + 6.959*x[29] + 6.694*x[30]
        + 6.264*x[31] + 6.264*x[32] + 6.264*x[33] + 7.429*x[34] + 7.429*x[35] + 7.429*x[36] - 5.33*x[37]
        - 7.749*x[38] - 7.7860000000000005*x[39] - 5.268*x[40] - 7.097*x[41] - 5.561000000000001*x[42]
        - 4.248000000000001*x[43] - 4.675999999999999*x[44] - 4.9430000000000005*x[45] + 369.396)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
