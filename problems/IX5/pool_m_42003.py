"""pool_m_42003

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  139 variables (36 integer), 70 equations, 61 slacks
Model:        78 variables, 70 constraints (9 equalities), 303 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -767.991478236, best known (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       pool_m_42003.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=25.112))
    x.append(m.Var(0, lb=0, ub=35.576))
    x.append(m.Var(0, lb=0, ub=20.795))
    x.append(m.Var(0, lb=0, ub=46.232))
    x.append(m.Var(0, lb=0, ub=27.625))
    x.append(m.Var(0, lb=0, ub=36.073))
    x.append(m.Var(0, lb=0, ub=39.302))
    x.append(m.Var(0, lb=0, ub=15.386))
    x.append(m.Var(0, lb=0, ub=25.593))
    x.append(m.Var(0, lb=0, ub=19.913))
    x.append(m.Var(0, lb=0, ub=25.302))
    x.append(m.Var(0, lb=0, ub=29.432))
    x.append(m.Var(0, lb=0, ub=80.499))
    x.append(m.Var(2.883, lb=1.205, ub=4.561))
    x.append(m.Var(2.517, lb=0.515, ub=4.519))
    x.append(m.Var(2.883, lb=1.205, ub=4.561))
    x.append(m.Var(2.517, lb=0.515, ub=4.519))
    x.append(m.Var(2.883, lb=1.205, ub=4.561))
    x.append(m.Var(2.517, lb=0.515, ub=4.519))
    x.append(m.Var(0, lb=0, ub=16.919))
    x.append(m.Var(0, lb=0, ub=37.271))
    x.append(m.Var(0, lb=0, ub=24.134))
    x.append(m.Var(0, lb=0, ub=45.376))
    x.append(m.Var(0, lb=0, ub=25.322))
    x.append(m.Var(0, lb=0, ub=21.943))
    x.append(m.Var(0, lb=0, ub=32.427))
    x.append(m.Var(0, lb=0, ub=32.849))
    x.append(m.Var(0, lb=0, ub=32.608))
    x.append(m.Var(0, lb=0, ub=18.389))
    x.append(m.Var(0, lb=0, ub=22.285))
    x.append(m.Var(0, lb=0, ub=26.73))
    x.append(m.Var(0, lb=0, ub=26.973))
    x.append(m.Var(0, lb=0, ub=31.625))
    x.append(m.Var(0, lb=0, ub=29.618))
    x.append(m.Var(0, lb=0, ub=21.705))
    x.append(m.Var(0, lb=0, ub=26.502))
    x.append(m.Var(0, lb=0, ub=19.324))
    x.append(m.Var(0, lb=0, ub=18.953))
    x.append(m.Var(0, lb=0, ub=30.267))
    x.append(m.Var(0, lb=0, ub=37.666))
    x.append(m.Var(0, lb=0, ub=20.839))
    x.append(m.Var(0, lb=0, ub=26.52))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(36)]
    m.Equation(1.218*x[19] + 1.205*x[23] + 3.248*x[25] + 4.561*x[27] + 1.609*x[31] - x[13]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(4.094*x[19] + 0.515*x[23] + 4.519*x[25] + 1.993*x[27] + 2.08*x[31] - x[14]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(1.218*x[20] + 3.248*x[26] + 4.561*x[28] + 2.693*x[30] + 1.609*x[32]
        - x[15]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(4.094*x[20] + 4.519*x[26] + 1.993*x[28] + 1.25*x[30] + 2.08*x[32]
        - x[16]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(1.218*x[21] + 3.608*x[22] + 1.205*x[24] + 4.561*x[29] + 1.609*x[33]
        - x[17]*(x[9] + x[10] + x[11] + x[12]) == 0)
    m.Equation(4.094*x[21] + 3.348*x[22] + 0.515*x[24] + 1.993*x[29] + 2.08*x[33]
        - x[18]*(x[9] + x[10] + x[11] + x[12]) == 0)
    m.Equation(1.4830000000000003*x[39] - 1.765*x[0] - 1.765*x[4] - 1.765*x[9] - 0.5469999999999999*x[34]
        - 0.5599999999999998*x[37] + x[13]*x[0] + x[15]*x[4] + x[17]*x[9] <= 0)
    m.Equation(0.41400000000000015*x[34] - 3.68*x[0] - 3.68*x[4] - 3.68*x[9] - 3.165*x[37] + 0.839*x[39] + x[14]*x[0]
        + x[16]*x[4] + x[18]*x[9] <= 0)
    m.Equation(x[13]*x[1] - 2.76*x[1] - 2.76*x[5] - 1.5419999999999998*x[35] - 0.06699999999999973*x[41] + x[15]*x[5] <= 0)
    m.Equation(2.3810000000000002*x[35] - 1.713*x[1] - 1.713*x[5] - 0.4630000000000001*x[41] + x[14]*x[1] + x[16]*x[5] <= 0)
    m.Equation(x[13]*x[2] - 2.35*x[2] - 2.35*x[6] - 2.35*x[10] + x[15]*x[6] + x[17]*x[10] <= 0)
    m.Equation(x[14]*x[2] - 3.355*x[2] - 3.355*x[6] - 3.355*x[10] + x[16]*x[6] + x[18]*x[10] <= 0)
    m.Equation(1.834*x[40] - 2.727*x[3] - 2.727*x[7] - 2.727*x[11] - 1.509*x[36] - 1.5219999999999998*x[38]
        + x[13]*x[3] + x[15]*x[7] + x[17]*x[11] <= 0)
    m.Equation(1.3380000000000005*x[36] - 2.756*x[3] - 2.756*x[7] - 2.756*x[11] - 2.2409999999999997*x[38]
        - 0.7629999999999997*x[40] + x[14]*x[3] + x[16]*x[7] + x[18]*x[11] <= 0)
    m.Equation(x[15]*x[8] - 2.534*x[8] - 2.534*x[12] + x[17]*x[12] <= 0)
    m.Equation(x[16]*x[8] - 3.253*x[8] - 3.253*x[12] + x[18]*x[12] <= 0)
    m.Equation(x[19] - 16.919*x[42] <= 0)
    m.Equation(x[20] - 37.271*x[43] <= 0)
    m.Equation(x[21] - 24.134*x[44] <= 0)
    m.Equation(x[22] - 45.376*x[45] <= 0)
    m.Equation(x[23] - 25.322*x[46] <= 0)
    m.Equation(x[24] - 21.943*x[47] <= 0)
    m.Equation(x[25] - 32.427*x[48] <= 0)
    m.Equation(x[26] - 32.849*x[49] <= 0)
    m.Equation(x[27] - 32.608*x[50] <= 0)
    m.Equation(x[28] - 18.389*x[51] <= 0)
    m.Equation(x[29] - 22.285*x[52] <= 0)
    m.Equation(x[30] - 26.73*x[53] <= 0)
    m.Equation(x[31] - 26.973*x[54] <= 0)
    m.Equation(x[32] - 31.625*x[55] <= 0)
    m.Equation(x[33] - 29.618*x[56] <= 0)
    m.Equation(x[0] - 25.112*x[57] <= 0)
    m.Equation(x[1] - 35.576*x[58] <= 0)
    m.Equation(x[2] - 20.795*x[59] <= 0)
    m.Equation(x[3] - 46.232*x[60] <= 0)
    m.Equation(x[4] - 27.625*x[61] <= 0)
    m.Equation(x[5] - 36.073*x[62] <= 0)
    m.Equation(x[6] - 39.302*x[63] <= 0)
    m.Equation(x[7] - 15.386*x[64] <= 0)
    m.Equation(x[8] - 25.593*x[65] <= 0)
    m.Equation(x[9] - 19.913*x[66] <= 0)
    m.Equation(x[10] - 25.302*x[67] <= 0)
    m.Equation(x[11] - 29.432*x[68] <= 0)
    m.Equation(x[12] - 80.499*x[69] <= 0)
    m.Equation(x[34] - 21.705*x[70] <= 0)
    m.Equation(x[35] - 26.502*x[71] <= 0)
    m.Equation(x[36] - 19.324*x[72] <= 0)
    m.Equation(x[37] - 18.953*x[73] <= 0)
    m.Equation(x[38] - 30.267*x[74] <= 0)
    m.Equation(x[39] - 37.666*x[75] <= 0)
    m.Equation(x[40] - 20.839*x[76] <= 0)
    m.Equation(x[41] - 26.52*x[77] <= 0)
    m.Equation(x[19] + x[20] + x[21] + x[34] + x[35] + x[36] <= 60.897)
    m.Equation(x[22] <= 29.467)
    m.Equation(x[23] + x[24] + x[37] + x[38] <= 21.185)
    m.Equation(x[25] + x[26] + x[39] <= 12.488)
    m.Equation(x[27] + x[28] + x[29] + x[40] <= 28.64)
    m.Equation(x[30] + x[41] <= 12.959)
    m.Equation(x[31] + x[32] + x[33] <= 21.784)
    m.Equation(x[0] + x[4] + x[9] + x[34] + x[37] + x[39] <= 39.296)
    m.Equation(x[1] + x[5] + x[35] + x[41] <= 17.145)
    m.Equation(x[2] + x[6] + x[10] <= 17.637)
    m.Equation(x[3] + x[7] + x[11] + x[36] + x[38] + x[40] <= 69.019)
    m.Equation(x[8] + x[12] <= 85.763)
    m.Equation(x[19] - x[0] - x[1] - x[2] - x[3] + x[23] + x[25] + x[27] + x[31] == 0)
    m.Equation(x[20] - x[4] - x[5] - x[6] - x[7] - x[8] + x[26] + x[28] + x[30] + x[32] == 0)
    m.Equation(x[21] - x[9] - x[10] - x[11] - x[12] + x[22] + x[24] + x[29] + x[33] == 0)
    m.Equation(x[19] + x[23] + x[25] + x[27] + x[31] <= 47.85)
    m.Equation(x[20] + x[26] + x[28] + x[30] + x[32] <= 33.603)
    m.Equation(x[21] + x[22] + x[24] + x[29] + x[33] <= 87.95)
    m.Minimize(5.964*x[19] - 11.103*x[0] - 13.162*x[1] - 10.762*x[2] - 11.592*x[3] - 11.103*x[4] - 13.162*x[5]
        - 10.762*x[6] - 11.592*x[7] - 10.305*x[8] - 11.103*x[9] - 10.762*x[10] - 11.592*x[11]
        - 10.305*x[12] + 5.964*x[20] + 5.964*x[21] + 5.013*x[22] + 9.684*x[23] + 9.684*x[24] + 3.689*x[25]
        + 3.689*x[26] + 4.765*x[27] + 4.765*x[28] + 4.765*x[29] + 7.544*x[30] + 7.352*x[31] + 7.352*x[32]
        + 7.352*x[33] - 5.138999999999999*x[34] - 7.198*x[35] - 5.628*x[36] - 1.4190000000000005*x[37]
        - 1.9080000000000013*x[38] - 7.414*x[39] - 6.827000000000001*x[40] - 5.618000000000001*x[41]
        + 21.206*x[42] + 4.893*x[43] + 2.287*x[44] + 4.021*x[45] + 4.262*x[46] + 4.515*x[47] + 7.944*x[48]
        + 13.094*x[49] + 14.574*x[50] + 17.506*x[51] + 8.474*x[52] + 8.248*x[53] + 12.603*x[54]
        + 16.167*x[55] + 12.573*x[56] + 10.749*x[57] + 6.826*x[58] + 20.548*x[59] + 9.043*x[60]
        + 2.254*x[61] + 6.876*x[62] + 13.501*x[63] + 7.896*x[64] + 21.741*x[65] + 18.416*x[66]
        + 9.07*x[67] + 21.041*x[68] + 9.032*x[69] + 14.759*x[70] + 11.46*x[71] + 13.303*x[72]
        + 4.234*x[73] + 24.044*x[74] + 15.067*x[75] + 23.101*x[76] + 21.902*x[77])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
