"""pool_l_43001_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  84 variables (0 integer), 54 equations, 39 slacks
Model:        45 variables, 54 constraints (15 equalities), 190 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -3421.315254, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_l_43001_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=55.344))
    x.append(m.Var(0, lb=0, ub=64.086))
    x.append(m.Var(0, lb=0, ub=151.363))
    x.append(m.Var(0, lb=0, ub=77.862))
    x.append(m.Var(0, lb=0, ub=143.438))
    x.append(m.Var(0, lb=0, ub=27.18))
    x.append(m.Var(0, lb=0, ub=66.525))
    x.append(m.Var(2.9869999999999997, lb=1.095, ub=4.879))
    x.append(m.Var(3.1855, lb=1.54, ub=4.831))
    x.append(m.Var(2.9869999999999997, lb=1.095, ub=4.879))
    x.append(m.Var(3.1855, lb=1.54, ub=4.831))
    x.append(m.Var(2.9869999999999997, lb=1.095, ub=4.879))
    x.append(m.Var(3.1855, lb=1.54, ub=4.831))
    x.append(m.Var(2.9869999999999997, lb=1.095, ub=4.879))
    x.append(m.Var(3.1855, lb=1.54, ub=4.831))
    x.append(m.Var(2.9869999999999997, lb=1.095, ub=4.879))
    x.append(m.Var(3.1855, lb=1.54, ub=4.831))
    x.append(m.Var(0, lb=0, ub=44.471))
    x.append(m.Var(0, lb=0, ub=31.258))
    x.append(m.Var(0, lb=0, ub=32.642))
    x.append(m.Var(0, lb=0, ub=46.376))
    x.append(m.Var(0, lb=0, ub=36.548))
    x.append(m.Var(0, lb=0, ub=49.048))
    x.append(m.Var(0, lb=0, ub=37.896))
    x.append(m.Var(0, lb=0, ub=25.612))
    x.append(m.Var(0, lb=0, ub=27.856))
    x.append(m.Var(0, lb=0, ub=40.843))
    x.append(m.Var(0, lb=0, ub=38.767))
    x.append(m.Var(0, lb=0, ub=29.271))
    x.append(m.Var(0, lb=0, ub=23.396))
    x.append(m.Var(0, lb=0, ub=50.616))
    x.append(m.Var(0, lb=0, ub=51.197))
    x.append(m.Var(0, lb=0, ub=34.24))
    x.append(m.Var(0, lb=0, ub=36.214))
    x.append(m.Var(0, lb=0, ub=30.597))
    x.append(m.Var(0, lb=0, ub=39.072))
    x.append(m.Var(0, lb=0, ub=35.408))
    x.append(m.Var(0, lb=0, ub=24.097))
    x.append(m.Var(0, lb=0, ub=28.112))
    x.append(m.Var(0, lb=0, ub=16.111))
    x.append(m.Var(0, lb=0, ub=22.604))
    x.append(m.Var(0, lb=0, ub=35.054))
    x.append(m.Var(0, lb=0, ub=18.615))
    x.append(m.Var(0, lb=0, ub=34.738))
    x.append(m.Var(0, lb=0, ub=15.329))
    m.Equation(2.585*x[17] + 2.396*x[27] - x[7]*(x[0] + x[1]) == 0)
    m.Equation(4.73*x[17] + 3.137*x[27] - x[8]*(x[0] + x[1]) == 0)
    m.Equation(3.528*x[20] + 4.118*x[24] + 2.29*x[26] + 2.396*x[28] - x[9]*x[2] == 0)
    m.Equation(2.823*x[20] + 4.831*x[24] + 4.619*x[26] + 3.137*x[28] - x[10]*x[2] == 0)
    m.Equation(3.528*x[21] + 1.952*x[23] + 2.361*x[29] - x[11]*x[3] == 0)
    m.Equation(2.823*x[21] + 3.546*x[23] + 2.761*x[29] - x[12]*x[3] == 0)
    m.Equation(3.528*x[22] + 4.118*x[25] + 1.095*x[30] - x[13]*x[4] == 0)
    m.Equation(2.823*x[22] + 4.831*x[25] + 1.54*x[30] - x[14]*x[4] == 0)
    m.Equation(2.585*x[18] + 1.487*x[19] + 1.095*x[31] - x[15]*(x[5] + x[6]) == 0)
    m.Equation(4.73*x[18] + 3.447*x[19] + 1.54*x[31] - x[16]*(x[5] + x[6]) == 0)
    m.Equation(0.8820000000000001*x[40] - 3.236*x[4] + x[13]*x[4] <= 0)
    m.Equation(1.3420000000000005*x[40] - 3.489*x[4] + x[14]*x[4] <= 0)
    m.Equation(1.7799999999999994*x[35] - 3.099*x[0] - 3.099*x[5] + x[7]*x[0] + x[15]*x[5] <= 0)
    m.Equation(x[8]*x[0] - 3.872*x[0] - 3.872*x[5] - 1.9009999999999998*x[35] + x[16]*x[5] <= 0)
    m.Equation(x[11]*x[3] - 2.985*x[3] - 1.4979999999999998*x[33] <= 0)
    m.Equation(x[12]*x[3] - 3.67*x[3] - 0.22299999999999986*x[33] <= 0)
    m.Equation(2.1419999999999995*x[36] - 2.737*x[6] - 0.15200000000000014*x[32] - 0.44700000000000006*x[42]
        + x[15]*x[6] <= 0)
    m.Equation(1.4040000000000004*x[32] - 3.326*x[6] - 1.355*x[36] + 1.2929999999999997*x[42] + x[16]*x[6] <= 0)
    m.Equation(2.0929999999999995*x[37] - 2.786*x[1] + x[7]*x[1] <= 0)
    m.Equation(x[8]*x[1] - 3.747*x[1] - 1.7759999999999998*x[37] <= 0)
    m.Equation(x[9]*x[2] - 2.942*x[2] - 0.9900000000000002*x[39] <= 0)
    m.Equation(x[10]*x[2] - 3.693*x[2] - 0.14700000000000024*x[39] <= 0)
    m.Equation(x[17] + x[18] + x[32] <= 109.653)
    m.Equation(x[19] + x[33] <= 48.882)
    m.Equation(x[20] + x[21] + x[22] <= 122.128)
    m.Equation(x[34] + x[35] + x[36] + x[37] <= 99.369)
    m.Equation(x[23] + x[38] + x[39] <= 75.736)
    m.Equation(x[24] + x[25] + x[40] <= 66.025)
    m.Equation(x[26] + x[41] + x[42] <= 88.237)
    m.Equation(x[27] + x[28] + x[43] + x[44] <= 115.814)
    m.Equation(x[29] <= 10.001)
    m.Equation(x[30] + x[31] <= 70.395)
    m.Equation(x[4] + x[40] <= 128.329)
    m.Equation(x[34] + x[38] + x[41] + x[43] <= 122.406)
    m.Equation(x[44] <= 22.011)
    m.Equation(x[0] + x[5] + x[35] <= 93.526)
    m.Equation(x[3] + x[33] <= 201.041)
    m.Equation(x[6] + x[32] + x[36] + x[42] <= 140.918)
    m.Equation(x[1] + x[37] <= 47.57)
    m.Equation(x[2] + x[39] <= 144.703)
    m.Equation(x[17] - x[0] - x[1] + x[27] == 0)
    m.Equation(x[20] - x[2] + x[24] + x[26] + x[28] == 0)
    m.Equation(x[21] - x[3] + x[23] + x[29] == 0)
    m.Equation(x[22] - x[4] + x[25] + x[30] == 0)
    m.Equation(x[18] - x[5] - x[6] + x[19] + x[31] == 0)
    m.Equation(x[17] + x[27] <= 115.453)
    m.Equation(x[20] + x[24] + x[26] + x[28] <= 138.927)
    m.Equation(x[21] + x[23] + x[29] <= 106.122)
    m.Equation(x[22] + x[25] + x[30] <= 215.103)
    m.Equation(x[18] + x[19] + x[31] <= 99.159)
    m.Equation(1.9389999999999996*x[34] - 0.988*x[38] - 0.6499999999999999*x[41] - 0.544*x[43] <= 0)
    m.Equation(0.09799999999999986*x[38] - 1.4769999999999999*x[34] + 1.1709999999999998*x[41]
        - 0.31099999999999994*x[43] <= 0)
    m.Equation(-(0.6640000000000001*x[44]) <= 0)
    m.Equation(-(0.8319999999999999*x[44]) <= 0)
    m.Minimize(4.488*x[17] - 10.724*x[0] - 10.023*x[1] - 9.92*x[2] - 9.679*x[3] - 10.786*x[4] - 10.724*x[5]
        - 10.084*x[6] + 4.488*x[18] + 6.774*x[19] + 5.127*x[20] + 5.127*x[21] + 5.127*x[22] + 5.919*x[23]
        + 3.065*x[24] + 3.065*x[25] + 4.675*x[26] + 6.267*x[27] + 6.267*x[28] + 6.751*x[29] + 8.427*x[30]
        + 8.427*x[31] - 5.595999999999999*x[32] - 2.9050000000000002*x[33] - 5.216*x[34] - 5.972*x[35]
        - 5.332*x[36] - 5.271*x[37] - 4.049*x[38] - 4.001*x[39] - 7.721*x[40] - 5.293*x[41] - 5.409*x[42]
        - 3.7009999999999996*x[43] - 3.021*x[44] + 388.71)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
