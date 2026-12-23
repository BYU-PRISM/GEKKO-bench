"""pool_m_42005

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  135 variables (32 integer), 74 equations, 62 slacks
Model:        73 variables, 74 constraints (12 equalities), 299 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -865.240737632, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42005.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=82.493))
    x.append(m.Var(0, lb=0, ub=23.787))
    x.append(m.Var(0, lb=0, ub=40.91))
    x.append(m.Var(0, lb=0, ub=39.582))
    x.append(m.Var(0, lb=0, ub=28.475))
    x.append(m.Var(0, lb=0, ub=38.918))
    x.append(m.Var(0, lb=0, ub=22.524))
    x.append(m.Var(0, lb=0, ub=29.515))
    x.append(m.Var(2.2435, lb=0.579, ub=3.908))
    x.append(m.Var(2.495, lb=0.549, ub=4.441))
    x.append(m.Var(2.6115000000000004, lb=0.581, ub=4.642))
    x.append(m.Var(2.2435, lb=0.579, ub=3.908))
    x.append(m.Var(2.495, lb=0.549, ub=4.441))
    x.append(m.Var(2.6115000000000004, lb=0.581, ub=4.642))
    x.append(m.Var(2.2435, lb=0.579, ub=3.908))
    x.append(m.Var(2.495, lb=0.549, ub=4.441))
    x.append(m.Var(2.6115000000000004, lb=0.581, ub=4.642))
    x.append(m.Var(0, lb=0, ub=29.401))
    x.append(m.Var(0, lb=0, ub=28.048))
    x.append(m.Var(0, lb=0, ub=25.842))
    x.append(m.Var(0, lb=0, ub=26.638))
    x.append(m.Var(0, lb=0, ub=36.065))
    x.append(m.Var(0, lb=0, ub=27.569))
    x.append(m.Var(0, lb=0, ub=23.125))
    x.append(m.Var(0, lb=0, ub=28.724))
    x.append(m.Var(0, lb=0, ub=27.567))
    x.append(m.Var(0, lb=0, ub=29.332))
    x.append(m.Var(0, lb=0, ub=34.372))
    x.append(m.Var(0, lb=0, ub=27.287))
    x.append(m.Var(0, lb=0, ub=18.071))
    x.append(m.Var(0, lb=0, ub=37.608))
    x.append(m.Var(0, lb=0, ub=20.702))
    x.append(m.Var(0, lb=0, ub=25.926))
    x.append(m.Var(0, lb=0, ub=29.219))
    x.append(m.Var(0, lb=0, ub=39.315))
    x.append(m.Var(0, lb=0, ub=39.912))
    x.append(m.Var(0, lb=0, ub=25.602))
    x.append(m.Var(0, lb=0, ub=19.765))
    x.append(m.Var(0, lb=0, ub=30.467))
    x.append(m.Var(0, lb=0, ub=20.152))
    x.append(m.Var(0, lb=0, ub=29.446))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(32)]
    m.Equation(3.433*x[19] + 3.109*x[20] + 0.579*x[23] + 1.479*x[26] - x[8]*x[0] == 0)
    m.Equation(4.441*x[19] + 0.8*x[20] + 0.549*x[23] + 4.15*x[26] - x[9]*x[0] == 0)
    m.Equation(4.641*x[19] + 4.642*x[20] + 4.544*x[23] + 2.184*x[26] - x[10]*x[0] == 0)
    m.Equation(2.962*x[17] + 3.908*x[21] + 0.579*x[24] + 1.479*x[27] - x[11]*(x[1] + x[2] + x[3] + x[4]) == 0)
    m.Equation(1.927*x[17] + 3.097*x[21] + 0.549*x[24] + 4.15*x[27] - x[12]*(x[1] + x[2] + x[3] + x[4]) == 0)
    m.Equation(3.054*x[17] + 4.265*x[21] + 4.544*x[24] + 2.184*x[27] - x[13]*(x[1] + x[2] + x[3] + x[4]) == 0)
    m.Equation(2.962*x[18] + x[22] + 0.579*x[25] - x[14]*(x[5] + x[6] + x[7]) == 0)
    m.Equation(1.927*x[18] + 2.953*x[22] + 0.549*x[25] - x[15]*(x[5] + x[6] + x[7]) == 0)
    m.Equation(3.054*x[18] + 0.581*x[22] + 4.544*x[25] - x[16]*(x[5] + x[6] + x[7]) == 0)
    m.Equation(0.9620000000000002*x[28] - 2*x[1] - 2*x[5] + 1.4329999999999998*x[30] - x[37]
        - 0.5209999999999999*x[40] + x[11]*x[1] + x[14]*x[5] <= 0)
    m.Equation(1.698*x[30] - 2.743*x[1] - 2.743*x[5] - 0.8159999999999998*x[28] + 0.20999999999999996*x[37]
        + 1.4070000000000005*x[40] + x[12]*x[1] + x[15]*x[5] <= 0)
    m.Equation(1.1959999999999997*x[28] - 1.858*x[1] - 1.858*x[5] + 2.783*x[30] - 1.2770000000000001*x[37]
        + 0.32600000000000007*x[40] + x[13]*x[1] + x[16]*x[5] <= 0)
    m.Equation(0.8329999999999997*x[31] - 2.6*x[2] + 1.3079999999999998*x[35] + x[11]*x[2] <= 0)
    m.Equation(1.8649999999999998*x[31] - 2.576*x[2] + 0.5209999999999999*x[35] + x[12]*x[2] <= 0)
    m.Equation(0.2370000000000001*x[31] - 4.404*x[2] - 0.13900000000000023*x[35] + x[13]*x[2] <= 0)
    m.Equation(0.7359999999999998*x[32] - 2.697*x[3] + x[11]*x[3] <= 0)
    m.Equation(1.9569999999999999*x[32] - 2.484*x[3] + x[12]*x[3] <= 0)
    m.Equation(0.1559999999999997*x[32] - 4.485*x[3] + x[13]*x[3] <= 0)
    m.Equation(0.10400000000000009*x[29] - 2.858*x[0] - 2.858*x[6] + 0.2509999999999999*x[33]
        + 1.0499999999999998*x[36] - 1.858*x[38] + x[8]*x[0] + x[14]*x[6] <= 0)
    m.Equation(1.137*x[36] - 1.96*x[0] - 1.96*x[6] - 0.03299999999999992*x[29] - 1.16*x[33] + 0.9929999999999999*x[38]
        + x[9]*x[0] + x[15]*x[6] <= 0)
    m.Equation(0.30400000000000027*x[33] - 4.338*x[0] - 4.338*x[6] - 1.2840000000000003*x[29]
        - 0.0730000000000004*x[36] - 3.757*x[38] + x[10]*x[0] + x[16]*x[6] <= 0)
    m.Equation(0.7399999999999998*x[34] - 2.369*x[4] - 2.369*x[7] - 1.3690000000000002*x[39] + x[11]*x[4] + x[14]*x[7] <= 0)
    m.Equation(0.4169999999999998*x[39] - 2.536*x[4] - 2.536*x[7] - 1.736*x[34] + x[12]*x[4] + x[15]*x[7] <= 0)
    m.Equation(2.527*x[34] - 2.115*x[4] - 2.115*x[7] - 1.5340000000000003*x[39] + x[13]*x[4] + x[16]*x[7] <= 0)
    m.Equation(x[17] - 29.401*x[41] <= 0)
    m.Equation(x[18] - 28.048*x[42] <= 0)
    m.Equation(x[19] - 25.842*x[43] <= 0)
    m.Equation(x[20] - 26.638*x[44] <= 0)
    m.Equation(x[21] - 36.065*x[45] <= 0)
    m.Equation(x[22] - 27.569*x[46] <= 0)
    m.Equation(x[23] - 23.125*x[47] <= 0)
    m.Equation(x[24] - 28.724*x[48] <= 0)
    m.Equation(x[25] - 27.567*x[49] <= 0)
    m.Equation(x[26] - 29.332*x[50] <= 0)
    m.Equation(x[27] - 34.372*x[51] <= 0)
    m.Equation(x[0] - 82.493*x[52] <= 0)
    m.Equation(x[1] - 23.787*x[53] <= 0)
    m.Equation(x[2] - 40.91*x[54] <= 0)
    m.Equation(x[3] - 39.582*x[55] <= 0)
    m.Equation(x[4] - 28.475*x[56] <= 0)
    m.Equation(x[5] - 38.918*x[57] <= 0)
    m.Equation(x[6] - 22.524*x[58] <= 0)
    m.Equation(x[7] - 29.515*x[59] <= 0)
    m.Equation(x[28] - 27.287*x[60] <= 0)
    m.Equation(x[29] - 18.071*x[61] <= 0)
    m.Equation(x[30] - 37.608*x[62] <= 0)
    m.Equation(x[31] - 20.702*x[63] <= 0)
    m.Equation(x[32] - 25.926*x[64] <= 0)
    m.Equation(x[33] - 29.219*x[65] <= 0)
    m.Equation(x[34] - 39.315*x[66] <= 0)
    m.Equation(x[35] - 39.912*x[67] <= 0)
    m.Equation(x[36] - 25.602*x[68] <= 0)
    m.Equation(x[37] - 19.765*x[69] <= 0)
    m.Equation(x[38] - 30.467*x[70] <= 0)
    m.Equation(x[39] - 20.152*x[71] <= 0)
    m.Equation(x[40] - 29.446*x[72] <= 0)
    m.Equation(x[17] + x[18] + x[28] + x[29] <= 60.09)
    m.Equation(x[19] + x[30] + x[31] + x[32] <= 30.329)
    m.Equation(x[20] + x[33] + x[34] <= 26.122)
    m.Equation(x[21] + x[35] + x[36] <= 25.165)
    m.Equation(x[22] + x[37] + x[38] + x[39] <= 36.625)
    m.Equation(x[23] + x[24] + x[25] <= 36.866)
    m.Equation(x[26] + x[27] + x[40] <= 10.001)
    m.Equation(x[1] + x[5] + x[28] + x[30] + x[37] + x[40] <= 56.688)
    m.Equation(x[2] + x[31] + x[35] <= 39.123)
    m.Equation(x[3] + x[32] <= 33.257)
    m.Equation(x[0] + x[6] + x[29] + x[33] + x[36] + x[38] <= 96.529)
    m.Equation(x[4] + x[7] + x[34] + x[39] <= 12.631)
    m.Equation(x[19] - x[0] + x[20] + x[23] + x[26] == 0)
    m.Equation(x[17] - x[1] - x[2] - x[3] - x[4] + x[21] + x[24] + x[27] == 0)
    m.Equation(x[18] - x[5] - x[6] - x[7] + x[22] + x[25] == 0)
    m.Equation(x[19] + x[20] + x[23] + x[26] <= 51.562)
    m.Equation(x[17] + x[21] + x[24] + x[27] <= 51.472)
    m.Equation(x[18] + x[22] + x[25] <= 38.879)
    m.Minimize(6.253*x[17] - 10.081*x[0] - 12.505*x[1] - 9.905*x[2] - 9.907*x[3] - 12.735*x[4] - 12.505*x[5]
        - 10.081*x[6] - 12.735*x[7] + 6.253*x[18] + 3.136*x[19] + 5.665*x[20] + 3.945*x[21] + 8.43*x[22]
        + 7.381*x[23] + 7.381*x[24] + 7.381*x[25] + 5.907*x[26] + 5.907*x[27] - 6.252000000000001*x[28]
        - 3.8279999999999994*x[29] - 9.369*x[30] - 6.768999999999999*x[31] - 6.771*x[32]
        - 4.4159999999999995*x[33] - 7.069999999999999*x[34] - 5.959999999999999*x[35]
        - 6.135999999999999*x[36] - 4.075000000000001*x[37] - 1.6509999999999998*x[38] - 4.305*x[39]
        - 6.598000000000001*x[40] + 2.219*x[41] + 14.496*x[42] + 8.108*x[43] + 4.181*x[44] + 16.269*x[45]
        + 7.34*x[46] + 19.521*x[47] + 11.77*x[48] + 20.049*x[49] + 19.334*x[50] + 12.667*x[51]
        + 21.445*x[52] + 10.754*x[53] + 18.575*x[54] + 10.386*x[55] + 20.59*x[56] + 2.122*x[57]
        + 8.897*x[58] + 20.757*x[59] + 11.925*x[60] + 7.723*x[61] + 21.634*x[62] + 9.327*x[63]
        + 2.645*x[64] + 14.999*x[65] + 22.342*x[66] + 22.75*x[67] + 10.352*x[68] + 9.867*x[69]
        + 7.43*x[70] + 19.957*x[71] + 10.816*x[72])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
