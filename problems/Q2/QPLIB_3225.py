"""QPLIB_3225

Set:          Q2, QPLIB
Application:  quadratic program submitted to QPLIB; application not documented by the source
Type:         NLP, minimize
Solver size:  154 variables (0 integer), 80 equations, 18 slacks
Model:        136 variables, 80 constraints (62 equalities), 901 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    511.5267124, best known (QPLIB qplib.solu)
Checked:      model equals the source; same answer
Source:       QPLIB_3225.qplib
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100000) for _ in range(28)]
    x.append(m.Var(0, lb=0, ub=45))
    x.append(m.Var(0, lb=0, ub=52))
    x.append(m.Var(0, lb=0, ub=189))
    x.append(m.Var(0, lb=0, ub=33))
    x.append(m.Var(0, lb=0, ub=210))
    x.append(m.Var(0, lb=0, ub=24))
    x.append(m.Var(0, lb=0, ub=120))
    x += [m.Var(0, lb=0, ub=30) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=12234))
    x.append(m.Var(0, lb=0, ub=98))
    x.append(m.Var(0, lb=0, ub=656))
    x.append(m.Var(0, lb=0, ub=142))
    x.append(m.Var(0, lb=0, ub=420))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=13))
    x.append(m.Var(0, lb=0, ub=637))
    x.append(m.Var(0, lb=0, ub=24))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=15))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=454))
    x.append(m.Var(0, lb=0, ub=256))
    x.append(m.Var(0, lb=0, ub=139))
    x.append(m.Var(0, lb=0, ub=400))
    x.append(m.Var(0, lb=0, ub=435))
    x.append(m.Var(0, lb=0, ub=37))
    x.append(m.Var(0, lb=0, ub=378))
    x.append(m.Var(0, lb=0, ub=124))
    x.append(m.Var(0, lb=0, ub=245))
    x.append(m.Var(0, lb=0, ub=125))
    x.append(m.Var(0, lb=0, ub=85))
    x.append(m.Var(0, lb=0, ub=14728))
    x.append(m.Var(0, lb=0, ub=124))
    x.append(m.Var(0, lb=0, ub=754))
    x.append(m.Var(0, lb=0, ub=222))
    x.append(m.Var(0, lb=0, ub=459))
    x.append(m.Var(0, lb=0, ub=567))
    x.append(m.Var(0, lb=0, ub=56))
    x.append(m.Var(0, lb=0, ub=768))
    x.append(m.Var(0, lb=0, ub=58))
    x.append(m.Var(0, lb=0, ub=47))
    x.append(m.Var(0, lb=0, ub=367))
    x.append(m.Var(0, lb=0, ub=320))
    x.append(m.Var(0, lb=0, ub=433))
    x.append(m.Var(0, lb=0, ub=589))
    x.append(m.Var(0, lb=0, ub=467))
    x.append(m.Var(0, lb=0, ub=64))
    x += [m.Var(0, lb=0, ub=100000) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=34))
    x += [m.Var(0, lb=0, ub=100000) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=126))
    x += [m.Var(0, lb=0, ub=100000) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=128))
    x += [m.Var(0, lb=0, ub=100000) for _ in range(35)]
    m.Equation(x[76] - x[0] - x[7] - x[14] - x[21] - x[77] - x[78] - x[79] - x[80] - x[81] - x[82] - x[83] == 0)
    m.Equation(x[84] - x[1] - x[8] - x[15] - x[22] - x[85] - x[86] - x[87] - x[88] - x[89] - x[90] - x[91] == 0)
    m.Equation(x[92] - x[2] - x[9] - x[16] - x[23] - x[93] - x[94] - x[95] - x[96] - x[97] - x[98] - x[99] == 0)
    m.Equation(x[100] - x[3] - x[10] - x[17] - x[24] - x[101] - x[102] - x[103] - x[104] - x[105] - x[106] - x[107] == 0)
    m.Equation(-x[4] - x[11] - x[18] - x[25] - x[108] - x[109] - x[110] - x[111] - x[112] - x[113] - x[114] == -120)
    m.Equation(-x[5] - x[12] - x[19] - x[26] - x[115] - x[116] - x[117] - x[118] - x[119] - x[120] - x[121] == -68)
    m.Equation(-x[6] - x[13] - x[20] - x[27] - x[122] - x[123] - x[124] - x[125] - x[126] - x[127] - x[128] == -130)
    m.Equation(x[76] - x[77] - x[85] - x[93] - x[101] - x[108] - x[115] - x[122] - x[129] == 0)
    m.Equation(x[84] - x[78] - x[86] - x[94] - x[102] - x[109] - x[116] - x[123] - x[130] == 0)
    m.Equation(x[92] - x[79] - x[87] - x[95] - x[103] - x[110] - x[117] - x[124] - x[131] == 0)
    m.Equation(x[100] - x[80] - x[88] - x[96] - x[104] - x[111] - x[118] - x[125] - x[132] == 0)
    m.Equation(-x[81] - x[89] - x[97] - x[105] - x[112] - x[119] - x[126] - x[133] == -80)
    m.Equation(-x[82] - x[90] - x[98] - x[106] - x[113] - x[120] - x[127] - x[134] == -58)
    m.Equation(-x[83] - x[91] - x[99] - x[107] - x[114] - x[121] - x[128] - x[135] == -120)
    m.Equation(x[28]*x[76] - 4*x[0] - 4*x[7] - 4*x[21] - 850*x[81] - 112*x[82] - 491*x[83] - x[52]*x[77] - x[58]*x[78]
        - x[64]*x[79] - x[70]*x[80] == 0)
    m.Equation(x[29]*x[76] - 5*x[0] - 6*x[7] - 6*x[14] - 3560*x[81] - 429*x[82] - 476*x[83] - x[53]*x[77]
        - x[59]*x[78] - x[65]*x[79] - x[71]*x[80] == 0)
    m.Equation(x[30]*x[76] - 2*x[7] - 4*x[14] - 2*x[21] - 400*x[81] - 505*x[82] - 197*x[83] - x[54]*x[77]
        - x[60]*x[78] - x[66]*x[79] - x[72]*x[80] == 0)
    m.Equation(x[31]*x[76] - 8*x[0] - 7*x[7] - 5*x[14] - 7*x[21] - 56*x[81] - 266*x[82] - 493*x[83] - x[55]*x[77]
        - x[61]*x[78] - x[67]*x[79] - x[73]*x[80] == 0)
    m.Equation(x[32]*x[76] - 2*x[7] - x[14] - 2*x[21] - 436*x[81] - 481*x[82] - 399*x[83] - x[56]*x[77] - x[62]*x[78]
        - x[68]*x[79] - x[74]*x[80] == 0)
    m.Equation(x[33]*x[76] - 4*x[0] - x[14] - 90*x[81] - 505*x[82] - 495*x[83] - x[57]*x[77] - x[63]*x[78]
        - x[69]*x[79] - x[75]*x[80] == 0)
    m.Equation(x[34]*x[84] - 4*x[1] - 4*x[8] - 4*x[22] - 850*x[89] - 112*x[90] - 491*x[91] - x[52]*x[85] - x[58]*x[86]
        - x[64]*x[87] - x[70]*x[88] == 0)
    m.Equation(x[35]*x[84] - 5*x[1] - 6*x[8] - 6*x[15] - 3560*x[89] - 429*x[90] - 476*x[91] - x[53]*x[85]
        - x[59]*x[86] - x[65]*x[87] - x[71]*x[88] == 0)
    m.Equation(x[36]*x[84] - 2*x[8] - 4*x[15] - 2*x[22] - 400*x[89] - 505*x[90] - 197*x[91] - x[54]*x[85]
        - x[60]*x[86] - x[66]*x[87] - x[72]*x[88] == 0)
    m.Equation(x[37]*x[84] - 8*x[1] - 7*x[8] - 5*x[15] - 7*x[22] - 56*x[89] - 266*x[90] - 493*x[91] - x[55]*x[85]
        - x[61]*x[86] - x[67]*x[87] - x[73]*x[88] == 0)
    m.Equation(x[38]*x[84] - 2*x[8] - x[15] - 2*x[22] - 436*x[89] - 481*x[90] - 399*x[91] - x[56]*x[85] - x[62]*x[86]
        - x[68]*x[87] - x[74]*x[88] == 0)
    m.Equation(x[39]*x[84] - 4*x[1] - x[15] - 90*x[89] - 505*x[90] - 495*x[91] - x[57]*x[85] - x[63]*x[86]
        - x[69]*x[87] - x[75]*x[88] == 0)
    m.Equation(x[40]*x[92] - 4*x[2] - 4*x[9] - 4*x[23] - 850*x[97] - 112*x[98] - 491*x[99] - x[52]*x[93] - x[58]*x[94]
        - x[64]*x[95] - x[70]*x[96] == 0)
    m.Equation(x[41]*x[92] - 5*x[2] - 6*x[9] - 6*x[16] - 3560*x[97] - 429*x[98] - 476*x[99] - x[53]*x[93]
        - x[59]*x[94] - x[65]*x[95] - x[71]*x[96] == 0)
    m.Equation(x[42]*x[92] - 2*x[9] - 4*x[16] - 2*x[23] - 400*x[97] - 505*x[98] - 197*x[99] - x[54]*x[93]
        - x[60]*x[94] - x[66]*x[95] - x[72]*x[96] == 0)
    m.Equation(x[43]*x[92] - 8*x[2] - 7*x[9] - 5*x[16] - 7*x[23] - 56*x[97] - 266*x[98] - 493*x[99] - x[55]*x[93]
        - x[61]*x[94] - x[67]*x[95] - x[73]*x[96] == 0)
    m.Equation(x[44]*x[92] - 2*x[9] - x[16] - 2*x[23] - 436*x[97] - 481*x[98] - 399*x[99] - x[56]*x[93] - x[62]*x[94]
        - x[68]*x[95] - x[74]*x[96] == 0)
    m.Equation(x[45]*x[92] - 4*x[2] - x[16] - 90*x[97] - 505*x[98] - 495*x[99] - x[57]*x[93] - x[63]*x[94]
        - x[69]*x[95] - x[75]*x[96] == 0)
    m.Equation(x[46]*x[100] - 4*x[3] - 4*x[10] - 4*x[24] - 850*x[105] - 112*x[106] - 491*x[107] - x[52]*x[101]
        - x[58]*x[102] - x[64]*x[103] - x[70]*x[104] == 0)
    m.Equation(x[47]*x[100] - 5*x[3] - 6*x[10] - 6*x[17] - 3560*x[105] - 429*x[106] - 476*x[107] - x[53]*x[101]
        - x[59]*x[102] - x[65]*x[103] - x[71]*x[104] == 0)
    m.Equation(x[48]*x[100] - 2*x[10] - 4*x[17] - 2*x[24] - 400*x[105] - 505*x[106] - 197*x[107] - x[54]*x[101]
        - x[60]*x[102] - x[66]*x[103] - x[72]*x[104] == 0)
    m.Equation(x[49]*x[100] - 8*x[3] - 7*x[10] - 5*x[17] - 7*x[24] - 56*x[105] - 266*x[106] - 493*x[107]
        - x[55]*x[101] - x[61]*x[102] - x[67]*x[103] - x[73]*x[104] == 0)
    m.Equation(x[50]*x[100] - 2*x[10] - x[17] - 2*x[24] - 436*x[105] - 481*x[106] - 399*x[107] - x[56]*x[101]
        - x[62]*x[102] - x[68]*x[103] - x[74]*x[104] == 0)
    m.Equation(x[51]*x[100] - 4*x[3] - x[17] - 90*x[105] - 505*x[106] - 495*x[107] - x[57]*x[101] - x[63]*x[102]
        - x[69]*x[103] - x[75]*x[104] == 0)
    m.Equation(-(4*x[4]) - 4*x[11] - 4*x[25] - 850*x[112] - 112*x[113] - 491*x[114] - x[52]*x[108] - x[58]*x[109]
        - x[64]*x[110] - x[70]*x[111] >= -42000)
    m.Equation(-(5*x[4]) - 6*x[11] - 6*x[18] - 3560*x[112] - 429*x[113] - 476*x[114] - x[53]*x[108] - x[59]*x[109]
        - x[65]*x[110] - x[71]*x[111] >= -5760)
    m.Equation(-(2*x[11]) - 4*x[18] - 2*x[25] - 400*x[112] - 505*x[113] - 197*x[114] - x[54]*x[108] - x[60]*x[109]
        - x[66]*x[110] - x[72]*x[111] >= -31200)
    m.Equation(-(8*x[4]) - 7*x[11] - 5*x[18] - 7*x[25] - 56*x[112] - 266*x[113] - 493*x[114] - x[55]*x[108]
        - x[61]*x[109] - x[67]*x[110] - x[73]*x[111] >= -2520)
    m.Equation(-(2*x[11]) - x[18] - 2*x[25] - 436*x[112] - 481*x[113] - 399*x[114] - x[56]*x[108] - x[62]*x[109]
        - x[68]*x[110] - x[74]*x[111] >= -33360)
    m.Equation(-(4*x[4]) - x[18] - 90*x[112] - 505*x[113] - 495*x[114] - x[57]*x[108] - x[63]*x[109] - x[69]*x[110]
        - x[75]*x[111] >= -1440)
    m.Equation(-(4*x[5]) - 4*x[12] - 4*x[26] - 850*x[119] - 112*x[120] - 491*x[121] - x[52]*x[115] - x[58]*x[116]
        - x[64]*x[117] - x[70]*x[118] >= -2924)
    m.Equation(-(5*x[5]) - 6*x[12] - 6*x[19] - 3560*x[119] - 429*x[120] - 476*x[121] - x[53]*x[115] - x[59]*x[116]
        - x[65]*x[117] - x[71]*x[118] >= -23256)
    m.Equation(-(2*x[12]) - 4*x[19] - 2*x[26] - 400*x[119] - 505*x[120] - 197*x[121] - x[54]*x[115] - x[60]*x[116]
        - x[66]*x[117] - x[72]*x[118] >= -15776)
    m.Equation(-(8*x[5]) - 7*x[12] - 5*x[19] - 7*x[26] - 56*x[119] - 266*x[120] - 493*x[121] - x[55]*x[115]
        - x[61]*x[116] - x[67]*x[117] - x[73]*x[118] >= -18020)
    m.Equation(-(2*x[12]) - x[19] - 2*x[26] - 436*x[119] - 481*x[120] - 399*x[121] - x[56]*x[115] - x[62]*x[116]
        - x[68]*x[117] - x[74]*x[118] >= -26724)
    m.Equation(-(4*x[5]) - x[19] - 90*x[119] - 505*x[120] - 495*x[121] - x[57]*x[115] - x[63]*x[116] - x[69]*x[117]
        - x[75]*x[118] >= -20332)
    m.Equation(-(4*x[6]) - 4*x[13] - 4*x[27] - 850*x[126] - 112*x[127] - 491*x[128] - x[52]*x[122] - x[58]*x[123]
        - x[64]*x[124] - x[70]*x[125] >= -58760)
    m.Equation(-(5*x[6]) - 6*x[13] - 6*x[20] - 3560*x[126] - 429*x[127] - 476*x[128] - x[53]*x[122] - x[59]*x[123]
        - x[65]*x[124] - x[71]*x[125] >= -8320)
    m.Equation(-(2*x[13]) - 4*x[20] - 2*x[27] - 400*x[126] - 505*x[127] - 197*x[128] - x[54]*x[122] - x[60]*x[123]
        - x[66]*x[124] - x[72]*x[125] >= -1300)
    m.Equation(-(8*x[6]) - 7*x[13] - 5*x[20] - 7*x[27] - 56*x[126] - 266*x[127] - 493*x[128] - x[55]*x[122]
        - x[61]*x[123] - x[67]*x[124] - x[73]*x[125] >= -43420)
    m.Equation(-(2*x[13]) - x[20] - 2*x[27] - 436*x[126] - 481*x[127] - 399*x[128] - x[56]*x[122] - x[62]*x[123]
        - x[68]*x[124] - x[74]*x[125] >= -18590)
    m.Equation(-(4*x[6]) - x[20] - 90*x[126] - 505*x[127] - 495*x[128] - x[57]*x[122] - x[63]*x[123] - x[69]*x[124]
        - x[75]*x[125] >= -31720)
    m.Equation(x[28]*x[76] - x[52]*x[76] == -6016)
    m.Equation(x[29]*x[76] - x[53]*x[76] == -22272)
    m.Equation(x[30]*x[76] - x[54]*x[76] == -15744)
    m.Equation(x[31]*x[76] - x[55]*x[76] == -256)
    m.Equation(x[32]*x[76] - x[56]*x[76] == -10752)
    m.Equation(x[33]*x[76] - x[57]*x[76] == -6400)
    m.Equation(x[34]*x[84] - x[58]*x[84] == -4250)
    m.Equation(x[35]*x[84] - x[59]*x[84] == -3230)
    m.Equation(x[36]*x[84] - x[60]*x[84] == -1870)
    m.Equation(x[37]*x[84] - x[61]*x[84] == -84796)
    m.Equation(x[38]*x[84] - x[62]*x[84] == -884)
    m.Equation(x[39]*x[84] - x[63]*x[84] == -3332)
    m.Equation(x[40]*x[92] - x[64]*x[92] == -10080)
    m.Equation(x[41]*x[92] - x[65]*x[92] == -4914)
    m.Equation(x[42]*x[92] - x[66]*x[92] == -46242)
    m.Equation(x[43]*x[92] - x[67]*x[92] == -5418)
    m.Equation(x[44]*x[92] - x[68]*x[92] == -16506)
    m.Equation(x[45]*x[92] - x[69]*x[92] == -4284)
    m.Equation(x[46]*x[100] - x[70]*x[100] == -3456)
    m.Equation(x[47]*x[100] - x[71]*x[100] == -43776)
    m.Equation(x[48]*x[100] - x[72]*x[100] == -39040)
    m.Equation(x[49]*x[100] - x[73]*x[100] == -52224)
    m.Equation(x[50]*x[100] - x[74]*x[100] == -17280)
    m.Equation(x[51]*x[100] - x[75]*x[100] == -27008)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25]
        + x[26] + x[27])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
