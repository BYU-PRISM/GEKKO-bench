"""lnts50

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  particle steering
Type:         NLP, minimize
Solver size:  249 variables (0 integer), 200 equations, 0 slacks
Model:        249 variables, 200 constraints (200 equalities), 401 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              trigonometric; fixed variables
Reference:    0.554668764939, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       lnts50.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1.8, 2.7, 3.6, 4.5, 5.4, 6.3, 7.2, 8.1, 9, 9.9, 
        10.8, 11.7, 12.6, 13.5, 14.4, 15.3, 16.2, 17.1, 18, 18.9, 19.8, 20.7, 21.6, 22.5, 23.4, 24.3, 25.2, 26.1, 
        27, 27.9, 28.8, 29.7, 30.6, 31.5, 32.4, 33.3, 34.2, 35.1, 36, 36.9, 37.8, 38.7, 39.6, 40.5, 41.4, 42.3, 
        43.2, 44.1, 45, 45, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.02, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 
        1.7, 1.8, 1.9, 2, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 
        3.8, 3.9, 4, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5, 5]
    lb = [-1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, 0, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, 45, 0, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, 0, 0, 0, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, 5]
    ub = [1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 0, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, 45, 0, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, 0, None, 0, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, 5]
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(256)]
    m.Equation(x[155] - x[154] - 0.5*(x[153]*(x[51] + x[52])) == 0)
    m.Equation(x[156] - x[155] - 0.5*(x[153]*(x[52] + x[53])) == 0)
    m.Equation(x[157] - x[156] - 0.5*(x[153]*(x[53] + x[54])) == 0)
    m.Equation(x[158] - x[157] - 0.5*(x[153]*(x[54] + x[55])) == 0)
    m.Equation(x[159] - x[158] - 0.5*(x[153]*(x[55] + x[56])) == 0)
    m.Equation(x[160] - x[159] - 0.5*(x[153]*(x[56] + x[57])) == 0)
    m.Equation(x[161] - x[160] - 0.5*(x[153]*(x[57] + x[58])) == 0)
    m.Equation(x[162] - x[161] - 0.5*(x[153]*(x[58] + x[59])) == 0)
    m.Equation(x[163] - x[162] - 0.5*(x[153]*(x[59] + x[60])) == 0)
    m.Equation(x[164] - x[163] - 0.5*(x[153]*(x[60] + x[61])) == 0)
    m.Equation(x[165] - x[164] - 0.5*(x[153]*(x[61] + x[62])) == 0)
    m.Equation(x[166] - x[165] - 0.5*(x[153]*(x[62] + x[63])) == 0)
    m.Equation(x[167] - x[166] - 0.5*(x[153]*(x[63] + x[64])) == 0)
    m.Equation(x[168] - x[167] - 0.5*(x[153]*(x[64] + x[65])) == 0)
    m.Equation(x[169] - x[168] - 0.5*(x[153]*(x[65] + x[66])) == 0)
    m.Equation(x[170] - x[169] - 0.5*(x[153]*(x[66] + x[67])) == 0)
    m.Equation(x[171] - x[170] - 0.5*(x[153]*(x[67] + x[68])) == 0)
    m.Equation(x[172] - x[171] - 0.5*(x[153]*(x[68] + x[69])) == 0)
    m.Equation(x[173] - x[172] - 0.5*(x[153]*(x[69] + x[70])) == 0)
    m.Equation(x[174] - x[173] - 0.5*(x[153]*(x[70] + x[71])) == 0)
    m.Equation(x[175] - x[174] - 0.5*(x[153]*(x[71] + x[72])) == 0)
    m.Equation(x[176] - x[175] - 0.5*(x[153]*(x[72] + x[73])) == 0)
    m.Equation(x[177] - x[176] - 0.5*(x[153]*(x[73] + x[74])) == 0)
    m.Equation(x[178] - x[177] - 0.5*(x[153]*(x[74] + x[75])) == 0)
    m.Equation(x[179] - x[178] - 0.5*(x[153]*(x[75] + x[76])) == 0)
    m.Equation(x[180] - x[179] - 0.5*(x[153]*(x[76] + x[77])) == 0)
    m.Equation(x[181] - x[180] - 0.5*(x[153]*(x[77] + x[78])) == 0)
    m.Equation(x[182] - x[181] - 0.5*(x[153]*(x[78] + x[79])) == 0)
    m.Equation(x[183] - x[182] - 0.5*(x[153]*(x[79] + x[80])) == 0)
    m.Equation(x[184] - x[183] - 0.5*(x[153]*(x[80] + x[81])) == 0)
    m.Equation(x[185] - x[184] - 0.5*(x[153]*(x[81] + x[82])) == 0)
    m.Equation(x[186] - x[185] - 0.5*(x[153]*(x[82] + x[83])) == 0)
    m.Equation(x[187] - x[186] - 0.5*(x[153]*(x[83] + x[84])) == 0)
    m.Equation(x[188] - x[187] - 0.5*(x[153]*(x[84] + x[85])) == 0)
    m.Equation(x[189] - x[188] - 0.5*(x[153]*(x[85] + x[86])) == 0)
    m.Equation(x[190] - x[189] - 0.5*(x[153]*(x[86] + x[87])) == 0)
    m.Equation(x[191] - x[190] - 0.5*(x[153]*(x[87] + x[88])) == 0)
    m.Equation(x[192] - x[191] - 0.5*(x[153]*(x[88] + x[89])) == 0)
    m.Equation(x[193] - x[192] - 0.5*(x[153]*(x[89] + x[90])) == 0)
    m.Equation(x[194] - x[193] - 0.5*(x[153]*(x[90] + x[91])) == 0)
    m.Equation(x[195] - x[194] - 0.5*(x[153]*(x[91] + x[92])) == 0)
    m.Equation(x[196] - x[195] - 0.5*(x[153]*(x[92] + x[93])) == 0)
    m.Equation(x[197] - x[196] - 0.5*(x[153]*(x[93] + x[94])) == 0)
    m.Equation(x[198] - x[197] - 0.5*(x[153]*(x[94] + x[95])) == 0)
    m.Equation(x[199] - x[198] - 0.5*(x[153]*(x[95] + x[96])) == 0)
    m.Equation(x[200] - x[199] - 0.5*(x[153]*(x[96] + x[97])) == 0)
    m.Equation(x[201] - x[200] - 0.5*(x[153]*(x[97] + x[98])) == 0)
    m.Equation(x[202] - x[201] - 0.5*(x[153]*(x[98] + x[99])) == 0)
    m.Equation(x[203] - x[202] - 0.5*(x[153]*(x[99] + x[100])) == 0)
    m.Equation(x[204] - x[203] - 0.5*(x[153]*(x[100] + x[101])) == 0)
    m.Equation(x[206] - x[205] - 0.5*(x[153]*(x[102] + x[103])) == 0)
    m.Equation(x[207] - x[206] - 0.5*(x[153]*(x[103] + x[104])) == 0)
    m.Equation(x[208] - x[207] - 0.5*(x[153]*(x[104] + x[105])) == 0)
    m.Equation(x[209] - x[208] - 0.5*(x[153]*(x[105] + x[106])) == 0)
    m.Equation(x[210] - x[209] - 0.5*(x[153]*(x[106] + x[107])) == 0)
    m.Equation(x[211] - x[210] - 0.5*(x[153]*(x[107] + x[108])) == 0)
    m.Equation(x[212] - x[211] - 0.5*(x[153]*(x[108] + x[109])) == 0)
    m.Equation(x[213] - x[212] - 0.5*(x[153]*(x[109] + x[110])) == 0)
    m.Equation(x[214] - x[213] - 0.5*(x[153]*(x[110] + x[111])) == 0)
    m.Equation(x[215] - x[214] - 0.5*(x[153]*(x[111] + x[112])) == 0)
    m.Equation(x[216] - x[215] - 0.5*(x[153]*(x[112] + x[113])) == 0)
    m.Equation(x[217] - x[216] - 0.5*(x[153]*(x[113] + x[114])) == 0)
    m.Equation(x[218] - x[217] - 0.5*(x[153]*(x[114] + x[115])) == 0)
    m.Equation(x[219] - x[218] - 0.5*(x[153]*(x[115] + x[116])) == 0)
    m.Equation(x[220] - x[219] - 0.5*(x[153]*(x[116] + x[117])) == 0)
    m.Equation(x[221] - x[220] - 0.5*(x[153]*(x[117] + x[118])) == 0)
    m.Equation(x[222] - x[221] - 0.5*(x[153]*(x[118] + x[119])) == 0)
    m.Equation(x[223] - x[222] - 0.5*(x[153]*(x[119] + x[120])) == 0)
    m.Equation(x[224] - x[223] - 0.5*(x[153]*(x[120] + x[121])) == 0)
    m.Equation(x[225] - x[224] - 0.5*(x[153]*(x[121] + x[122])) == 0)
    m.Equation(x[226] - x[225] - 0.5*(x[153]*(x[122] + x[123])) == 0)
    m.Equation(x[227] - x[226] - 0.5*(x[153]*(x[123] + x[124])) == 0)
    m.Equation(x[228] - x[227] - 0.5*(x[153]*(x[124] + x[125])) == 0)
    m.Equation(x[229] - x[228] - 0.5*(x[153]*(x[125] + x[126])) == 0)
    m.Equation(x[230] - x[229] - 0.5*(x[153]*(x[126] + x[127])) == 0)
    m.Equation(x[231] - x[230] - 0.5*(x[153]*(x[127] + x[128])) == 0)
    m.Equation(x[232] - x[231] - 0.5*(x[153]*(x[128] + x[129])) == 0)
    m.Equation(x[233] - x[232] - 0.5*(x[153]*(x[129] + x[130])) == 0)
    m.Equation(x[234] - x[233] - 0.5*(x[153]*(x[130] + x[131])) == 0)
    m.Equation(x[235] - x[234] - 0.5*(x[153]*(x[131] + x[132])) == 0)
    m.Equation(x[236] - x[235] - 0.5*(x[153]*(x[132] + x[133])) == 0)
    m.Equation(x[237] - x[236] - 0.5*(x[153]*(x[133] + x[134])) == 0)
    m.Equation(x[238] - x[237] - 0.5*(x[153]*(x[134] + x[135])) == 0)
    m.Equation(x[239] - x[238] - 0.5*(x[153]*(x[135] + x[136])) == 0)
    m.Equation(x[240] - x[239] - 0.5*(x[153]*(x[136] + x[137])) == 0)
    m.Equation(x[241] - x[240] - 0.5*(x[153]*(x[137] + x[138])) == 0)
    m.Equation(x[242] - x[241] - 0.5*(x[153]*(x[138] + x[139])) == 0)
    m.Equation(x[243] - x[242] - 0.5*(x[153]*(x[139] + x[140])) == 0)
    m.Equation(x[244] - x[243] - 0.5*(x[153]*(x[140] + x[141])) == 0)
    m.Equation(x[245] - x[244] - 0.5*(x[153]*(x[141] + x[142])) == 0)
    m.Equation(x[246] - x[245] - 0.5*(x[153]*(x[142] + x[143])) == 0)
    m.Equation(x[247] - x[246] - 0.5*(x[153]*(x[143] + x[144])) == 0)
    m.Equation(x[248] - x[247] - 0.5*(x[153]*(x[144] + x[145])) == 0)
    m.Equation(x[249] - x[248] - 0.5*(x[153]*(x[145] + x[146])) == 0)
    m.Equation(x[250] - x[249] - 0.5*(x[153]*(x[146] + x[147])) == 0)
    m.Equation(x[251] - x[250] - 0.5*(x[153]*(x[147] + x[148])) == 0)
    m.Equation(x[252] - x[251] - 0.5*(x[153]*(x[148] + x[149])) == 0)
    m.Equation(x[253] - x[252] - 0.5*(x[153]*(x[149] + x[150])) == 0)
    m.Equation(x[254] - x[253] - 0.5*(x[153]*(x[150] + x[151])) == 0)
    m.Equation(x[255] - x[254] - 0.5*(x[153]*(x[151] + x[152])) == 0)
    m.Equation(x[52] - x[51] - 0.5*(x[153]*(100*m.cos(x[0]) + 100*m.cos(x[1]))) == 0)
    m.Equation(x[53] - x[52] - 0.5*(x[153]*(100*m.cos(x[1]) + 100*m.cos(x[2]))) == 0)
    m.Equation(x[54] - x[53] - 0.5*(x[153]*(100*m.cos(x[2]) + 100*m.cos(x[3]))) == 0)
    m.Equation(x[55] - x[54] - 0.5*(x[153]*(100*m.cos(x[3]) + 100*m.cos(x[4]))) == 0)
    m.Equation(x[56] - x[55] - 0.5*(x[153]*(100*m.cos(x[4]) + 100*m.cos(x[5]))) == 0)
    m.Equation(x[57] - x[56] - 0.5*(x[153]*(100*m.cos(x[5]) + 100*m.cos(x[6]))) == 0)
    m.Equation(x[58] - x[57] - 0.5*(x[153]*(100*m.cos(x[6]) + 100*m.cos(x[7]))) == 0)
    m.Equation(x[59] - x[58] - 0.5*(x[153]*(100*m.cos(x[7]) + 100*m.cos(x[8]))) == 0)
    m.Equation(x[60] - x[59] - 0.5*(x[153]*(100*m.cos(x[8]) + 100*m.cos(x[9]))) == 0)
    m.Equation(x[61] - x[60] - 0.5*(x[153]*(100*m.cos(x[9]) + 100*m.cos(x[10]))) == 0)
    m.Equation(x[62] - x[61] - 0.5*(x[153]*(100*m.cos(x[10]) + 100*m.cos(x[11]))) == 0)
    m.Equation(x[63] - x[62] - 0.5*(x[153]*(100*m.cos(x[11]) + 100*m.cos(x[12]))) == 0)
    m.Equation(x[64] - x[63] - 0.5*(x[153]*(100*m.cos(x[12]) + 100*m.cos(x[13]))) == 0)
    m.Equation(x[65] - x[64] - 0.5*(x[153]*(100*m.cos(x[13]) + 100*m.cos(x[14]))) == 0)
    m.Equation(x[66] - x[65] - 0.5*(x[153]*(100*m.cos(x[14]) + 100*m.cos(x[15]))) == 0)
    m.Equation(x[67] - x[66] - 0.5*(x[153]*(100*m.cos(x[15]) + 100*m.cos(x[16]))) == 0)
    m.Equation(x[68] - x[67] - 0.5*(x[153]*(100*m.cos(x[16]) + 100*m.cos(x[17]))) == 0)
    m.Equation(x[69] - x[68] - 0.5*(x[153]*(100*m.cos(x[17]) + 100*m.cos(x[18]))) == 0)
    m.Equation(x[70] - x[69] - 0.5*(x[153]*(100*m.cos(x[18]) + 100*m.cos(x[19]))) == 0)
    m.Equation(x[71] - x[70] - 0.5*(x[153]*(100*m.cos(x[19]) + 100*m.cos(x[20]))) == 0)
    m.Equation(x[72] - x[71] - 0.5*(x[153]*(100*m.cos(x[20]) + 100*m.cos(x[21]))) == 0)
    m.Equation(x[73] - x[72] - 0.5*(x[153]*(100*m.cos(x[21]) + 100*m.cos(x[22]))) == 0)
    m.Equation(x[74] - x[73] - 0.5*(x[153]*(100*m.cos(x[22]) + 100*m.cos(x[23]))) == 0)
    m.Equation(x[75] - x[74] - 0.5*(x[153]*(100*m.cos(x[23]) + 100*m.cos(x[24]))) == 0)
    m.Equation(x[76] - x[75] - 0.5*(x[153]*(100*m.cos(x[24]) + 100*m.cos(x[25]))) == 0)
    m.Equation(x[77] - x[76] - 0.5*(x[153]*(100*m.cos(x[25]) + 100*m.cos(x[26]))) == 0)
    m.Equation(x[78] - x[77] - 0.5*(x[153]*(100*m.cos(x[26]) + 100*m.cos(x[27]))) == 0)
    m.Equation(x[79] - x[78] - 0.5*(x[153]*(100*m.cos(x[27]) + 100*m.cos(x[28]))) == 0)
    m.Equation(x[80] - x[79] - 0.5*(x[153]*(100*m.cos(x[28]) + 100*m.cos(x[29]))) == 0)
    m.Equation(x[81] - x[80] - 0.5*(x[153]*(100*m.cos(x[29]) + 100*m.cos(x[30]))) == 0)
    m.Equation(x[82] - x[81] - 0.5*(x[153]*(100*m.cos(x[30]) + 100*m.cos(x[31]))) == 0)
    m.Equation(x[83] - x[82] - 0.5*(x[153]*(100*m.cos(x[31]) + 100*m.cos(x[32]))) == 0)
    m.Equation(x[84] - x[83] - 0.5*(x[153]*(100*m.cos(x[32]) + 100*m.cos(x[33]))) == 0)
    m.Equation(x[85] - x[84] - 0.5*(x[153]*(100*m.cos(x[33]) + 100*m.cos(x[34]))) == 0)
    m.Equation(x[86] - x[85] - 0.5*(x[153]*(100*m.cos(x[34]) + 100*m.cos(x[35]))) == 0)
    m.Equation(x[87] - x[86] - 0.5*(x[153]*(100*m.cos(x[35]) + 100*m.cos(x[36]))) == 0)
    m.Equation(x[88] - x[87] - 0.5*(x[153]*(100*m.cos(x[36]) + 100*m.cos(x[37]))) == 0)
    m.Equation(x[89] - x[88] - 0.5*(x[153]*(100*m.cos(x[37]) + 100*m.cos(x[38]))) == 0)
    m.Equation(x[90] - x[89] - 0.5*(x[153]*(100*m.cos(x[38]) + 100*m.cos(x[39]))) == 0)
    m.Equation(x[91] - x[90] - 0.5*(x[153]*(100*m.cos(x[39]) + 100*m.cos(x[40]))) == 0)
    m.Equation(x[92] - x[91] - 0.5*(x[153]*(100*m.cos(x[40]) + 100*m.cos(x[41]))) == 0)
    m.Equation(x[93] - x[92] - 0.5*(x[153]*(100*m.cos(x[41]) + 100*m.cos(x[42]))) == 0)
    m.Equation(x[94] - x[93] - 0.5*(x[153]*(100*m.cos(x[42]) + 100*m.cos(x[43]))) == 0)
    m.Equation(x[95] - x[94] - 0.5*(x[153]*(100*m.cos(x[43]) + 100*m.cos(x[44]))) == 0)
    m.Equation(x[96] - x[95] - 0.5*(x[153]*(100*m.cos(x[44]) + 100*m.cos(x[45]))) == 0)
    m.Equation(x[97] - x[96] - 0.5*(x[153]*(100*m.cos(x[45]) + 100*m.cos(x[46]))) == 0)
    m.Equation(x[98] - x[97] - 0.5*(x[153]*(100*m.cos(x[46]) + 100*m.cos(x[47]))) == 0)
    m.Equation(x[99] - x[98] - 0.5*(x[153]*(100*m.cos(x[47]) + 100*m.cos(x[48]))) == 0)
    m.Equation(x[100] - x[99] - 0.5*(x[153]*(100*m.cos(x[48]) + 100*m.cos(x[49]))) == 0)
    m.Equation(x[101] - x[100] - 0.5*(x[153]*(100*m.cos(x[49]) + 100*m.cos(x[50]))) == 0)
    m.Equation(x[103] - x[102] - 0.5*(x[153]*(100*m.sin(x[0]) + 100*m.sin(x[1]))) == 0)
    m.Equation(x[104] - x[103] - 0.5*(x[153]*(100*m.sin(x[1]) + 100*m.sin(x[2]))) == 0)
    m.Equation(x[105] - x[104] - 0.5*(x[153]*(100*m.sin(x[2]) + 100*m.sin(x[3]))) == 0)
    m.Equation(x[106] - x[105] - 0.5*(x[153]*(100*m.sin(x[3]) + 100*m.sin(x[4]))) == 0)
    m.Equation(x[107] - x[106] - 0.5*(x[153]*(100*m.sin(x[4]) + 100*m.sin(x[5]))) == 0)
    m.Equation(x[108] - x[107] - 0.5*(x[153]*(100*m.sin(x[5]) + 100*m.sin(x[6]))) == 0)
    m.Equation(x[109] - x[108] - 0.5*(x[153]*(100*m.sin(x[6]) + 100*m.sin(x[7]))) == 0)
    m.Equation(x[110] - x[109] - 0.5*(x[153]*(100*m.sin(x[7]) + 100*m.sin(x[8]))) == 0)
    m.Equation(x[111] - x[110] - 0.5*(x[153]*(100*m.sin(x[8]) + 100*m.sin(x[9]))) == 0)
    m.Equation(x[112] - x[111] - 0.5*(x[153]*(100*m.sin(x[9]) + 100*m.sin(x[10]))) == 0)
    m.Equation(x[113] - x[112] - 0.5*(x[153]*(100*m.sin(x[10]) + 100*m.sin(x[11]))) == 0)
    m.Equation(x[114] - x[113] - 0.5*(x[153]*(100*m.sin(x[11]) + 100*m.sin(x[12]))) == 0)
    m.Equation(x[115] - x[114] - 0.5*(x[153]*(100*m.sin(x[12]) + 100*m.sin(x[13]))) == 0)
    m.Equation(x[116] - x[115] - 0.5*(x[153]*(100*m.sin(x[13]) + 100*m.sin(x[14]))) == 0)
    m.Equation(x[117] - x[116] - 0.5*(x[153]*(100*m.sin(x[14]) + 100*m.sin(x[15]))) == 0)
    m.Equation(x[118] - x[117] - 0.5*(x[153]*(100*m.sin(x[15]) + 100*m.sin(x[16]))) == 0)
    m.Equation(x[119] - x[118] - 0.5*(x[153]*(100*m.sin(x[16]) + 100*m.sin(x[17]))) == 0)
    m.Equation(x[120] - x[119] - 0.5*(x[153]*(100*m.sin(x[17]) + 100*m.sin(x[18]))) == 0)
    m.Equation(x[121] - x[120] - 0.5*(x[153]*(100*m.sin(x[18]) + 100*m.sin(x[19]))) == 0)
    m.Equation(x[122] - x[121] - 0.5*(x[153]*(100*m.sin(x[19]) + 100*m.sin(x[20]))) == 0)
    m.Equation(x[123] - x[122] - 0.5*(x[153]*(100*m.sin(x[20]) + 100*m.sin(x[21]))) == 0)
    m.Equation(x[124] - x[123] - 0.5*(x[153]*(100*m.sin(x[21]) + 100*m.sin(x[22]))) == 0)
    m.Equation(x[125] - x[124] - 0.5*(x[153]*(100*m.sin(x[22]) + 100*m.sin(x[23]))) == 0)
    m.Equation(x[126] - x[125] - 0.5*(x[153]*(100*m.sin(x[23]) + 100*m.sin(x[24]))) == 0)
    m.Equation(x[127] - x[126] - 0.5*(x[153]*(100*m.sin(x[24]) + 100*m.sin(x[25]))) == 0)
    m.Equation(x[128] - x[127] - 0.5*(x[153]*(100*m.sin(x[25]) + 100*m.sin(x[26]))) == 0)
    m.Equation(x[129] - x[128] - 0.5*(x[153]*(100*m.sin(x[26]) + 100*m.sin(x[27]))) == 0)
    m.Equation(x[130] - x[129] - 0.5*(x[153]*(100*m.sin(x[27]) + 100*m.sin(x[28]))) == 0)
    m.Equation(x[131] - x[130] - 0.5*(x[153]*(100*m.sin(x[28]) + 100*m.sin(x[29]))) == 0)
    m.Equation(x[132] - x[131] - 0.5*(x[153]*(100*m.sin(x[29]) + 100*m.sin(x[30]))) == 0)
    m.Equation(x[133] - x[132] - 0.5*(x[153]*(100*m.sin(x[30]) + 100*m.sin(x[31]))) == 0)
    m.Equation(x[134] - x[133] - 0.5*(x[153]*(100*m.sin(x[31]) + 100*m.sin(x[32]))) == 0)
    m.Equation(x[135] - x[134] - 0.5*(x[153]*(100*m.sin(x[32]) + 100*m.sin(x[33]))) == 0)
    m.Equation(x[136] - x[135] - 0.5*(x[153]*(100*m.sin(x[33]) + 100*m.sin(x[34]))) == 0)
    m.Equation(x[137] - x[136] - 0.5*(x[153]*(100*m.sin(x[34]) + 100*m.sin(x[35]))) == 0)
    m.Equation(x[138] - x[137] - 0.5*(x[153]*(100*m.sin(x[35]) + 100*m.sin(x[36]))) == 0)
    m.Equation(x[139] - x[138] - 0.5*(x[153]*(100*m.sin(x[36]) + 100*m.sin(x[37]))) == 0)
    m.Equation(x[140] - x[139] - 0.5*(x[153]*(100*m.sin(x[37]) + 100*m.sin(x[38]))) == 0)
    m.Equation(x[141] - x[140] - 0.5*(x[153]*(100*m.sin(x[38]) + 100*m.sin(x[39]))) == 0)
    m.Equation(x[142] - x[141] - 0.5*(x[153]*(100*m.sin(x[39]) + 100*m.sin(x[40]))) == 0)
    m.Equation(x[143] - x[142] - 0.5*(x[153]*(100*m.sin(x[40]) + 100*m.sin(x[41]))) == 0)
    m.Equation(x[144] - x[143] - 0.5*(x[153]*(100*m.sin(x[41]) + 100*m.sin(x[42]))) == 0)
    m.Equation(x[145] - x[144] - 0.5*(x[153]*(100*m.sin(x[42]) + 100*m.sin(x[43]))) == 0)
    m.Equation(x[146] - x[145] - 0.5*(x[153]*(100*m.sin(x[43]) + 100*m.sin(x[44]))) == 0)
    m.Equation(x[147] - x[146] - 0.5*(x[153]*(100*m.sin(x[44]) + 100*m.sin(x[45]))) == 0)
    m.Equation(x[148] - x[147] - 0.5*(x[153]*(100*m.sin(x[45]) + 100*m.sin(x[46]))) == 0)
    m.Equation(x[149] - x[148] - 0.5*(x[153]*(100*m.sin(x[46]) + 100*m.sin(x[47]))) == 0)
    m.Equation(x[150] - x[149] - 0.5*(x[153]*(100*m.sin(x[47]) + 100*m.sin(x[48]))) == 0)
    m.Equation(x[151] - x[150] - 0.5*(x[153]*(100*m.sin(x[48]) + 100*m.sin(x[49]))) == 0)
    m.Equation(x[152] - x[151] - 0.5*(x[153]*(100*m.sin(x[49]) + 100*m.sin(x[50]))) == 0)
    m.Minimize(50*x[153])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
