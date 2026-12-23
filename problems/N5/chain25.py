"""chain25

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  hanging chain
Type:         NLP, minimize
Solver size:  100 variables (0 integer), 51 equations, 0 slacks
Model:        100 variables, 51 constraints (51 equalities), 200 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions: sqrt;
              fixed variables
Reference:    5.07226148399, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       chain25.nl
Also in:      N5/chain50
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [-2, -1.84, -1.68, -1.52, -1.36, -1.2, -1.04, -0.88, -0.72, -0.56, -0.4, -0.24, -0.0800000000000001, 0.0800000000000001, 
        0.24, 0.4, 0.56, 0.72, 0.88, 1.04, 1.2, 1.36, 1.52, 1.68, 1.84, 2, 2.16, 2.32, 2.48, 2.64, 2.8, 2.96, 
        3.12, 3.28, 3.44, 3.6, 3.76, 3.92, 4.08, 4.24, 4.4, 4.56, 4.72, 4.88, 5.04, 5.2, 5.36, 5.52, 5.68, 5.84, 
        6, 1, 0.9616, 0.9264, 0.8944, 0.8656, 0.84, 0.8176, 0.7984, 0.7824, 0.7696, 0.76, 0.7536, 0.7504, 0.7504, 
        0.7536, 0.76, 0.7696, 0.7824, 0.7984, 0.8176, 0.84, 0.8656, 0.8944, 0.9264, 0.9616, 1, 1.0416, 1.0864, 
        1.1344, 1.1856, 1.24, 1.2976, 1.3584, 1.4224, 1.4896, 1.56, 1.6336, 1.7104, 1.7904, 1.8736, 1.96, 2.0496, 
        2.1424, 2.2384, 2.3376, 2.44, 2.5456, 2.6544, 2.7664, 2.8816, 3]
    lb = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        1, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 3]
    ub = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        1, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 3]
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(102)]
    t0 = m.Intermediate(0.01*m.sqrt(x[0]**2 + 1) + 0.01*m.sqrt(x[1]**2 + 1) + 0.01*m.sqrt(x[1]**2 + 1)
        + 0.01*m.sqrt(x[2]**2 + 1) + 0.01*m.sqrt(x[2]**2 + 1) + 0.01*m.sqrt(x[3]**2 + 1)
        + 0.01*m.sqrt(x[3]**2 + 1) + 0.01*m.sqrt(x[4]**2 + 1) + 0.01*m.sqrt(x[4]**2 + 1)
        + 0.01*m.sqrt(x[5]**2 + 1) + 0.01*m.sqrt(x[5]**2 + 1) + 0.01*m.sqrt(x[6]**2 + 1)
        + 0.01*m.sqrt(x[6]**2 + 1) + 0.01*m.sqrt(x[7]**2 + 1) + 0.01*m.sqrt(x[7]**2 + 1)
        + 0.01*m.sqrt(x[8]**2 + 1) + 0.01*m.sqrt(x[8]**2 + 1) + 0.01*m.sqrt(x[9]**2 + 1)
        + 0.01*m.sqrt(x[9]**2 + 1) + 0.01*m.sqrt(x[10]**2 + 1) + 0.01*m.sqrt(x[10]**2 + 1)
        + 0.01*m.sqrt(x[11]**2 + 1) + 0.01*m.sqrt(x[11]**2 + 1) + 0.01*m.sqrt(x[12]**2 + 1)
        + 0.01*m.sqrt(x[12]**2 + 1) + 0.01*m.sqrt(x[13]**2 + 1) + 0.01*m.sqrt(x[13]**2 + 1)
        + 0.01*m.sqrt(x[14]**2 + 1) + 0.01*m.sqrt(x[14]**2 + 1) + 0.01*m.sqrt(x[15]**2 + 1)
        + 0.01*m.sqrt(x[15]**2 + 1) + 0.01*m.sqrt(x[16]**2 + 1) + 0.01*m.sqrt(x[16]**2 + 1)
        + 0.01*m.sqrt(x[17]**2 + 1) + 0.01*m.sqrt(x[17]**2 + 1) + 0.01*m.sqrt(x[18]**2 + 1)
        + 0.01*m.sqrt(x[18]**2 + 1) + 0.01*m.sqrt(x[19]**2 + 1) + 0.01*m.sqrt(x[19]**2 + 1)
        + 0.01*m.sqrt(x[20]**2 + 1) + 0.01*m.sqrt(x[20]**2 + 1) + 0.01*m.sqrt(x[21]**2 + 1)
        + 0.01*m.sqrt(x[21]**2 + 1) + 0.01*m.sqrt(x[22]**2 + 1) + 0.01*m.sqrt(x[22]**2 + 1)
        + 0.01*m.sqrt(x[23]**2 + 1) + 0.01*m.sqrt(x[23]**2 + 1) + 0.01*m.sqrt(x[24]**2 + 1)
        + 0.01*m.sqrt(x[24]**2 + 1) + 0.01*m.sqrt(x[25]**2 + 1) + 0.01*m.sqrt(x[25]**2 + 1)
        + 0.01*m.sqrt(x[26]**2 + 1) + 0.01*m.sqrt(x[26]**2 + 1) + 0.01*m.sqrt(x[27]**2 + 1)
        + 0.01*m.sqrt(x[27]**2 + 1) + 0.01*m.sqrt(x[28]**2 + 1) + 0.01*m.sqrt(x[28]**2 + 1)
        + 0.01*m.sqrt(x[29]**2 + 1) + 0.01*m.sqrt(x[29]**2 + 1) + 0.01*m.sqrt(x[30]**2 + 1)
        + 0.01*m.sqrt(x[30]**2 + 1) + 0.01*m.sqrt(x[31]**2 + 1) + 0.01*m.sqrt(x[31]**2 + 1)
        + 0.01*m.sqrt(x[32]**2 + 1) + 0.01*m.sqrt(x[32]**2 + 1) + 0.01*m.sqrt(x[33]**2 + 1)
        + 0.01*m.sqrt(x[33]**2 + 1) + 0.01*m.sqrt(x[34]**2 + 1) + 0.01*m.sqrt(x[34]**2 + 1)
        + 0.01*m.sqrt(x[35]**2 + 1) + 0.01*m.sqrt(x[35]**2 + 1) + 0.01*m.sqrt(x[36]**2 + 1)
        + 0.01*m.sqrt(x[36]**2 + 1) + 0.01*m.sqrt(x[37]**2 + 1) + 0.01*m.sqrt(x[37]**2 + 1)
        + 0.01*m.sqrt(x[38]**2 + 1) + 0.01*m.sqrt(x[38]**2 + 1) + 0.01*m.sqrt(x[39]**2 + 1)
        + 0.01*m.sqrt(x[39]**2 + 1) + 0.01*m.sqrt(x[40]**2 + 1))
    t1 = m.Intermediate(0.01*m.sqrt(x[40]**2 + 1) + 0.01*m.sqrt(x[41]**2 + 1) + 0.01*m.sqrt(x[41]**2 + 1)
        + 0.01*m.sqrt(x[42]**2 + 1) + 0.01*m.sqrt(x[42]**2 + 1) + 0.01*m.sqrt(x[43]**2 + 1)
        + 0.01*m.sqrt(x[43]**2 + 1) + 0.01*m.sqrt(x[44]**2 + 1) + 0.01*m.sqrt(x[44]**2 + 1)
        + 0.01*m.sqrt(x[45]**2 + 1) + 0.01*m.sqrt(x[45]**2 + 1) + 0.01*m.sqrt(x[46]**2 + 1)
        + 0.01*m.sqrt(x[46]**2 + 1) + 0.01*m.sqrt(x[47]**2 + 1) + 0.01*m.sqrt(x[47]**2 + 1)
        + 0.01*m.sqrt(x[48]**2 + 1) + 0.01*m.sqrt(x[48]**2 + 1) + 0.01*m.sqrt(x[49]**2 + 1)
        + 0.01*m.sqrt(x[49]**2 + 1) + 0.01*m.sqrt(x[50]**2 + 1))
    m.Equation(t0 + t1 == 4)
    m.Equation(x[52] - 0.01*x[0] - 0.01*x[1] - x[51] == 0)
    m.Equation(x[53] - 0.01*x[1] - 0.01*x[2] - x[52] == 0)
    m.Equation(x[54] - 0.01*x[2] - 0.01*x[3] - x[53] == 0)
    m.Equation(x[55] - 0.01*x[3] - 0.01*x[4] - x[54] == 0)
    m.Equation(x[56] - 0.01*x[4] - 0.01*x[5] - x[55] == 0)
    m.Equation(x[57] - 0.01*x[5] - 0.01*x[6] - x[56] == 0)
    m.Equation(x[58] - 0.01*x[6] - 0.01*x[7] - x[57] == 0)
    m.Equation(x[59] - 0.01*x[7] - 0.01*x[8] - x[58] == 0)
    m.Equation(x[60] - 0.01*x[8] - 0.01*x[9] - x[59] == 0)
    m.Equation(x[61] - 0.01*x[9] - 0.01*x[10] - x[60] == 0)
    m.Equation(x[62] - 0.01*x[10] - 0.01*x[11] - x[61] == 0)
    m.Equation(x[63] - 0.01*x[11] - 0.01*x[12] - x[62] == 0)
    m.Equation(x[64] - 0.01*x[12] - 0.01*x[13] - x[63] == 0)
    m.Equation(x[65] - 0.01*x[13] - 0.01*x[14] - x[64] == 0)
    m.Equation(x[66] - 0.01*x[14] - 0.01*x[15] - x[65] == 0)
    m.Equation(x[67] - 0.01*x[15] - 0.01*x[16] - x[66] == 0)
    m.Equation(x[68] - 0.01*x[16] - 0.01*x[17] - x[67] == 0)
    m.Equation(x[69] - 0.01*x[17] - 0.01*x[18] - x[68] == 0)
    m.Equation(x[70] - 0.01*x[18] - 0.01*x[19] - x[69] == 0)
    m.Equation(x[71] - 0.01*x[19] - 0.01*x[20] - x[70] == 0)
    m.Equation(x[72] - 0.01*x[20] - 0.01*x[21] - x[71] == 0)
    m.Equation(x[73] - 0.01*x[21] - 0.01*x[22] - x[72] == 0)
    m.Equation(x[74] - 0.01*x[22] - 0.01*x[23] - x[73] == 0)
    m.Equation(x[75] - 0.01*x[23] - 0.01*x[24] - x[74] == 0)
    m.Equation(x[76] - 0.01*x[24] - 0.01*x[25] - x[75] == 0)
    m.Equation(x[77] - 0.01*x[25] - 0.01*x[26] - x[76] == 0)
    m.Equation(x[78] - 0.01*x[26] - 0.01*x[27] - x[77] == 0)
    m.Equation(x[79] - 0.01*x[27] - 0.01*x[28] - x[78] == 0)
    m.Equation(x[80] - 0.01*x[28] - 0.01*x[29] - x[79] == 0)
    m.Equation(x[81] - 0.01*x[29] - 0.01*x[30] - x[80] == 0)
    m.Equation(x[82] - 0.01*x[30] - 0.01*x[31] - x[81] == 0)
    m.Equation(x[83] - 0.01*x[31] - 0.01*x[32] - x[82] == 0)
    m.Equation(x[84] - 0.01*x[32] - 0.01*x[33] - x[83] == 0)
    m.Equation(x[85] - 0.01*x[33] - 0.01*x[34] - x[84] == 0)
    m.Equation(x[86] - 0.01*x[34] - 0.01*x[35] - x[85] == 0)
    m.Equation(x[87] - 0.01*x[35] - 0.01*x[36] - x[86] == 0)
    m.Equation(x[88] - 0.01*x[36] - 0.01*x[37] - x[87] == 0)
    m.Equation(x[89] - 0.01*x[37] - 0.01*x[38] - x[88] == 0)
    m.Equation(x[90] - 0.01*x[38] - 0.01*x[39] - x[89] == 0)
    m.Equation(x[91] - 0.01*x[39] - 0.01*x[40] - x[90] == 0)
    m.Equation(x[92] - 0.01*x[40] - 0.01*x[41] - x[91] == 0)
    m.Equation(x[93] - 0.01*x[41] - 0.01*x[42] - x[92] == 0)
    m.Equation(x[94] - 0.01*x[42] - 0.01*x[43] - x[93] == 0)
    m.Equation(x[95] - 0.01*x[43] - 0.01*x[44] - x[94] == 0)
    m.Equation(x[96] - 0.01*x[44] - 0.01*x[45] - x[95] == 0)
    m.Equation(x[97] - 0.01*x[45] - 0.01*x[46] - x[96] == 0)
    m.Equation(x[98] - 0.01*x[46] - 0.01*x[47] - x[97] == 0)
    m.Equation(x[99] - 0.01*x[47] - 0.01*x[48] - x[98] == 0)
    m.Equation(x[100] - 0.01*x[48] - 0.01*x[49] - x[99] == 0)
    m.Equation(x[101] - 0.01*x[49] - 0.01*x[50] - x[100] == 0)
    t2 = m.Intermediate(0.01*(x[51]*m.sqrt(x[0]**2 + 1)) + 0.01*(x[52]*m.sqrt(x[1]**2 + 1)) + 0.01*(x[52]*m.sqrt(x[1]**2 + 1))
        + 0.01*(x[53]*m.sqrt(x[2]**2 + 1)) + 0.01*(x[53]*m.sqrt(x[2]**2 + 1))
        + 0.01*(x[54]*m.sqrt(x[3]**2 + 1)) + 0.01*(x[54]*m.sqrt(x[3]**2 + 1))
        + 0.01*(x[55]*m.sqrt(x[4]**2 + 1)) + 0.01*(x[55]*m.sqrt(x[4]**2 + 1))
        + 0.01*(x[56]*m.sqrt(x[5]**2 + 1)) + 0.01*(x[56]*m.sqrt(x[5]**2 + 1))
        + 0.01*(x[57]*m.sqrt(x[6]**2 + 1)) + 0.01*(x[57]*m.sqrt(x[6]**2 + 1))
        + 0.01*(x[58]*m.sqrt(x[7]**2 + 1)) + 0.01*(x[58]*m.sqrt(x[7]**2 + 1))
        + 0.01*(x[59]*m.sqrt(x[8]**2 + 1)) + 0.01*(x[59]*m.sqrt(x[8]**2 + 1))
        + 0.01*(x[60]*m.sqrt(x[9]**2 + 1)) + 0.01*(x[60]*m.sqrt(x[9]**2 + 1))
        + 0.01*(x[61]*m.sqrt(x[10]**2 + 1)) + 0.01*(x[61]*m.sqrt(x[10]**2 + 1))
        + 0.01*(x[62]*m.sqrt(x[11]**2 + 1)) + 0.01*(x[62]*m.sqrt(x[11]**2 + 1))
        + 0.01*(x[63]*m.sqrt(x[12]**2 + 1)) + 0.01*(x[63]*m.sqrt(x[12]**2 + 1))
        + 0.01*(x[64]*m.sqrt(x[13]**2 + 1)) + 0.01*(x[64]*m.sqrt(x[13]**2 + 1))
        + 0.01*(x[65]*m.sqrt(x[14]**2 + 1)) + 0.01*(x[65]*m.sqrt(x[14]**2 + 1))
        + 0.01*(x[66]*m.sqrt(x[15]**2 + 1)) + 0.01*(x[66]*m.sqrt(x[15]**2 + 1))
        + 0.01*(x[67]*m.sqrt(x[16]**2 + 1)) + 0.01*(x[67]*m.sqrt(x[16]**2 + 1))
        + 0.01*(x[68]*m.sqrt(x[17]**2 + 1)) + 0.01*(x[68]*m.sqrt(x[17]**2 + 1))
        + 0.01*(x[69]*m.sqrt(x[18]**2 + 1)) + 0.01*(x[69]*m.sqrt(x[18]**2 + 1))
        + 0.01*(x[70]*m.sqrt(x[19]**2 + 1)) + 0.01*(x[70]*m.sqrt(x[19]**2 + 1))
        + 0.01*(x[71]*m.sqrt(x[20]**2 + 1)) + 0.01*(x[71]*m.sqrt(x[20]**2 + 1))
        + 0.01*(x[72]*m.sqrt(x[21]**2 + 1)) + 0.01*(x[72]*m.sqrt(x[21]**2 + 1))
        + 0.01*(x[73]*m.sqrt(x[22]**2 + 1)) + 0.01*(x[73]*m.sqrt(x[22]**2 + 1))
        + 0.01*(x[74]*m.sqrt(x[23]**2 + 1)) + 0.01*(x[74]*m.sqrt(x[23]**2 + 1))
        + 0.01*(x[75]*m.sqrt(x[24]**2 + 1)) + 0.01*(x[75]*m.sqrt(x[24]**2 + 1))
        + 0.01*(x[76]*m.sqrt(x[25]**2 + 1)) + 0.01*(x[76]*m.sqrt(x[25]**2 + 1))
        + 0.01*(x[77]*m.sqrt(x[26]**2 + 1)) + 0.01*(x[77]*m.sqrt(x[26]**2 + 1))
        + 0.01*(x[78]*m.sqrt(x[27]**2 + 1)) + 0.01*(x[78]*m.sqrt(x[27]**2 + 1))
        + 0.01*(x[79]*m.sqrt(x[28]**2 + 1)) + 0.01*(x[79]*m.sqrt(x[28]**2 + 1))
        + 0.01*(x[80]*m.sqrt(x[29]**2 + 1)) + 0.01*(x[80]*m.sqrt(x[29]**2 + 1))
        + 0.01*(x[81]*m.sqrt(x[30]**2 + 1)) + 0.01*(x[81]*m.sqrt(x[30]**2 + 1))
        + 0.01*(x[82]*m.sqrt(x[31]**2 + 1)) + 0.01*(x[82]*m.sqrt(x[31]**2 + 1))
        + 0.01*(x[83]*m.sqrt(x[32]**2 + 1)) + 0.01*(x[83]*m.sqrt(x[32]**2 + 1))
        + 0.01*(x[84]*m.sqrt(x[33]**2 + 1)) + 0.01*(x[84]*m.sqrt(x[33]**2 + 1))
        + 0.01*(x[85]*m.sqrt(x[34]**2 + 1)) + 0.01*(x[85]*m.sqrt(x[34]**2 + 1))
        + 0.01*(x[86]*m.sqrt(x[35]**2 + 1)) + 0.01*(x[86]*m.sqrt(x[35]**2 + 1))
        + 0.01*(x[87]*m.sqrt(x[36]**2 + 1)) + 0.01*(x[87]*m.sqrt(x[36]**2 + 1))
        + 0.01*(x[88]*m.sqrt(x[37]**2 + 1)) + 0.01*(x[88]*m.sqrt(x[37]**2 + 1))
        + 0.01*(x[89]*m.sqrt(x[38]**2 + 1)) + 0.01*(x[89]*m.sqrt(x[38]**2 + 1))
        + 0.01*(x[90]*m.sqrt(x[39]**2 + 1)) + 0.01*(x[90]*m.sqrt(x[39]**2 + 1))
        + 0.01*(x[91]*m.sqrt(x[40]**2 + 1)))
    t3 = m.Intermediate(0.01*(x[91]*m.sqrt(x[40]**2 + 1)) + 0.01*(x[92]*m.sqrt(x[41]**2 + 1))
        + 0.01*(x[92]*m.sqrt(x[41]**2 + 1)) + 0.01*(x[93]*m.sqrt(x[42]**2 + 1))
        + 0.01*(x[93]*m.sqrt(x[42]**2 + 1)) + 0.01*(x[94]*m.sqrt(x[43]**2 + 1))
        + 0.01*(x[94]*m.sqrt(x[43]**2 + 1)) + 0.01*(x[95]*m.sqrt(x[44]**2 + 1))
        + 0.01*(x[95]*m.sqrt(x[44]**2 + 1)) + 0.01*(x[96]*m.sqrt(x[45]**2 + 1))
        + 0.01*(x[96]*m.sqrt(x[45]**2 + 1)) + 0.01*(x[97]*m.sqrt(x[46]**2 + 1))
        + 0.01*(x[97]*m.sqrt(x[46]**2 + 1)) + 0.01*(x[98]*m.sqrt(x[47]**2 + 1))
        + 0.01*(x[98]*m.sqrt(x[47]**2 + 1)) + 0.01*(x[99]*m.sqrt(x[48]**2 + 1))
        + 0.01*(x[99]*m.sqrt(x[48]**2 + 1)) + 0.01*(x[100]*m.sqrt(x[49]**2 + 1))
        + 0.01*(x[100]*m.sqrt(x[49]**2 + 1)) + 0.01*(x[101]*m.sqrt(x[50]**2 + 1)))
    m.Minimize(t2 + t3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
