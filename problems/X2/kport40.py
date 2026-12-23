"""kport40

Set:          X2, MINLPLib
Application:  Portfolio Optimization
Type:         MINLP, minimize
Solver size:  253 variables (91 integer), 48 equations, 9 slacks
Model:        244 variables, 48 constraints (39 equalities), 170 linear or quadratic nonzeros
Features:     nonconvex; mixed binary and integer; nonlinear constraints; functions: powers; fixed variables
Reference:    37.17581241, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kport40.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.4, lb=0.4, ub=1) for _ in range(111)]
    x.append(m.Var(99, lb=20))
    x.append(m.Var(99, lb=52.5))
    x.append(m.Var(151.25, lb=151.25))
    x += [m.Var(0, lb=0, ub=28, integer=integer) for _ in range(8)]
    x += [m.Var(0, lb=0, ub=27, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x.append(m.Var(0, lb=0, ub=27, integer=integer))
    x += [m.Var(0, lb=0, ub=22, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=17, integer=integer))
    x.append(m.Var(0, lb=0, ub=12, integer=integer))
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x += [m.Var(0, lb=0, ub=2, integer=integer) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=28, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=17, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=10, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=2, integer=integer) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=28, integer=integer) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=13, integer=integer))
    x += [m.Var(0, lb=0, ub=10, integer=integer) for _ in range(2)]
    x.append(m.Param(0))
    x.append(m.Var(0, lb=0, ub=10, integer=integer))
    x += [m.Var(0, lb=0, ub=8, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=6, integer=integer))
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x += [m.Param(0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=18, integer=integer))
    x.append(m.Var(0, lb=0, ub=17, integer=integer))
    x += [m.Var(0, lb=0, ub=6, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=3, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x += [m.Param(0) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=28, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=14, integer=integer))
    x.append(m.Var(0, lb=0, ub=28, integer=integer))
    x.append(m.Var(0, lb=0, ub=18, integer=integer))
    x += [m.Var(0, lb=0, ub=17, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x += [m.Var(0, lb=0, ub=3, integer=integer) for _ in range(2)]
    x.append(m.Param(0))
    x.append(m.Var(0, lb=0, ub=3, integer=integer))
    x += [m.Var(0, lb=0, ub=2, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x += [m.Param(0) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=6, integer=integer))
    x.append(m.Var(0, lb=0, ub=5, integer=integer))
    x += [m.Var(0, lb=0, ub=2, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x += [m.Param(0) for _ in range(9)]
    x += [m.Var(0) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(37)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(x[225] - 0.98488578017961*x[111]**0.5 - 0.98488578017961*x[112]**0.5 - 0.98488578017961*x[113]**0.5 == 0)
    m.Equation(x[227] - 0.000384615384615385*(x[114]*x[0]*x[111] + x[151]*x[37]*x[112] + x[188]*x[74]*x[113]) == -1)
    m.Equation(x[228] - 0.000434782608695652*(x[115]*x[1]*x[111] + x[152]*x[38]*x[112] + x[189]*x[75]*x[113]) == -1)
    m.Equation(x[229] - 0.00222222222222222*(x[116]*x[2]*x[111] + x[153]*x[39]*x[112] + x[190]*x[76]*x[113]) == -1)
    m.Equation(x[230] - 0.000833333333333333*(x[117]*x[3]*x[111] + x[154]*x[40]*x[112] + x[191]*x[77]*x[113]) == -1)
    m.Equation(x[231] - 0.00178571428571429*(x[118]*x[4]*x[111] + x[155]*x[41]*x[112] + x[192]*x[78]*x[113]) == -1)
    m.Equation(x[232] - 0.00188679245283019*(x[119]*x[5]*x[111] + x[156]*x[42]*x[112] + x[193]*x[79]*x[113]) == -1)
    m.Equation(x[233] - 0.00188679245283019*(x[120]*x[6]*x[111] + x[157]*x[43]*x[112] + x[194]*x[80]*x[113]) == -1)
    m.Equation(x[234] - 0.00714285714285714*(x[121]*x[7]*x[111] + x[158]*x[44]*x[112] + x[195]*x[81]*x[113]) == -1)
    m.Equation(x[235] - 0.00909090909090909*(x[122]*x[8]*x[111] + x[159]*x[45]*x[112] + x[196]*x[82]*x[113]) == -1)
    m.Equation(x[236] - 0.00909090909090909*(x[123]*x[9]*x[111] + x[160]*x[46]*x[112] + x[197]*x[83]*x[113]) == -1)
    m.Equation(x[237] - 0.1*(x[124]*x[10]*x[111] + x[161]*x[47]*x[112] + x[198]*x[84]*x[113]) == -1)
    m.Equation(x[238] - 0.00909090909090909*(x[125]*x[11]*x[111] + x[162]*x[48]*x[112] + x[199]*x[85]*x[113]) == -1)
    m.Equation(x[239] - 0.0111111111111111*(x[126]*x[12]*x[111] + x[163]*x[49]*x[112] + x[200]*x[86]*x[113]) == -1)
    m.Equation(x[240] - 0.0111111111111111*(x[127]*x[13]*x[111] + x[164]*x[50]*x[112] + x[201]*x[87]*x[113]) == -1)
    m.Equation(x[241] - 0.0111111111111111*(x[128]*x[14]*x[111] + x[165]*x[51]*x[112] + x[202]*x[88]*x[113]) == -1)
    m.Equation(x[242] - 0.0142857142857143*(x[129]*x[15]*x[111] + x[166]*x[52]*x[112] + x[203]*x[89]*x[113]) == -1)
    m.Equation(x[243] - 0.02*(x[130]*x[16]*x[111] + x[167]*x[53]*x[112] + x[204]*x[90]*x[113]) == -1)
    m.Equation(x[244] - 0.0333333333333333*(x[131]*x[17]*x[111] + x[168]*x[54]*x[112] + x[205]*x[91]*x[113]) == -1)
    m.Equation(x[245] - 0.1*(x[132]*x[18]*x[111] + x[169]*x[55]*x[112] + x[206]*x[92]*x[113]) == -1)
    m.Equation(x[246] - 0.1*(x[133]*x[19]*x[111] + x[170]*x[56]*x[112] + x[207]*x[93]*x[113]) == -1)
    m.Equation(x[247] - 0.1*(x[134]*x[20]*x[111] + x[171]*x[57]*x[112] + x[208]*x[94]*x[113]) == -1)
    m.Equation(x[248] - 0.00526315789473684*(x[135]*x[21]*x[111] + x[172]*x[58]*x[112] + x[209]*x[95]*x[113]) == -1)
    m.Equation(x[249] - 0.00555555555555556*(x[136]*x[22]*x[111] + x[173]*x[59]*x[112] + x[210]*x[96]*x[113]) == -1)
    m.Equation(x[250] - 0.0142857142857143*(x[137]*x[23]*x[111] + x[174]*x[60]*x[112] + x[211]*x[97]*x[113]) == -1)
    m.Equation(x[251] - 0.0142857142857143*(x[138]*x[24]*x[111] + x[175]*x[61]*x[112] + x[212]*x[98]*x[113]) == -1)
    m.Equation(x[252] - 0.025*(x[139]*x[25]*x[111] + x[176]*x[62]*x[112] + x[213]*x[99]*x[113]) == -1)
    m.Equation(x[253] - 0.025*(x[140]*x[26]*x[111] + x[177]*x[63]*x[112] + x[214]*x[100]*x[113]) == -1)
    m.Equation(x[254] - 0.025*(x[141]*x[27]*x[111] + x[178]*x[64]*x[112] + x[215]*x[101]*x[113]) == -1)
    m.Equation(x[255] - 0.0333333333333333*(x[142]*x[28]*x[111] + x[179]*x[65]*x[112] + x[216]*x[102]*x[113]) == -1)
    m.Equation(x[256] - 0.05*(x[143]*x[29]*x[111] + x[180]*x[66]*x[112] + x[217]*x[103]*x[113]) == -1)
    m.Equation(x[257] - 0.05*(x[144]*x[30]*x[111] + x[181]*x[67]*x[112] + x[218]*x[104]*x[113]) == -1)
    m.Equation(x[258] - 0.05*(x[145]*x[31]*x[111] + x[182]*x[68]*x[112] + x[219]*x[105]*x[113]) == -1)
    m.Equation(x[259] - 0.1*(x[146]*x[32]*x[111] + x[183]*x[69]*x[112] + x[220]*x[106]*x[113]) == -1)
    m.Equation(x[260] - 0.1*(x[147]*x[33]*x[111] + x[184]*x[70]*x[112] + x[221]*x[107]*x[113]) == -1)
    m.Equation(x[261] - 0.1*(x[148]*x[34]*x[111] + x[185]*x[71]*x[112] + x[222]*x[108]*x[113]) == -1)
    m.Equation(x[262] - 0.1*(x[149]*x[35]*x[111] + x[186]*x[72]*x[112] + x[223]*x[109]*x[113]) == -1)
    m.Equation(x[263] - 0.1*(x[150]*x[36]*x[111] + x[187]*x[73]*x[112] + x[224]*x[110]*x[113]) == -1)
    m.Equation(x[226] - 2.45*x[264] - 2.45*x[265] - 2.45*x[266] == 0)
    m.Equation(6*x[114] + 6*x[115] + 6*x[116] + 6*x[117] + 6*x[118] + 6*x[119] + 6*x[120] + 6*x[121] + 6*x[122]
        + 6*x[123] + 6*x[124] + 6*x[125] + 6*x[126] + 6*x[127] + 6*x[128] + 6*x[129] + 6*x[130] + 6*x[131]
        + 6*x[132] + 6*x[133] + 6*x[134] + 6*x[135] + 6*x[136] + 6*x[137] + 6*x[138] + 6*x[139] + 6*x[140]
        + 6*x[141] + 6*x[142] + 6*x[143] + 6*x[144] + 6*x[145] + 6*x[146] + 6*x[147] + 6*x[148] + 6*x[149]
        + 6*x[150] - 168*x[264] <= 0)
    m.Equation(6*x[151] + 6*x[152] + 6*x[153] + 6*x[154] + 6*x[155] + 6*x[156] + 6*x[157] + 6*x[158] + 6*x[159]
        + 6*x[160] + 6*x[161] + 6*x[162] + 6*x[163] + 6*x[164] + 6*x[165] + 6*x[166] + 6*x[167] + 6*x[168]
        + 6*x[169] + 6*x[170] + 6*x[171] + 6*x[172] + 6*x[173] + 6*x[174] + 6*x[175] + 6*x[176] + 6*x[177]
        + 6*x[178] + 6*x[179] + 6*x[180] + 6*x[181] + 6*x[182] + 6*x[183] + 6*x[184] + 6*x[185] + 6*x[186]
        + 6*x[187] - 168*x[265] <= 0)
    m.Equation(6*x[188] + 6*x[189] + 6*x[190] + 6*x[191] + 6*x[192] + 6*x[193] + 6*x[194] + 6*x[195] + 6*x[196]
        + 6*x[197] + 6*x[198] + 6*x[199] + 6*x[200] + 6*x[201] + 6*x[202] + 6*x[203] + 6*x[204] + 6*x[205]
        + 6*x[206] + 6*x[207] + 6*x[208] + 6*x[209] + 6*x[210] + 6*x[211] + 6*x[212] + 6*x[213] + 6*x[214]
        + 6*x[215] + 6*x[216] + 6*x[217] + 6*x[218] + 6*x[219] + 6*x[220] + 6*x[221] + 6*x[222] + 6*x[223]
        + 6*x[224] - 168*x[266] <= 0)
    m.Equation(x[111] - 20*x[264] >= 0)
    m.Equation(x[112] - 52.5*x[265] >= 0)
    m.Equation(x[113] - 151.25*x[266] >= 0)
    m.Equation(x[111] - 50*x[264] <= 0)
    m.Equation(x[112] - 250*x[265] <= 0)
    m.Equation(x[113] - 250*x[266] <= 0)
    m.Minimize(x[225] + x[226])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
