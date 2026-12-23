"""pool_m_42012

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  126 variables (29 integer), 71 equations, 59 slacks
Model:        67 variables, 71 constraints (12 equalities), 271 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -774.963063822, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42012.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=94.559))
    x.append(m.Var(0, lb=0, ub=28.615))
    x.append(m.Var(0, lb=0, ub=19.51))
    x.append(m.Var(0, lb=0, ub=31.232))
    x.append(m.Var(0, lb=0, ub=25.012))
    x.append(m.Var(0, lb=0, ub=34.309))
    x.append(m.Var(0, lb=0, ub=19.827))
    x.append(m.Var(0, lb=0, ub=31.44))
    x.append(m.Var(0, lb=0, ub=44.69))
    x.append(m.Var(0, lb=0, ub=30.866))
    x.append(m.Var(3.4530000000000003, lb=2.544, ub=4.362))
    x.append(m.Var(2.705, lb=0.512, ub=4.898))
    x.append(m.Var(2.88, lb=1.087, ub=4.673))
    x.append(m.Var(3.4530000000000003, lb=2.544, ub=4.362))
    x.append(m.Var(2.705, lb=0.512, ub=4.898))
    x.append(m.Var(2.88, lb=1.087, ub=4.673))
    x.append(m.Var(3.4530000000000003, lb=2.544, ub=4.362))
    x.append(m.Var(2.705, lb=0.512, ub=4.898))
    x.append(m.Var(2.88, lb=1.087, ub=4.673))
    x.append(m.Var(0, lb=0, ub=35.196))
    x.append(m.Var(0, lb=0, ub=22.799))
    x.append(m.Var(0, lb=0, ub=38.998))
    x.append(m.Var(0, lb=0, ub=34.772))
    x.append(m.Var(0, lb=0, ub=19.994))
    x.append(m.Var(0, lb=0, ub=34.943))
    x.append(m.Var(0, lb=0, ub=36.198))
    x.append(m.Var(0, lb=0, ub=32.763))
    x.append(m.Var(0, lb=0, ub=39.983))
    x.append(m.Var(0, lb=0, ub=36.928))
    x.append(m.Var(0, lb=0, ub=37.209))
    x.append(m.Var(0, lb=0, ub=20.668))
    x.append(m.Var(0, lb=0, ub=33.389))
    x.append(m.Var(0, lb=0, ub=16.424))
    x.append(m.Var(0, lb=0, ub=37.447))
    x.append(m.Var(0, lb=0, ub=18.837))
    x.append(m.Var(0, lb=0, ub=22.967))
    x.append(m.Var(0, lb=0, ub=16.163))
    x.append(m.Var(0, lb=0, ub=23.877))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(29)]
    m.Equation(3.385*x[21] + 4.362*x[24] + 2.853*x[26] + 2.544*x[27] - x[10]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(4.142*x[21] + 0.512*x[24] + 1.696*x[26] + 4.898*x[27] - x[11]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(1.307*x[21] + 4.293*x[24] + 1.445*x[26] + 1.087*x[27] - x[12]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(4.091*x[19] + 3.385*x[22] + 4.236*x[23] + 2.544*x[28] - x[13]*(x[4] + x[5] + x[6] + x[7]) == 0)
    m.Equation(1.887*x[19] + 4.142*x[22] + 1.404*x[23] + 4.898*x[28] - x[14]*(x[4] + x[5] + x[6] + x[7]) == 0)
    m.Equation(4.673*x[19] + 1.307*x[22] + 2.022*x[23] + 1.087*x[28] - x[15]*(x[4] + x[5] + x[6] + x[7]) == 0)
    m.Equation(4.091*x[20] + 4.362*x[25] - x[16]*(x[8] + x[9]) == 0)
    m.Equation(1.887*x[20] + 0.512*x[25] - x[17]*(x[8] + x[9]) == 0)
    m.Equation(4.673*x[20] + 4.293*x[25] - x[18]*(x[8] + x[9]) == 0)
    m.Equation(0.9390000000000001*x[29] - 3.152*x[0] - 3.152*x[4] - 0.3320000000000003*x[32]
        - 0.29899999999999993*x[34] - 0.6080000000000001*x[37] + x[10]*x[0] + x[13]*x[4] <= 0)
    m.Equation(1.6619999999999995*x[37] - 3.236*x[0] - 3.236*x[4] - 1.3490000000000002*x[29]
        - 0.03300000000000036*x[32] - 1.5400000000000003*x[34] + x[11]*x[0] + x[14]*x[4] <= 0)
    m.Equation(2.665*x[29] - 2.008*x[0] - 2.008*x[4] + 1.3210000000000002*x[32] - 0.563*x[34] - 0.921*x[37]
        + x[12]*x[0] + x[15]*x[4] <= 0)
    m.Equation(x[10]*x[1] - 3.664*x[1] - 3.664*x[5] - 0.27900000000000036*x[31] + x[13]*x[5] <= 0)
    m.Equation(0.9200000000000004*x[31] - 3.222*x[1] - 3.222*x[5] + x[11]*x[1] + x[14]*x[5] <= 0)
    m.Equation(x[12]*x[1] - 2.549*x[1] - 2.549*x[5] - 1.242*x[31] + x[15]*x[5] <= 0)
    m.Equation(x[10]*x[2] - 4.315*x[2] - 4.315*x[6] - 4.315*x[8] - 1.4620000000000002*x[35] + x[13]*x[6] + x[16]*x[8] <= 0)
    m.Equation(0.24*x[35] - 1.456*x[2] - 1.456*x[6] - 1.456*x[8] + x[11]*x[2] + x[14]*x[6] + x[17]*x[8] <= 0)
    m.Equation(x[12]*x[2] - 4.331*x[2] - 4.331*x[6] - 4.331*x[8] - 2.886*x[35] + x[15]*x[6] + x[18]*x[8] <= 0)
    m.Equation(x[10]*x[3] - 3.771*x[3] - 3.771*x[7] - 3.771*x[9] - 0.9179999999999997*x[36] + x[13]*x[7] + x[16]*x[9] <= 0)
    m.Equation(x[11]*x[3] - 3.006*x[3] - 3.006*x[7] - 3.006*x[9] - 1.3099999999999998*x[36] + x[14]*x[7] + x[17]*x[9] <= 0)
    m.Equation(x[12]*x[3] - 2.971*x[3] - 2.971*x[7] - 2.971*x[9] - 1.526*x[36] + x[15]*x[7] + x[18]*x[9] <= 0)
    m.Equation(x[19] - 35.196*x[38] <= 0)
    m.Equation(x[20] - 22.799*x[39] <= 0)
    m.Equation(x[21] - 38.998*x[40] <= 0)
    m.Equation(x[22] - 34.772*x[41] <= 0)
    m.Equation(x[23] - 19.994*x[42] <= 0)
    m.Equation(x[24] - 34.943*x[43] <= 0)
    m.Equation(x[25] - 36.198*x[44] <= 0)
    m.Equation(x[26] - 32.763*x[45] <= 0)
    m.Equation(x[27] - 39.983*x[46] <= 0)
    m.Equation(x[28] - 36.928*x[47] <= 0)
    m.Equation(x[0] - 94.559*x[48] <= 0)
    m.Equation(x[1] - 28.615*x[49] <= 0)
    m.Equation(x[2] - 19.51*x[50] <= 0)
    m.Equation(x[3] - 31.232*x[51] <= 0)
    m.Equation(x[4] - 25.012*x[52] <= 0)
    m.Equation(x[5] - 34.309*x[53] <= 0)
    m.Equation(x[6] - 19.827*x[54] <= 0)
    m.Equation(x[7] - 31.44*x[55] <= 0)
    m.Equation(x[8] - 44.69*x[56] <= 0)
    m.Equation(x[9] - 30.866*x[57] <= 0)
    m.Equation(x[29] - 37.209*x[58] <= 0)
    m.Equation(x[30] - 20.668*x[59] <= 0)
    m.Equation(x[31] - 33.389*x[60] <= 0)
    m.Equation(x[32] - 16.424*x[61] <= 0)
    m.Equation(x[33] - 37.447*x[62] <= 0)
    m.Equation(x[34] - 18.837*x[63] <= 0)
    m.Equation(x[35] - 22.967*x[64] <= 0)
    m.Equation(x[36] - 16.163*x[65] <= 0)
    m.Equation(x[37] - 23.877*x[66] <= 0)
    m.Equation(x[19] + x[20] + x[29] <= 47.422)
    m.Equation(x[21] + x[22] + x[30] + x[31] <= 47.637)
    m.Equation(x[23] <= 10.001)
    m.Equation(x[24] + x[25] <= 41.737)
    m.Equation(x[32] <= 10.122)
    m.Equation(x[26] + x[33] + x[34] + x[35] + x[36] <= 58.282)
    m.Equation(x[27] + x[28] + x[37] <= 36.685)
    m.Equation(x[30] + x[33] <= 14.18)
    m.Equation(x[0] + x[4] + x[29] + x[32] + x[34] + x[37] <= 94.574)
    m.Equation(x[1] + x[5] + x[31] <= 23.405)
    m.Equation(x[2] + x[6] + x[8] + x[35] <= 37.245)
    m.Equation(x[3] + x[7] + x[9] + x[36] <= 68.95)
    m.Equation(x[21] - x[0] - x[1] - x[2] - x[3] + x[24] + x[26] + x[27] == 0)
    m.Equation(x[19] - x[4] - x[5] - x[6] - x[7] + x[22] + x[23] + x[28] == 0)
    m.Equation(x[20] - x[8] - x[9] + x[25] == 0)
    m.Equation(x[21] + x[24] + x[26] + x[27] <= 106.424)
    m.Equation(x[19] + x[22] + x[23] + x[28] <= 43.421)
    m.Equation(x[20] + x[25] <= 43.638)
    m.Equation(0.49899999999999967*x[30] - 0.03299999999999992*x[33] <= 0)
    m.Equation(2.418*x[30] - 0.028000000000000025*x[33] <= 0)
    m.Equation(-(0.17900000000000005*x[30]) - 0.040999999999999925*x[33] <= 0)
    m.Minimize(4.925*x[19] - 10.998*x[0] - 11.588*x[1] - 9.817*x[2] - 9.96*x[3] - 10.998*x[4] - 11.588*x[5]
        - 9.817*x[6] - 9.96*x[7] - 9.817*x[8] - 9.96*x[9] + 4.925*x[20] + 5.321*x[21] + 5.321*x[22]
        + 5.995*x[23] + 5.615*x[24] + 5.615*x[25] + 6.906*x[26] + 5.689*x[27] + 5.689*x[28]
        - 6.0729999999999995*x[29] - 7.991*x[30] - 6.2669999999999995*x[31] - 5.736999999999999*x[32]
        - 6.406*x[33] - 4.092*x[34] - 2.9110000000000005*x[35] - 3.054000000000001*x[36]
        - 5.308999999999999*x[37] + 20.891*x[38] + 11.333*x[39] + 18.053*x[40] + 8.972*x[41] + 5.367*x[42]
        + 21.262*x[43] + 9.515*x[44] + 19.61*x[45] + 7.958*x[46] + 3.193*x[47] + 8.26*x[48] + 14.061*x[49]
        + 7.242*x[50] + 17.775*x[51] + 4.36*x[52] + 12.021*x[53] + 9.906*x[54] + 4.148*x[55]
        + 18.297*x[56] + 8.6*x[57] + 20.109*x[58] + 22.922*x[59] + 22.508*x[60] + 8.334*x[61]
        + 20.185*x[62] + 9.44*x[63] + 4.784*x[64] + 8.105*x[65] + 7.652*x[66])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
