"""pool_m_42020

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  118 variables (29 integer), 63 equations, 54 slacks
Model:        64 variables, 63 constraints (9 equalities), 247 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1035.80713695, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42020.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=39.216))
    x.append(m.Var(0, lb=0, ub=79.279))
    x.append(m.Var(0, lb=0, ub=56.385))
    x.append(m.Var(0, lb=0, ub=24.714))
    x.append(m.Var(0, lb=0, ub=33.612))
    x.append(m.Var(0, lb=0, ub=35.478))
    x.append(m.Var(0, lb=0, ub=21.842))
    x.append(m.Var(0, lb=0, ub=23.56))
    x.append(m.Var(0, lb=0, ub=34.181))
    x.append(m.Var(2.702, lb=0.927, ub=4.477))
    x.append(m.Var(3.518, lb=2.141, ub=4.895))
    x.append(m.Var(2.702, lb=0.927, ub=4.477))
    x.append(m.Var(3.518, lb=2.141, ub=4.895))
    x.append(m.Var(2.702, lb=0.927, ub=4.477))
    x.append(m.Var(3.518, lb=2.141, ub=4.895))
    x.append(m.Var(0, lb=0, ub=27.603))
    x.append(m.Var(0, lb=0, ub=29.425))
    x.append(m.Var(0, lb=0, ub=34.445))
    x.append(m.Var(0, lb=0, ub=25.759))
    x.append(m.Var(0, lb=0, ub=20.746))
    x.append(m.Var(0, lb=0, ub=44.41))
    x.append(m.Var(0, lb=0, ub=28.391))
    x.append(m.Var(0, lb=0, ub=36.007))
    x.append(m.Var(0, lb=0, ub=37.751))
    x.append(m.Var(0, lb=0, ub=16.211))
    x.append(m.Var(0, lb=0, ub=32.984))
    x.append(m.Var(0, lb=0, ub=36.212))
    x.append(m.Var(0, lb=0, ub=21.747))
    x.append(m.Var(0, lb=0, ub=34.418))
    x.append(m.Var(0, lb=0, ub=18.971))
    x.append(m.Var(0, lb=0, ub=35.483))
    x.append(m.Var(0, lb=0, ub=29.133))
    x.append(m.Var(0, lb=0, ub=30.557))
    x.append(m.Var(0, lb=0, ub=17.787))
    x.append(m.Var(0, lb=0, ub=20.5))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(29)]
    m.Equation(2.916*x[15] + 4.477*x[17] + 2.582*x[20] + 3.114*x[22] + 3.102*x[23] + 0.927*x[25] + 2.102*x[28]
        - x[9]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(4.492*x[15] + 2.141*x[17] + 2.678*x[20] + 2.744*x[22] + 2.935*x[23] + 3.937*x[25] + 4.895*x[28]
        - x[10]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(4.477*x[18] + 0.927*x[26] - x[11]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(2.141*x[18] + 3.937*x[26] - x[12]*(x[3] + x[4] + x[5]) == 0)
    m.Equation(2.916*x[16] + 4.477*x[19] + 2.582*x[21] + 3.102*x[24] + 0.927*x[27] + 2.102*x[29]
        - x[13]*(x[6] + x[7] + x[8]) == 0)
    m.Equation(4.492*x[16] + 2.141*x[19] + 2.678*x[21] + 2.935*x[24] + 3.937*x[27] + 4.895*x[29]
        - x[14]*(x[6] + x[7] + x[8]) == 0)
    m.Equation(x[9]*x[0] - 2.803*x[0] - 2.803*x[3] - 0.22100000000000009*x[32] - 0.7010000000000001*x[34] + x[11]*x[3] <= 0)
    m.Equation(1.2909999999999995*x[34] - 3.604*x[0] - 3.604*x[3] - 0.9260000000000002*x[32] + x[10]*x[0] + x[12]*x[3] <= 0)
    m.Equation(x[13]*x[6] - 3.334*x[6] - 0.2200000000000002*x[33] <= 0)
    m.Equation(x[14]*x[6] - 3.171*x[6] - 0.4269999999999996*x[33] <= 0)
    m.Equation(x[9]*x[1] - 2.598*x[1] - 2.598*x[4] + x[11]*x[4] <= 0)
    m.Equation(x[10]*x[1] - 3.471*x[1] - 3.471*x[4] + x[12]*x[4] <= 0)
    m.Equation(0.040000000000000036*x[30] - 2.876*x[5] - 2.876*x[7] + 1.6010000000000004*x[31] + x[11]*x[5]
        + x[13]*x[7] <= 0)
    m.Equation(0.4429999999999996*x[30] - 4.049*x[5] - 4.049*x[7] - 1.9080000000000004*x[31] + x[12]*x[5] + x[14]*x[7] <= 0)
    m.Equation(x[9]*x[2] - 2.949*x[2] - 2.949*x[8] + x[13]*x[8] <= 0)
    m.Equation(x[10]*x[2] - 3.516*x[2] - 3.516*x[8] + x[14]*x[8] <= 0)
    m.Equation(x[15] - 27.603*x[35] <= 0)
    m.Equation(x[16] - 29.425*x[36] <= 0)
    m.Equation(x[17] - 34.445*x[37] <= 0)
    m.Equation(x[18] - 25.759*x[38] <= 0)
    m.Equation(x[19] - 20.746*x[39] <= 0)
    m.Equation(x[20] - 44.41*x[40] <= 0)
    m.Equation(x[21] - 28.391*x[41] <= 0)
    m.Equation(x[22] - 36.007*x[42] <= 0)
    m.Equation(x[23] - 37.751*x[43] <= 0)
    m.Equation(x[24] - 16.211*x[44] <= 0)
    m.Equation(x[25] - 32.984*x[45] <= 0)
    m.Equation(x[26] - 36.212*x[46] <= 0)
    m.Equation(x[27] - 21.747*x[47] <= 0)
    m.Equation(x[28] - 34.418*x[48] <= 0)
    m.Equation(x[29] - 18.971*x[49] <= 0)
    m.Equation(x[0] - 39.216*x[50] <= 0)
    m.Equation(x[1] - 79.279*x[51] <= 0)
    m.Equation(x[2] - 56.385*x[52] <= 0)
    m.Equation(x[3] - 24.714*x[53] <= 0)
    m.Equation(x[4] - 33.612*x[54] <= 0)
    m.Equation(x[5] - 35.478*x[55] <= 0)
    m.Equation(x[6] - 21.842*x[56] <= 0)
    m.Equation(x[7] - 23.56*x[57] <= 0)
    m.Equation(x[8] - 34.181*x[58] <= 0)
    m.Equation(x[30] - 35.483*x[59] <= 0)
    m.Equation(x[31] - 29.133*x[60] <= 0)
    m.Equation(x[32] - 30.557*x[61] <= 0)
    m.Equation(x[33] - 17.787*x[62] <= 0)
    m.Equation(x[34] - 20.5*x[63] <= 0)
    m.Equation(x[15] + x[16] + x[30] <= 26.924)
    m.Equation(x[17] + x[18] + x[19] + x[31] <= 40.557)
    m.Equation(x[20] + x[21] + x[32] <= 41.859)
    m.Equation(x[22] + x[33] <= 33.672)
    m.Equation(x[23] + x[24] <= 31.214)
    m.Equation(x[25] + x[26] + x[27] <= 40.619)
    m.Equation(x[28] + x[29] + x[34] <= 33.519)
    m.Equation(x[0] + x[3] + x[32] + x[34] <= 52.684)
    m.Equation(x[6] + x[33] <= 25.987)
    m.Equation(x[1] + x[4] <= 115.279)
    m.Equation(x[5] + x[7] + x[30] + x[31] <= 20.373)
    m.Equation(x[2] + x[8] <= 52.687)
    m.Equation(x[15] - x[0] - x[1] - x[2] + x[17] + x[20] + x[22] + x[23] + x[25] + x[28] == 0)
    m.Equation(x[18] - x[3] - x[4] - x[5] + x[26] == 0)
    m.Equation(x[16] - x[6] - x[7] - x[8] + x[19] + x[21] + x[24] + x[27] + x[29] == 0)
    m.Equation(x[15] + x[17] + x[20] + x[22] + x[23] + x[25] + x[28] <= 129.501)
    m.Equation(x[18] + x[26] <= 58.377)
    m.Equation(x[16] + x[19] + x[21] + x[24] + x[27] + x[29] <= 21.624)
    m.Minimize(4.531*x[15] - 9.584*x[0] - 10.948*x[1] - 10.463*x[2] - 9.584*x[3] - 10.948*x[4] - 10.752*x[5]
        - 11.231*x[6] - 10.752*x[7] - 10.463*x[8] + 4.531*x[16] + 4.581*x[17] + 4.581*x[18] + 4.581*x[19]
        + 6.693*x[20] + 6.693*x[21] + 6.033*x[22] + 5.22*x[23] + 5.22*x[24] + 6.634*x[25] + 6.634*x[26]
        + 6.634*x[27] + 4.61*x[28] + 4.61*x[29] - 6.221000000000001*x[30] - 6.171*x[31] - 2.891*x[32]
        - 5.1979999999999995*x[33] - 4.973999999999999*x[34] + 7.733*x[35] + 13.21*x[36] + 21.67*x[37]
        + 2.376*x[38] + 21.507*x[39] + 2.077*x[40] + 19.728*x[41] + 14.67*x[42] + 5.165*x[43]
        + 18.129*x[44] + 19.762*x[45] + 18.016*x[46] + 18.512*x[47] + 7.769*x[48] + 19.271*x[49]
        + 23.221*x[50] + 5.266*x[51] + 6.45*x[52] + 4.925*x[53] + 14.11*x[54] + 8.401*x[55] + 4.594*x[56]
        + 21.899*x[57] + 5.063*x[58] + 4.796*x[59] + 5.305*x[60] + 20.153*x[61] + 10.193*x[62]
        + 19.774*x[63])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
