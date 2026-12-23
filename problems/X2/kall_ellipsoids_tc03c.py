"""kall_ellipsoids_tc03c

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  220 variables (0 integer), 196 equations, 27 slacks
Model:        193 variables, 196 constraints (169 equalities), 382 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: sqrt
Reference:    36.45355826, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kall_ellipsoids_tc03c.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(36)]
    x += [m.Var(0, lb=-1.69454444444444, ub=1.69454444444444) for _ in range(3)]
    x.append(m.Var(0, lb=-1.69444444444444, ub=1.69444444444444))
    x += [m.Var(0, lb=-1.69454444444444, ub=1.69454444444444) for _ in range(2)]
    x += [m.Var(0, lb=-1.69444444444444, ub=1.69444444444444) for _ in range(2)]
    x.append(m.Var(0, lb=-1.69454444444444, ub=1.69454444444444))
    x += [m.Var(0, lb=-5.34037777777778, ub=5.34037777777778) for _ in range(3)]
    x.append(m.Var(0, lb=-5.34027777777778, ub=5.34027777777778))
    x += [m.Var(0, lb=-5.34037777777778, ub=5.34037777777778) for _ in range(2)]
    x += [m.Var(0, lb=-5.34027777777778, ub=5.34027777777778) for _ in range(2)]
    x.append(m.Var(0, lb=-5.34037777777778, ub=5.34037777777778))
    x += [m.Var(0, lb=-3.48536077097506, ub=3.48536077097506) for _ in range(3)]
    x.append(m.Var(0, lb=-3.48526077097506, ub=3.48526077097506))
    x += [m.Var(0, lb=-3.48536077097506, ub=3.48536077097506) for _ in range(2)]
    x += [m.Var(0, lb=-3.48526077097506, ub=3.48526077097506) for _ in range(2)]
    x.append(m.Var(0, lb=-3.48536077097506, ub=3.48536077097506))
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x += [m.Var(1, lb=-1, ub=1) for _ in range(2)]
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x += [m.Var(1, lb=-1, ub=1) for _ in range(2)]
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(9)]
    x += [m.Var(0.333333333333333, lb=0.333333333333333, ub=0.666666666666667) for _ in range(3)]
    x += [m.Var(1.25, lb=1.25, ub=2.08333333333333) for _ in range(3)]
    x += [m.Var(0.666666666666667, lb=0.666666666666667, ub=1.42857142857143) for _ in range(3)]
    x += [m.Var(2, lb=2, ub=9) for _ in range(3)]
    x += [m.Var(0, lb=-1, ub=1) for _ in range(54)]
    x.append(m.Var(18.9752196276824, lb=18.9752196276824))
    x += [m.Var(1, lb=1, ub=8) for _ in range(3)]
    x += [m.Var(0.6, lb=0.6, ub=8.4) for _ in range(3)]
    x += [m.Var(0.7, lb=0.7, ub=8.3) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=20))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    m.Equation(x[165] - x[108]*x[109]*x[110] == 0)
    m.Equation(x[63]*x[67]*x[71] - x[63]*x[68]*x[70] - x[64]*x[66]*x[71] + x[64]*x[69]*x[68] + x[66]*x[65]*x[70]
        - x[65]*x[67]*x[69] == 1)
    m.Equation(x[72]*x[76]*x[80] - x[72]*x[77]*x[79] - x[73]*x[75]*x[80] + x[73]*x[78]*x[77] + x[75]*x[74]*x[79]
        - x[74]*x[76]*x[78] == 1)
    m.Equation(x[81]*x[85]*x[89] - x[81]*x[86]*x[88] - x[82]*x[84]*x[89] + x[82]*x[87]*x[86] + x[84]*x[83]*x[88]
        - x[83]*x[85]*x[87] == 1)
    m.Equation(x[99]**2 - x[40]*x[44] + x[41]*x[43] == 0)
    m.Equation(x[102]**2 - x[49]*x[53] + x[50]*x[52] == 0)
    m.Equation(x[105]**2 - x[58]*x[62] + x[59]*x[61] == 0)
    m.Equation(x[100]**2 - x[36]*x[44] + x[38]*x[42] == 0)
    m.Equation(x[103]**2 - x[45]*x[53] + x[47]*x[51] == 0)
    m.Equation(x[106]**2 - x[54]*x[62] + x[56]*x[60] == 0)
    m.Equation(x[101]**2 - x[36]*x[40] + x[37]*x[39] == 0)
    m.Equation(x[104]**2 - x[45]*x[49] + x[46]*x[48] == 0)
    m.Equation(x[107]**2 - x[54]*x[58] + x[55]*x[57] == 0)
    m.Equation(x[90]**2 + x[91]**2 + x[92]**2 == 1)
    m.Equation(x[93]**2 + x[94]**2 + x[95]**2 == 1)
    m.Equation(x[96]**2 + x[97]**2 + x[98]**2 == 1)
    m.Equation(x[111] - x[63]*x[63] == 0)
    m.Equation(x[112] - x[64]*x[64] == 0)
    m.Equation(x[113] - x[65]*x[65] == 0)
    m.Equation(x[114] - x[63]*x[66] == 0)
    m.Equation(x[115] - x[64]*x[67] == 0)
    m.Equation(x[116] - x[65]*x[68] == 0)
    m.Equation(x[117] - x[63]*x[69] == 0)
    m.Equation(x[118] - x[64]*x[70] == 0)
    m.Equation(x[119] - x[65]*x[71] == 0)
    m.Equation(x[120] - x[66]*x[66] == 0)
    m.Equation(x[121] - x[67]*x[67] == 0)
    m.Equation(x[122] - x[68]*x[68] == 0)
    m.Equation(x[123] - x[66]*x[69] == 0)
    m.Equation(x[124] - x[67]*x[70] == 0)
    m.Equation(x[125] - x[68]*x[71] == 0)
    m.Equation(x[126] - x[69]*x[69] == 0)
    m.Equation(x[127] - x[70]*x[70] == 0)
    m.Equation(x[128] - x[71]*x[71] == 0)
    m.Equation(x[129] - x[72]*x[72] == 0)
    m.Equation(x[130] - x[73]*x[73] == 0)
    m.Equation(x[131] - x[74]*x[74] == 0)
    m.Equation(x[132] - x[72]*x[75] == 0)
    m.Equation(x[133] - x[73]*x[76] == 0)
    m.Equation(x[134] - x[74]*x[77] == 0)
    m.Equation(x[135] - x[72]*x[78] == 0)
    m.Equation(x[136] - x[73]*x[79] == 0)
    m.Equation(x[137] - x[74]*x[80] == 0)
    m.Equation(x[138] - x[75]*x[75] == 0)
    m.Equation(x[139] - x[76]*x[76] == 0)
    m.Equation(x[140] - x[77]*x[77] == 0)
    m.Equation(x[141] - x[75]*x[78] == 0)
    m.Equation(x[142] - x[76]*x[79] == 0)
    m.Equation(x[143] - x[77]*x[80] == 0)
    m.Equation(x[144] - x[78]*x[78] == 0)
    m.Equation(x[145] - x[79]*x[79] == 0)
    m.Equation(x[146] - x[80]*x[80] == 0)
    m.Equation(x[147] - x[81]*x[81] == 0)
    m.Equation(x[148] - x[82]*x[82] == 0)
    m.Equation(x[149] - x[83]*x[83] == 0)
    m.Equation(x[150] - x[81]*x[84] == 0)
    m.Equation(x[151] - x[82]*x[85] == 0)
    m.Equation(x[152] - x[83]*x[86] == 0)
    m.Equation(x[153] - x[81]*x[87] == 0)
    m.Equation(x[154] - x[82]*x[88] == 0)
    m.Equation(x[155] - x[83]*x[89] == 0)
    m.Equation(x[156] - x[84]*x[84] == 0)
    m.Equation(x[157] - x[85]*x[85] == 0)
    m.Equation(x[158] - x[86]*x[86] == 0)
    m.Equation(x[159] - x[84]*x[87] == 0)
    m.Equation(x[160] - x[85]*x[88] == 0)
    m.Equation(x[161] - x[86]*x[89] == 0)
    m.Equation(x[162] - x[87]*x[87] == 0)
    m.Equation(x[163] - x[88]*x[88] == 0)
    m.Equation(x[164] - x[89]*x[89] == 0)
    m.Equation(x[110]**3 - x[165] <= 0)
    m.Equation(x[90]*x[27] + x[91]*x[28] + x[92]*x[29]
        - m.sqrt((x[0]*x[90])**2 + (x[3]*x[91])**2 + (x[6]*x[92])**2 + (x[1]*x[90])**2 + (x[4]*x[91])**2
        + (x[7]*x[92])**2 + (x[2]*x[90])**2 + (x[5]*x[91])**2 + (x[8]*x[92])**2)
        - m.sqrt((x[9]*x[90])**2 + (x[12]*x[91])**2 + (x[15]*x[92])**2 + (x[10]*x[90])**2 + (x[13]*x[91])**2
        + (x[16]*x[92])**2 + (x[11]*x[90])**2 + (x[14]*x[91])**2 + (x[17]*x[92])**2) >= 0)
    m.Equation(x[93]*x[30] + x[94]*x[31] + x[95]*x[32]
        - m.sqrt((x[0]*x[93])**2 + (x[3]*x[94])**2 + (x[6]*x[95])**2 + (x[1]*x[93])**2 + (x[4]*x[94])**2
        + (x[7]*x[95])**2 + (x[2]*x[93])**2 + (x[5]*x[94])**2 + (x[8]*x[95])**2)
        - m.sqrt((x[18]*x[93])**2 + (x[21]*x[94])**2 + (x[24]*x[95])**2 + (x[19]*x[93])**2 + (x[22]*x[94])**2
        + (x[25]*x[95])**2 + (x[20]*x[93])**2 + (x[23]*x[94])**2 + (x[26]*x[95])**2) >= 0)
    m.Equation(x[96]*x[33] + x[97]*x[34] + x[98]*x[35]
        - m.sqrt((x[9]*x[96])**2 + (x[12]*x[97])**2 + (x[15]*x[98])**2 + (x[10]*x[96])**2 + (x[13]*x[97])**2
        + (x[16]*x[98])**2 + (x[11]*x[96])**2 + (x[14]*x[97])**2 + (x[17]*x[98])**2)
        - m.sqrt((x[18]*x[96])**2 + (x[21]*x[97])**2 + (x[24]*x[98])**2 + (x[19]*x[96])**2 + (x[22]*x[97])**2
        + (x[25]*x[98])**2 + (x[20]*x[96])**2 + (x[23]*x[97])**2 + (x[26]*x[98])**2) >= 0)
    m.Equation(x[111] + x[112] + x[113] == 1)
    m.Equation(x[114] + x[115] + x[116] == 0)
    m.Equation(x[117] + x[118] + x[119] == 0)
    m.Equation(x[120] + x[121] + x[122] == 1)
    m.Equation(x[123] + x[124] + x[125] == 0)
    m.Equation(x[126] + x[127] + x[128] == 1)
    m.Equation(x[129] + x[130] + x[131] == 1)
    m.Equation(x[132] + x[133] + x[134] == 0)
    m.Equation(x[135] + x[136] + x[137] == 0)
    m.Equation(x[138] + x[139] + x[140] == 1)
    m.Equation(x[141] + x[142] + x[143] == 0)
    m.Equation(x[144] + x[145] + x[146] == 1)
    m.Equation(x[147] + x[148] + x[149] == 1)
    m.Equation(x[150] + x[151] + x[152] == 0)
    m.Equation(x[153] + x[154] + x[155] == 0)
    m.Equation(x[156] + x[157] + x[158] == 1)
    m.Equation(x[159] + x[160] + x[161] == 0)
    m.Equation(x[162] + x[163] + x[164] == 1)
    m.Equation(x[36] - 0.25*x[111] - 0.444444444444444*x[112] - x[113] == 0)
    m.Equation(x[37] - 0.25*x[114] - 0.444444444444444*x[115] - x[116] == 0)
    m.Equation(x[38] - 0.25*x[117] - 0.444444444444444*x[118] - x[119] == 0)
    m.Equation(x[40] - 0.25*x[120] - 0.444444444444444*x[121] - x[122] == 0)
    m.Equation(x[41] - 0.25*x[123] - 0.444444444444444*x[124] - x[125] == 0)
    m.Equation(x[44] - 0.25*x[126] - 0.444444444444444*x[127] - x[128] == 0)
    m.Equation(x[45] - x[129] - 1.5625*x[130] - 2.77777777777778*x[131] == 0)
    m.Equation(x[46] - x[132] - 1.5625*x[133] - 2.77777777777778*x[134] == 0)
    m.Equation(x[47] - x[135] - 1.5625*x[136] - 2.77777777777778*x[137] == 0)
    m.Equation(x[49] - x[138] - 1.5625*x[139] - 2.77777777777778*x[140] == 0)
    m.Equation(x[50] - x[141] - 1.5625*x[142] - 2.77777777777778*x[143] == 0)
    m.Equation(x[53] - x[144] - 1.5625*x[145] - 2.77777777777778*x[146] == 0)
    m.Equation(x[54] - 0.444444444444444*x[147] - x[148] - 2.04081632653061*x[149] == 0)
    m.Equation(x[55] - 0.444444444444444*x[150] - x[151] - 2.04081632653061*x[152] == 0)
    m.Equation(x[56] - 0.444444444444444*x[153] - x[154] - 2.04081632653061*x[155] == 0)
    m.Equation(x[58] - 0.444444444444444*x[156] - x[157] - 2.04081632653061*x[158] == 0)
    m.Equation(x[59] - 0.444444444444444*x[159] - x[160] - 2.04081632653061*x[161] == 0)
    m.Equation(x[62] - 0.444444444444444*x[162] - x[163] - 2.04081632653061*x[164] == 0)
    m.Equation(x[39] - x[37] == 0)
    m.Equation(x[42] - x[38] == 0)
    m.Equation(x[43] - x[41] == 0)
    m.Equation(x[48] - x[46] == 0)
    m.Equation(x[51] - x[47] == 0)
    m.Equation(x[52] - x[50] == 0)
    m.Equation(x[57] - x[55] == 0)
    m.Equation(x[60] - x[56] == 0)
    m.Equation(x[61] - x[59] == 0)
    m.Equation(x[166] - x[108] <= -1)
    m.Equation(x[167] - x[109] <= -1)
    m.Equation(x[168] - x[110] <= -1)
    m.Equation(x[169] - x[108] <= -0.6)
    m.Equation(x[170] - x[109] <= -0.6)
    m.Equation(x[171] - x[110] <= -0.6)
    m.Equation(x[172] - x[108] <= -0.7)
    m.Equation(x[173] - x[109] <= -0.7)
    m.Equation(x[174] - x[110] <= -0.7)
    m.Equation(3*x[99] - x[166] + x[175] == 0)
    m.Equation(3*x[100] - x[167] + x[176] == 0)
    m.Equation(3*x[101] - x[168] + x[177] == 0)
    m.Equation(0.48*x[102] - x[169] + x[178] == 0)
    m.Equation(0.48*x[103] - x[170] + x[179] == 0)
    m.Equation(0.48*x[104] - x[171] + x[180] == 0)
    m.Equation(1.05*x[105] - x[172] + x[181] == 0)
    m.Equation(1.05*x[106] - x[173] + x[182] == 0)
    m.Equation(1.05*x[107] - x[174] + x[183] == 0)
    m.Equation(x[184] - 3*x[99] - x[166] == 0)
    m.Equation(x[185] - 3*x[100] - x[167] == 0)
    m.Equation(x[186] - 3*x[101] - x[168] == 0)
    m.Equation(x[187] - 0.48*x[102] - x[169] == 0)
    m.Equation(x[188] - 0.48*x[103] - x[170] == 0)
    m.Equation(x[189] - 0.48*x[104] - x[171] == 0)
    m.Equation(x[190] - 1.05*x[105] - x[172] == 0)
    m.Equation(x[191] - 1.05*x[106] - x[173] == 0)
    m.Equation(x[192] - 1.05*x[107] - x[174] == 0)
    m.Equation(x[184] - x[108] <= 0)
    m.Equation(x[185] - x[109] <= 0)
    m.Equation(x[186] - x[110] <= 0)
    m.Equation(x[187] - x[108] <= 0)
    m.Equation(x[188] - x[109] <= 0)
    m.Equation(x[189] - x[110] <= 0)
    m.Equation(x[190] - x[108] <= 0)
    m.Equation(x[191] - x[109] <= 0)
    m.Equation(x[192] - x[110] <= 0)
    m.Equation(x[108] - x[109] >= 0)
    m.Equation(x[109] - x[110] >= 0)
    m.Equation(x[166] - 0.5*x[108] <= 0)
    m.Equation(x[167] - 0.5*x[109] <= 0)
    m.Equation(x[168] - 0.5*x[110] <= 0)
    m.Equation(x[27] - x[166] + x[169] == 0)
    m.Equation(x[28] - x[167] + x[170] == 0)
    m.Equation(x[29] - x[168] + x[171] == 0)
    m.Equation(x[30] - x[166] + x[172] == 0)
    m.Equation(x[31] - x[167] + x[173] == 0)
    m.Equation(x[32] - x[168] + x[174] == 0)
    m.Equation(x[33] - x[169] + x[172] == 0)
    m.Equation(x[34] - x[170] + x[173] == 0)
    m.Equation(x[35] - x[171] + x[174] == 0)
    m.Equation(x[0] - 2*x[63] == 0)
    m.Equation(x[1] - 1.5*x[64] == 0)
    m.Equation(x[2] - x[65] == 0)
    m.Equation(x[3] - 2*x[66] == 0)
    m.Equation(x[4] - 1.5*x[67] == 0)
    m.Equation(x[5] - x[68] == 0)
    m.Equation(x[6] - 2*x[69] == 0)
    m.Equation(x[7] - 1.5*x[70] == 0)
    m.Equation(x[8] - x[71] == 0)
    m.Equation(x[9] - x[72] == 0)
    m.Equation(x[10] - 0.8*x[73] == 0)
    m.Equation(x[11] - 0.6*x[74] == 0)
    m.Equation(x[12] - x[75] == 0)
    m.Equation(x[13] - 0.8*x[76] == 0)
    m.Equation(x[14] - 0.6*x[77] == 0)
    m.Equation(x[15] - x[78] == 0)
    m.Equation(x[16] - 0.8*x[79] == 0)
    m.Equation(x[17] - 0.6*x[80] == 0)
    m.Equation(x[18] - 1.5*x[81] == 0)
    m.Equation(x[19] - x[82] == 0)
    m.Equation(x[20] - 0.7*x[83] == 0)
    m.Equation(x[21] - 1.5*x[84] == 0)
    m.Equation(x[22] - x[85] == 0)
    m.Equation(x[23] - 0.7*x[86] == 0)
    m.Equation(x[24] - 1.5*x[87] == 0)
    m.Equation(x[25] - x[88] == 0)
    m.Equation(x[26] - 0.7*x[89] == 0)
    m.Minimize(x[165])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
