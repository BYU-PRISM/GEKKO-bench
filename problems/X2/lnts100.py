"""lnts100

Set:          X2, MINLPLib
Application:  Particle Steering
Type:         NLP, minimize
Solver size:  499 variables (0 integer), 400 equations, 0 slacks
Model:        499 variables, 400 constraints (400 equalities), 801 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              trigonometric; fixed variables
Reference:    0.5545954012, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       lnts100.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0.9, 1.35, 1.8, 2.25, 2.7, 3.15, 3.6, 4.05, 4.5, 4.95, 5.4, 5.85, 6.3, 6.75, 7.2, 7.65, 8.1, 8.55, 9, 
        9.45, 9.9, 10.35, 10.8, 11.25, 11.7, 12.15, 12.6, 13.05, 13.5, 13.95, 14.4, 14.85, 15.3, 15.75, 16.2, 
        16.65, 17.1, 17.55, 18, 18.45, 18.9, 19.35, 19.8, 20.25, 20.7, 21.15, 21.6, 22.05, 22.5, 22.95, 23.4, 
        23.85, 24.3, 24.75, 25.2, 25.65, 26.1, 26.55, 27, 27.45, 27.9, 28.35, 28.8, 29.25, 29.7, 30.15, 30.6, 
        31.05, 31.5, 31.95, 32.4, 32.85, 33.3, 33.75, 34.2, 34.65, 35.1, 35.55, 36, 36.45, 36.9, 37.35, 37.8, 
        38.25, 38.7, 39.15, 39.6, 40.05, 40.5, 40.95, 41.4, 41.85, 42.3, 42.75, 43.2, 43.65, 44.1, 44.55, 45, 
        45, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0.01, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 
        1, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.35, 1.4, 1.45, 1.5, 1.55, 1.6, 1.65, 1.7, 1.75, 1.8, 1.85, 1.9, 
        1.95, 2, 2.05, 2.1, 2.15, 2.2, 2.25, 2.3, 2.35, 2.4, 2.45, 2.5, 2.55, 2.6, 2.65, 2.7, 2.75, 2.8, 2.85, 
        2.9, 2.95, 3, 3.05, 3.1, 3.15, 3.2, 3.25, 3.3, 3.35, 3.4, 3.45, 3.5, 3.55, 3.6, 3.65, 3.7, 3.75, 3.8, 
        3.85, 3.9, 3.95, 4, 4.05, 4.1, 4.15, 4.2, 4.25, 4.3, 4.35, 4.4, 4.45, 4.5, 4.55, 4.6, 4.65, 4.7, 4.75, 
        4.8, 4.85, 4.9, 4.95, 5, 5]
    lb = [-1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 
        -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, -1.5707963267949, 0, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, 45, 0, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, 0, 0, 0, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, 5]
    ub = [1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 
        1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 1.5707963267949, 0, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, 45, 0, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, 0, None, 0, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, 5]
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(506)]
    m.Equation(x[305] - x[304] - 0.5*(x[303]*(x[101] + x[102])) == 0)
    m.Equation(x[306] - x[305] - 0.5*(x[303]*(x[102] + x[103])) == 0)
    m.Equation(x[307] - x[306] - 0.5*(x[303]*(x[103] + x[104])) == 0)
    m.Equation(x[308] - x[307] - 0.5*(x[303]*(x[104] + x[105])) == 0)
    m.Equation(x[309] - x[308] - 0.5*(x[303]*(x[105] + x[106])) == 0)
    m.Equation(x[310] - x[309] - 0.5*(x[303]*(x[106] + x[107])) == 0)
    m.Equation(x[311] - x[310] - 0.5*(x[303]*(x[107] + x[108])) == 0)
    m.Equation(x[312] - x[311] - 0.5*(x[303]*(x[108] + x[109])) == 0)
    m.Equation(x[313] - x[312] - 0.5*(x[303]*(x[109] + x[110])) == 0)
    m.Equation(x[314] - x[313] - 0.5*(x[303]*(x[110] + x[111])) == 0)
    m.Equation(x[315] - x[314] - 0.5*(x[303]*(x[111] + x[112])) == 0)
    m.Equation(x[316] - x[315] - 0.5*(x[303]*(x[112] + x[113])) == 0)
    m.Equation(x[317] - x[316] - 0.5*(x[303]*(x[113] + x[114])) == 0)
    m.Equation(x[318] - x[317] - 0.5*(x[303]*(x[114] + x[115])) == 0)
    m.Equation(x[319] - x[318] - 0.5*(x[303]*(x[115] + x[116])) == 0)
    m.Equation(x[320] - x[319] - 0.5*(x[303]*(x[116] + x[117])) == 0)
    m.Equation(x[321] - x[320] - 0.5*(x[303]*(x[117] + x[118])) == 0)
    m.Equation(x[322] - x[321] - 0.5*(x[303]*(x[118] + x[119])) == 0)
    m.Equation(x[323] - x[322] - 0.5*(x[303]*(x[119] + x[120])) == 0)
    m.Equation(x[324] - x[323] - 0.5*(x[303]*(x[120] + x[121])) == 0)
    m.Equation(x[325] - x[324] - 0.5*(x[303]*(x[121] + x[122])) == 0)
    m.Equation(x[326] - x[325] - 0.5*(x[303]*(x[122] + x[123])) == 0)
    m.Equation(x[327] - x[326] - 0.5*(x[303]*(x[123] + x[124])) == 0)
    m.Equation(x[328] - x[327] - 0.5*(x[303]*(x[124] + x[125])) == 0)
    m.Equation(x[329] - x[328] - 0.5*(x[303]*(x[125] + x[126])) == 0)
    m.Equation(x[330] - x[329] - 0.5*(x[303]*(x[126] + x[127])) == 0)
    m.Equation(x[331] - x[330] - 0.5*(x[303]*(x[127] + x[128])) == 0)
    m.Equation(x[332] - x[331] - 0.5*(x[303]*(x[128] + x[129])) == 0)
    m.Equation(x[333] - x[332] - 0.5*(x[303]*(x[129] + x[130])) == 0)
    m.Equation(x[334] - x[333] - 0.5*(x[303]*(x[130] + x[131])) == 0)
    m.Equation(x[335] - x[334] - 0.5*(x[303]*(x[131] + x[132])) == 0)
    m.Equation(x[336] - x[335] - 0.5*(x[303]*(x[132] + x[133])) == 0)
    m.Equation(x[337] - x[336] - 0.5*(x[303]*(x[133] + x[134])) == 0)
    m.Equation(x[338] - x[337] - 0.5*(x[303]*(x[134] + x[135])) == 0)
    m.Equation(x[339] - x[338] - 0.5*(x[303]*(x[135] + x[136])) == 0)
    m.Equation(x[340] - x[339] - 0.5*(x[303]*(x[136] + x[137])) == 0)
    m.Equation(x[341] - x[340] - 0.5*(x[303]*(x[137] + x[138])) == 0)
    m.Equation(x[342] - x[341] - 0.5*(x[303]*(x[138] + x[139])) == 0)
    m.Equation(x[343] - x[342] - 0.5*(x[303]*(x[139] + x[140])) == 0)
    m.Equation(x[344] - x[343] - 0.5*(x[303]*(x[140] + x[141])) == 0)
    m.Equation(x[345] - x[344] - 0.5*(x[303]*(x[141] + x[142])) == 0)
    m.Equation(x[346] - x[345] - 0.5*(x[303]*(x[142] + x[143])) == 0)
    m.Equation(x[347] - x[346] - 0.5*(x[303]*(x[143] + x[144])) == 0)
    m.Equation(x[348] - x[347] - 0.5*(x[303]*(x[144] + x[145])) == 0)
    m.Equation(x[349] - x[348] - 0.5*(x[303]*(x[145] + x[146])) == 0)
    m.Equation(x[350] - x[349] - 0.5*(x[303]*(x[146] + x[147])) == 0)
    m.Equation(x[351] - x[350] - 0.5*(x[303]*(x[147] + x[148])) == 0)
    m.Equation(x[352] - x[351] - 0.5*(x[303]*(x[148] + x[149])) == 0)
    m.Equation(x[353] - x[352] - 0.5*(x[303]*(x[149] + x[150])) == 0)
    m.Equation(x[354] - x[353] - 0.5*(x[303]*(x[150] + x[151])) == 0)
    m.Equation(x[355] - x[354] - 0.5*(x[303]*(x[151] + x[152])) == 0)
    m.Equation(x[356] - x[355] - 0.5*(x[303]*(x[152] + x[153])) == 0)
    m.Equation(x[357] - x[356] - 0.5*(x[303]*(x[153] + x[154])) == 0)
    m.Equation(x[358] - x[357] - 0.5*(x[303]*(x[154] + x[155])) == 0)
    m.Equation(x[359] - x[358] - 0.5*(x[303]*(x[155] + x[156])) == 0)
    m.Equation(x[360] - x[359] - 0.5*(x[303]*(x[156] + x[157])) == 0)
    m.Equation(x[361] - x[360] - 0.5*(x[303]*(x[157] + x[158])) == 0)
    m.Equation(x[362] - x[361] - 0.5*(x[303]*(x[158] + x[159])) == 0)
    m.Equation(x[363] - x[362] - 0.5*(x[303]*(x[159] + x[160])) == 0)
    m.Equation(x[364] - x[363] - 0.5*(x[303]*(x[160] + x[161])) == 0)
    m.Equation(x[365] - x[364] - 0.5*(x[303]*(x[161] + x[162])) == 0)
    m.Equation(x[366] - x[365] - 0.5*(x[303]*(x[162] + x[163])) == 0)
    m.Equation(x[367] - x[366] - 0.5*(x[303]*(x[163] + x[164])) == 0)
    m.Equation(x[368] - x[367] - 0.5*(x[303]*(x[164] + x[165])) == 0)
    m.Equation(x[369] - x[368] - 0.5*(x[303]*(x[165] + x[166])) == 0)
    m.Equation(x[370] - x[369] - 0.5*(x[303]*(x[166] + x[167])) == 0)
    m.Equation(x[371] - x[370] - 0.5*(x[303]*(x[167] + x[168])) == 0)
    m.Equation(x[372] - x[371] - 0.5*(x[303]*(x[168] + x[169])) == 0)
    m.Equation(x[373] - x[372] - 0.5*(x[303]*(x[169] + x[170])) == 0)
    m.Equation(x[374] - x[373] - 0.5*(x[303]*(x[170] + x[171])) == 0)
    m.Equation(x[375] - x[374] - 0.5*(x[303]*(x[171] + x[172])) == 0)
    m.Equation(x[376] - x[375] - 0.5*(x[303]*(x[172] + x[173])) == 0)
    m.Equation(x[377] - x[376] - 0.5*(x[303]*(x[173] + x[174])) == 0)
    m.Equation(x[378] - x[377] - 0.5*(x[303]*(x[174] + x[175])) == 0)
    m.Equation(x[379] - x[378] - 0.5*(x[303]*(x[175] + x[176])) == 0)
    m.Equation(x[380] - x[379] - 0.5*(x[303]*(x[176] + x[177])) == 0)
    m.Equation(x[381] - x[380] - 0.5*(x[303]*(x[177] + x[178])) == 0)
    m.Equation(x[382] - x[381] - 0.5*(x[303]*(x[178] + x[179])) == 0)
    m.Equation(x[383] - x[382] - 0.5*(x[303]*(x[179] + x[180])) == 0)
    m.Equation(x[384] - x[383] - 0.5*(x[303]*(x[180] + x[181])) == 0)
    m.Equation(x[385] - x[384] - 0.5*(x[303]*(x[181] + x[182])) == 0)
    m.Equation(x[386] - x[385] - 0.5*(x[303]*(x[182] + x[183])) == 0)
    m.Equation(x[387] - x[386] - 0.5*(x[303]*(x[183] + x[184])) == 0)
    m.Equation(x[388] - x[387] - 0.5*(x[303]*(x[184] + x[185])) == 0)
    m.Equation(x[389] - x[388] - 0.5*(x[303]*(x[185] + x[186])) == 0)
    m.Equation(x[390] - x[389] - 0.5*(x[303]*(x[186] + x[187])) == 0)
    m.Equation(x[391] - x[390] - 0.5*(x[303]*(x[187] + x[188])) == 0)
    m.Equation(x[392] - x[391] - 0.5*(x[303]*(x[188] + x[189])) == 0)
    m.Equation(x[393] - x[392] - 0.5*(x[303]*(x[189] + x[190])) == 0)
    m.Equation(x[394] - x[393] - 0.5*(x[303]*(x[190] + x[191])) == 0)
    m.Equation(x[395] - x[394] - 0.5*(x[303]*(x[191] + x[192])) == 0)
    m.Equation(x[396] - x[395] - 0.5*(x[303]*(x[192] + x[193])) == 0)
    m.Equation(x[397] - x[396] - 0.5*(x[303]*(x[193] + x[194])) == 0)
    m.Equation(x[398] - x[397] - 0.5*(x[303]*(x[194] + x[195])) == 0)
    m.Equation(x[399] - x[398] - 0.5*(x[303]*(x[195] + x[196])) == 0)
    m.Equation(x[400] - x[399] - 0.5*(x[303]*(x[196] + x[197])) == 0)
    m.Equation(x[401] - x[400] - 0.5*(x[303]*(x[197] + x[198])) == 0)
    m.Equation(x[402] - x[401] - 0.5*(x[303]*(x[198] + x[199])) == 0)
    m.Equation(x[403] - x[402] - 0.5*(x[303]*(x[199] + x[200])) == 0)
    m.Equation(x[404] - x[403] - 0.5*(x[303]*(x[200] + x[201])) == 0)
    m.Equation(x[406] - x[405] - 0.5*(x[303]*(x[202] + x[203])) == 0)
    m.Equation(x[407] - x[406] - 0.5*(x[303]*(x[203] + x[204])) == 0)
    m.Equation(x[408] - x[407] - 0.5*(x[303]*(x[204] + x[205])) == 0)
    m.Equation(x[409] - x[408] - 0.5*(x[303]*(x[205] + x[206])) == 0)
    m.Equation(x[410] - x[409] - 0.5*(x[303]*(x[206] + x[207])) == 0)
    m.Equation(x[411] - x[410] - 0.5*(x[303]*(x[207] + x[208])) == 0)
    m.Equation(x[412] - x[411] - 0.5*(x[303]*(x[208] + x[209])) == 0)
    m.Equation(x[413] - x[412] - 0.5*(x[303]*(x[209] + x[210])) == 0)
    m.Equation(x[414] - x[413] - 0.5*(x[303]*(x[210] + x[211])) == 0)
    m.Equation(x[415] - x[414] - 0.5*(x[303]*(x[211] + x[212])) == 0)
    m.Equation(x[416] - x[415] - 0.5*(x[303]*(x[212] + x[213])) == 0)
    m.Equation(x[417] - x[416] - 0.5*(x[303]*(x[213] + x[214])) == 0)
    m.Equation(x[418] - x[417] - 0.5*(x[303]*(x[214] + x[215])) == 0)
    m.Equation(x[419] - x[418] - 0.5*(x[303]*(x[215] + x[216])) == 0)
    m.Equation(x[420] - x[419] - 0.5*(x[303]*(x[216] + x[217])) == 0)
    m.Equation(x[421] - x[420] - 0.5*(x[303]*(x[217] + x[218])) == 0)
    m.Equation(x[422] - x[421] - 0.5*(x[303]*(x[218] + x[219])) == 0)
    m.Equation(x[423] - x[422] - 0.5*(x[303]*(x[219] + x[220])) == 0)
    m.Equation(x[424] - x[423] - 0.5*(x[303]*(x[220] + x[221])) == 0)
    m.Equation(x[425] - x[424] - 0.5*(x[303]*(x[221] + x[222])) == 0)
    m.Equation(x[426] - x[425] - 0.5*(x[303]*(x[222] + x[223])) == 0)
    m.Equation(x[427] - x[426] - 0.5*(x[303]*(x[223] + x[224])) == 0)
    m.Equation(x[428] - x[427] - 0.5*(x[303]*(x[224] + x[225])) == 0)
    m.Equation(x[429] - x[428] - 0.5*(x[303]*(x[225] + x[226])) == 0)
    m.Equation(x[430] - x[429] - 0.5*(x[303]*(x[226] + x[227])) == 0)
    m.Equation(x[431] - x[430] - 0.5*(x[303]*(x[227] + x[228])) == 0)
    m.Equation(x[432] - x[431] - 0.5*(x[303]*(x[228] + x[229])) == 0)
    m.Equation(x[433] - x[432] - 0.5*(x[303]*(x[229] + x[230])) == 0)
    m.Equation(x[434] - x[433] - 0.5*(x[303]*(x[230] + x[231])) == 0)
    m.Equation(x[435] - x[434] - 0.5*(x[303]*(x[231] + x[232])) == 0)
    m.Equation(x[436] - x[435] - 0.5*(x[303]*(x[232] + x[233])) == 0)
    m.Equation(x[437] - x[436] - 0.5*(x[303]*(x[233] + x[234])) == 0)
    m.Equation(x[438] - x[437] - 0.5*(x[303]*(x[234] + x[235])) == 0)
    m.Equation(x[439] - x[438] - 0.5*(x[303]*(x[235] + x[236])) == 0)
    m.Equation(x[440] - x[439] - 0.5*(x[303]*(x[236] + x[237])) == 0)
    m.Equation(x[441] - x[440] - 0.5*(x[303]*(x[237] + x[238])) == 0)
    m.Equation(x[442] - x[441] - 0.5*(x[303]*(x[238] + x[239])) == 0)
    m.Equation(x[443] - x[442] - 0.5*(x[303]*(x[239] + x[240])) == 0)
    m.Equation(x[444] - x[443] - 0.5*(x[303]*(x[240] + x[241])) == 0)
    m.Equation(x[445] - x[444] - 0.5*(x[303]*(x[241] + x[242])) == 0)
    m.Equation(x[446] - x[445] - 0.5*(x[303]*(x[242] + x[243])) == 0)
    m.Equation(x[447] - x[446] - 0.5*(x[303]*(x[243] + x[244])) == 0)
    m.Equation(x[448] - x[447] - 0.5*(x[303]*(x[244] + x[245])) == 0)
    m.Equation(x[449] - x[448] - 0.5*(x[303]*(x[245] + x[246])) == 0)
    m.Equation(x[450] - x[449] - 0.5*(x[303]*(x[246] + x[247])) == 0)
    m.Equation(x[451] - x[450] - 0.5*(x[303]*(x[247] + x[248])) == 0)
    m.Equation(x[452] - x[451] - 0.5*(x[303]*(x[248] + x[249])) == 0)
    m.Equation(x[453] - x[452] - 0.5*(x[303]*(x[249] + x[250])) == 0)
    m.Equation(x[454] - x[453] - 0.5*(x[303]*(x[250] + x[251])) == 0)
    m.Equation(x[455] - x[454] - 0.5*(x[303]*(x[251] + x[252])) == 0)
    m.Equation(x[456] - x[455] - 0.5*(x[303]*(x[252] + x[253])) == 0)
    m.Equation(x[457] - x[456] - 0.5*(x[303]*(x[253] + x[254])) == 0)
    m.Equation(x[458] - x[457] - 0.5*(x[303]*(x[254] + x[255])) == 0)
    m.Equation(x[459] - x[458] - 0.5*(x[303]*(x[255] + x[256])) == 0)
    m.Equation(x[460] - x[459] - 0.5*(x[303]*(x[256] + x[257])) == 0)
    m.Equation(x[461] - x[460] - 0.5*(x[303]*(x[257] + x[258])) == 0)
    m.Equation(x[462] - x[461] - 0.5*(x[303]*(x[258] + x[259])) == 0)
    m.Equation(x[463] - x[462] - 0.5*(x[303]*(x[259] + x[260])) == 0)
    m.Equation(x[464] - x[463] - 0.5*(x[303]*(x[260] + x[261])) == 0)
    m.Equation(x[465] - x[464] - 0.5*(x[303]*(x[261] + x[262])) == 0)
    m.Equation(x[466] - x[465] - 0.5*(x[303]*(x[262] + x[263])) == 0)
    m.Equation(x[467] - x[466] - 0.5*(x[303]*(x[263] + x[264])) == 0)
    m.Equation(x[468] - x[467] - 0.5*(x[303]*(x[264] + x[265])) == 0)
    m.Equation(x[469] - x[468] - 0.5*(x[303]*(x[265] + x[266])) == 0)
    m.Equation(x[470] - x[469] - 0.5*(x[303]*(x[266] + x[267])) == 0)
    m.Equation(x[471] - x[470] - 0.5*(x[303]*(x[267] + x[268])) == 0)
    m.Equation(x[472] - x[471] - 0.5*(x[303]*(x[268] + x[269])) == 0)
    m.Equation(x[473] - x[472] - 0.5*(x[303]*(x[269] + x[270])) == 0)
    m.Equation(x[474] - x[473] - 0.5*(x[303]*(x[270] + x[271])) == 0)
    m.Equation(x[475] - x[474] - 0.5*(x[303]*(x[271] + x[272])) == 0)
    m.Equation(x[476] - x[475] - 0.5*(x[303]*(x[272] + x[273])) == 0)
    m.Equation(x[477] - x[476] - 0.5*(x[303]*(x[273] + x[274])) == 0)
    m.Equation(x[478] - x[477] - 0.5*(x[303]*(x[274] + x[275])) == 0)
    m.Equation(x[479] - x[478] - 0.5*(x[303]*(x[275] + x[276])) == 0)
    m.Equation(x[480] - x[479] - 0.5*(x[303]*(x[276] + x[277])) == 0)
    m.Equation(x[481] - x[480] - 0.5*(x[303]*(x[277] + x[278])) == 0)
    m.Equation(x[482] - x[481] - 0.5*(x[303]*(x[278] + x[279])) == 0)
    m.Equation(x[483] - x[482] - 0.5*(x[303]*(x[279] + x[280])) == 0)
    m.Equation(x[484] - x[483] - 0.5*(x[303]*(x[280] + x[281])) == 0)
    m.Equation(x[485] - x[484] - 0.5*(x[303]*(x[281] + x[282])) == 0)
    m.Equation(x[486] - x[485] - 0.5*(x[303]*(x[282] + x[283])) == 0)
    m.Equation(x[487] - x[486] - 0.5*(x[303]*(x[283] + x[284])) == 0)
    m.Equation(x[488] - x[487] - 0.5*(x[303]*(x[284] + x[285])) == 0)
    m.Equation(x[489] - x[488] - 0.5*(x[303]*(x[285] + x[286])) == 0)
    m.Equation(x[490] - x[489] - 0.5*(x[303]*(x[286] + x[287])) == 0)
    m.Equation(x[491] - x[490] - 0.5*(x[303]*(x[287] + x[288])) == 0)
    m.Equation(x[492] - x[491] - 0.5*(x[303]*(x[288] + x[289])) == 0)
    m.Equation(x[493] - x[492] - 0.5*(x[303]*(x[289] + x[290])) == 0)
    m.Equation(x[494] - x[493] - 0.5*(x[303]*(x[290] + x[291])) == 0)
    m.Equation(x[495] - x[494] - 0.5*(x[303]*(x[291] + x[292])) == 0)
    m.Equation(x[496] - x[495] - 0.5*(x[303]*(x[292] + x[293])) == 0)
    m.Equation(x[497] - x[496] - 0.5*(x[303]*(x[293] + x[294])) == 0)
    m.Equation(x[498] - x[497] - 0.5*(x[303]*(x[294] + x[295])) == 0)
    m.Equation(x[499] - x[498] - 0.5*(x[303]*(x[295] + x[296])) == 0)
    m.Equation(x[500] - x[499] - 0.5*(x[303]*(x[296] + x[297])) == 0)
    m.Equation(x[501] - x[500] - 0.5*(x[303]*(x[297] + x[298])) == 0)
    m.Equation(x[502] - x[501] - 0.5*(x[303]*(x[298] + x[299])) == 0)
    m.Equation(x[503] - x[502] - 0.5*(x[303]*(x[299] + x[300])) == 0)
    m.Equation(x[504] - x[503] - 0.5*(x[303]*(x[300] + x[301])) == 0)
    m.Equation(x[505] - x[504] - 0.5*(x[303]*(x[301] + x[302])) == 0)
    m.Equation(x[102] - x[101] - 0.5*((100*m.cos(x[0]) + 100*m.cos(x[1]))*x[303]) == 0)
    m.Equation(x[103] - x[102] - 0.5*((100*m.cos(x[1]) + 100*m.cos(x[2]))*x[303]) == 0)
    m.Equation(x[104] - x[103] - 0.5*((100*m.cos(x[2]) + 100*m.cos(x[3]))*x[303]) == 0)
    m.Equation(x[105] - x[104] - 0.5*((100*m.cos(x[3]) + 100*m.cos(x[4]))*x[303]) == 0)
    m.Equation(x[106] - x[105] - 0.5*((100*m.cos(x[4]) + 100*m.cos(x[5]))*x[303]) == 0)
    m.Equation(x[107] - x[106] - 0.5*((100*m.cos(x[5]) + 100*m.cos(x[6]))*x[303]) == 0)
    m.Equation(x[108] - x[107] - 0.5*((100*m.cos(x[6]) + 100*m.cos(x[7]))*x[303]) == 0)
    m.Equation(x[109] - x[108] - 0.5*((100*m.cos(x[7]) + 100*m.cos(x[8]))*x[303]) == 0)
    m.Equation(x[110] - x[109] - 0.5*((100*m.cos(x[8]) + 100*m.cos(x[9]))*x[303]) == 0)
    m.Equation(x[111] - x[110] - 0.5*((100*m.cos(x[9]) + 100*m.cos(x[10]))*x[303]) == 0)
    m.Equation(x[112] - x[111] - 0.5*((100*m.cos(x[10]) + 100*m.cos(x[11]))*x[303]) == 0)
    m.Equation(x[113] - x[112] - 0.5*((100*m.cos(x[11]) + 100*m.cos(x[12]))*x[303]) == 0)
    m.Equation(x[114] - x[113] - 0.5*((100*m.cos(x[12]) + 100*m.cos(x[13]))*x[303]) == 0)
    m.Equation(x[115] - x[114] - 0.5*((100*m.cos(x[13]) + 100*m.cos(x[14]))*x[303]) == 0)
    m.Equation(x[116] - x[115] - 0.5*((100*m.cos(x[14]) + 100*m.cos(x[15]))*x[303]) == 0)
    m.Equation(x[117] - x[116] - 0.5*((100*m.cos(x[15]) + 100*m.cos(x[16]))*x[303]) == 0)
    m.Equation(x[118] - x[117] - 0.5*((100*m.cos(x[16]) + 100*m.cos(x[17]))*x[303]) == 0)
    m.Equation(x[119] - x[118] - 0.5*((100*m.cos(x[17]) + 100*m.cos(x[18]))*x[303]) == 0)
    m.Equation(x[120] - x[119] - 0.5*((100*m.cos(x[18]) + 100*m.cos(x[19]))*x[303]) == 0)
    m.Equation(x[121] - x[120] - 0.5*((100*m.cos(x[19]) + 100*m.cos(x[20]))*x[303]) == 0)
    m.Equation(x[122] - x[121] - 0.5*((100*m.cos(x[20]) + 100*m.cos(x[21]))*x[303]) == 0)
    m.Equation(x[123] - x[122] - 0.5*((100*m.cos(x[21]) + 100*m.cos(x[22]))*x[303]) == 0)
    m.Equation(x[124] - x[123] - 0.5*((100*m.cos(x[22]) + 100*m.cos(x[23]))*x[303]) == 0)
    m.Equation(x[125] - x[124] - 0.5*((100*m.cos(x[23]) + 100*m.cos(x[24]))*x[303]) == 0)
    m.Equation(x[126] - x[125] - 0.5*((100*m.cos(x[24]) + 100*m.cos(x[25]))*x[303]) == 0)
    m.Equation(x[127] - x[126] - 0.5*((100*m.cos(x[25]) + 100*m.cos(x[26]))*x[303]) == 0)
    m.Equation(x[128] - x[127] - 0.5*((100*m.cos(x[26]) + 100*m.cos(x[27]))*x[303]) == 0)
    m.Equation(x[129] - x[128] - 0.5*((100*m.cos(x[27]) + 100*m.cos(x[28]))*x[303]) == 0)
    m.Equation(x[130] - x[129] - 0.5*((100*m.cos(x[28]) + 100*m.cos(x[29]))*x[303]) == 0)
    m.Equation(x[131] - x[130] - 0.5*((100*m.cos(x[29]) + 100*m.cos(x[30]))*x[303]) == 0)
    m.Equation(x[132] - x[131] - 0.5*((100*m.cos(x[30]) + 100*m.cos(x[31]))*x[303]) == 0)
    m.Equation(x[133] - x[132] - 0.5*((100*m.cos(x[31]) + 100*m.cos(x[32]))*x[303]) == 0)
    m.Equation(x[134] - x[133] - 0.5*((100*m.cos(x[32]) + 100*m.cos(x[33]))*x[303]) == 0)
    m.Equation(x[135] - x[134] - 0.5*((100*m.cos(x[33]) + 100*m.cos(x[34]))*x[303]) == 0)
    m.Equation(x[136] - x[135] - 0.5*((100*m.cos(x[34]) + 100*m.cos(x[35]))*x[303]) == 0)
    m.Equation(x[137] - x[136] - 0.5*((100*m.cos(x[35]) + 100*m.cos(x[36]))*x[303]) == 0)
    m.Equation(x[138] - x[137] - 0.5*((100*m.cos(x[36]) + 100*m.cos(x[37]))*x[303]) == 0)
    m.Equation(x[139] - x[138] - 0.5*((100*m.cos(x[37]) + 100*m.cos(x[38]))*x[303]) == 0)
    m.Equation(x[140] - x[139] - 0.5*((100*m.cos(x[38]) + 100*m.cos(x[39]))*x[303]) == 0)
    m.Equation(x[141] - x[140] - 0.5*((100*m.cos(x[39]) + 100*m.cos(x[40]))*x[303]) == 0)
    m.Equation(x[142] - x[141] - 0.5*((100*m.cos(x[40]) + 100*m.cos(x[41]))*x[303]) == 0)
    m.Equation(x[143] - x[142] - 0.5*((100*m.cos(x[41]) + 100*m.cos(x[42]))*x[303]) == 0)
    m.Equation(x[144] - x[143] - 0.5*((100*m.cos(x[42]) + 100*m.cos(x[43]))*x[303]) == 0)
    m.Equation(x[145] - x[144] - 0.5*((100*m.cos(x[43]) + 100*m.cos(x[44]))*x[303]) == 0)
    m.Equation(x[146] - x[145] - 0.5*((100*m.cos(x[44]) + 100*m.cos(x[45]))*x[303]) == 0)
    m.Equation(x[147] - x[146] - 0.5*((100*m.cos(x[45]) + 100*m.cos(x[46]))*x[303]) == 0)
    m.Equation(x[148] - x[147] - 0.5*((100*m.cos(x[46]) + 100*m.cos(x[47]))*x[303]) == 0)
    m.Equation(x[149] - x[148] - 0.5*((100*m.cos(x[47]) + 100*m.cos(x[48]))*x[303]) == 0)
    m.Equation(x[150] - x[149] - 0.5*((100*m.cos(x[48]) + 100*m.cos(x[49]))*x[303]) == 0)
    m.Equation(x[151] - x[150] - 0.5*((100*m.cos(x[49]) + 100*m.cos(x[50]))*x[303]) == 0)
    m.Equation(x[152] - x[151] - 0.5*((100*m.cos(x[50]) + 100*m.cos(x[51]))*x[303]) == 0)
    m.Equation(x[153] - x[152] - 0.5*((100*m.cos(x[51]) + 100*m.cos(x[52]))*x[303]) == 0)
    m.Equation(x[154] - x[153] - 0.5*((100*m.cos(x[52]) + 100*m.cos(x[53]))*x[303]) == 0)
    m.Equation(x[155] - x[154] - 0.5*((100*m.cos(x[53]) + 100*m.cos(x[54]))*x[303]) == 0)
    m.Equation(x[156] - x[155] - 0.5*((100*m.cos(x[54]) + 100*m.cos(x[55]))*x[303]) == 0)
    m.Equation(x[157] - x[156] - 0.5*((100*m.cos(x[55]) + 100*m.cos(x[56]))*x[303]) == 0)
    m.Equation(x[158] - x[157] - 0.5*((100*m.cos(x[56]) + 100*m.cos(x[57]))*x[303]) == 0)
    m.Equation(x[159] - x[158] - 0.5*((100*m.cos(x[57]) + 100*m.cos(x[58]))*x[303]) == 0)
    m.Equation(x[160] - x[159] - 0.5*((100*m.cos(x[58]) + 100*m.cos(x[59]))*x[303]) == 0)
    m.Equation(x[161] - x[160] - 0.5*((100*m.cos(x[59]) + 100*m.cos(x[60]))*x[303]) == 0)
    m.Equation(x[162] - x[161] - 0.5*((100*m.cos(x[60]) + 100*m.cos(x[61]))*x[303]) == 0)
    m.Equation(x[163] - x[162] - 0.5*((100*m.cos(x[61]) + 100*m.cos(x[62]))*x[303]) == 0)
    m.Equation(x[164] - x[163] - 0.5*((100*m.cos(x[62]) + 100*m.cos(x[63]))*x[303]) == 0)
    m.Equation(x[165] - x[164] - 0.5*((100*m.cos(x[63]) + 100*m.cos(x[64]))*x[303]) == 0)
    m.Equation(x[166] - x[165] - 0.5*((100*m.cos(x[64]) + 100*m.cos(x[65]))*x[303]) == 0)
    m.Equation(x[167] - x[166] - 0.5*((100*m.cos(x[65]) + 100*m.cos(x[66]))*x[303]) == 0)
    m.Equation(x[168] - x[167] - 0.5*((100*m.cos(x[66]) + 100*m.cos(x[67]))*x[303]) == 0)
    m.Equation(x[169] - x[168] - 0.5*((100*m.cos(x[67]) + 100*m.cos(x[68]))*x[303]) == 0)
    m.Equation(x[170] - x[169] - 0.5*((100*m.cos(x[68]) + 100*m.cos(x[69]))*x[303]) == 0)
    m.Equation(x[171] - x[170] - 0.5*((100*m.cos(x[69]) + 100*m.cos(x[70]))*x[303]) == 0)
    m.Equation(x[172] - x[171] - 0.5*((100*m.cos(x[70]) + 100*m.cos(x[71]))*x[303]) == 0)
    m.Equation(x[173] - x[172] - 0.5*((100*m.cos(x[71]) + 100*m.cos(x[72]))*x[303]) == 0)
    m.Equation(x[174] - x[173] - 0.5*((100*m.cos(x[72]) + 100*m.cos(x[73]))*x[303]) == 0)
    m.Equation(x[175] - x[174] - 0.5*((100*m.cos(x[73]) + 100*m.cos(x[74]))*x[303]) == 0)
    m.Equation(x[176] - x[175] - 0.5*((100*m.cos(x[74]) + 100*m.cos(x[75]))*x[303]) == 0)
    m.Equation(x[177] - x[176] - 0.5*((100*m.cos(x[75]) + 100*m.cos(x[76]))*x[303]) == 0)
    m.Equation(x[178] - x[177] - 0.5*((100*m.cos(x[76]) + 100*m.cos(x[77]))*x[303]) == 0)
    m.Equation(x[179] - x[178] - 0.5*((100*m.cos(x[77]) + 100*m.cos(x[78]))*x[303]) == 0)
    m.Equation(x[180] - x[179] - 0.5*((100*m.cos(x[78]) + 100*m.cos(x[79]))*x[303]) == 0)
    m.Equation(x[181] - x[180] - 0.5*((100*m.cos(x[79]) + 100*m.cos(x[80]))*x[303]) == 0)
    m.Equation(x[182] - x[181] - 0.5*((100*m.cos(x[80]) + 100*m.cos(x[81]))*x[303]) == 0)
    m.Equation(x[183] - x[182] - 0.5*((100*m.cos(x[81]) + 100*m.cos(x[82]))*x[303]) == 0)
    m.Equation(x[184] - x[183] - 0.5*((100*m.cos(x[82]) + 100*m.cos(x[83]))*x[303]) == 0)
    m.Equation(x[185] - x[184] - 0.5*((100*m.cos(x[83]) + 100*m.cos(x[84]))*x[303]) == 0)
    m.Equation(x[186] - x[185] - 0.5*((100*m.cos(x[84]) + 100*m.cos(x[85]))*x[303]) == 0)
    m.Equation(x[187] - x[186] - 0.5*((100*m.cos(x[85]) + 100*m.cos(x[86]))*x[303]) == 0)
    m.Equation(x[188] - x[187] - 0.5*((100*m.cos(x[86]) + 100*m.cos(x[87]))*x[303]) == 0)
    m.Equation(x[189] - x[188] - 0.5*((100*m.cos(x[87]) + 100*m.cos(x[88]))*x[303]) == 0)
    m.Equation(x[190] - x[189] - 0.5*((100*m.cos(x[88]) + 100*m.cos(x[89]))*x[303]) == 0)
    m.Equation(x[191] - x[190] - 0.5*((100*m.cos(x[89]) + 100*m.cos(x[90]))*x[303]) == 0)
    m.Equation(x[192] - x[191] - 0.5*((100*m.cos(x[90]) + 100*m.cos(x[91]))*x[303]) == 0)
    m.Equation(x[193] - x[192] - 0.5*((100*m.cos(x[91]) + 100*m.cos(x[92]))*x[303]) == 0)
    m.Equation(x[194] - x[193] - 0.5*((100*m.cos(x[92]) + 100*m.cos(x[93]))*x[303]) == 0)
    m.Equation(x[195] - x[194] - 0.5*((100*m.cos(x[93]) + 100*m.cos(x[94]))*x[303]) == 0)
    m.Equation(x[196] - x[195] - 0.5*((100*m.cos(x[94]) + 100*m.cos(x[95]))*x[303]) == 0)
    m.Equation(x[197] - x[196] - 0.5*((100*m.cos(x[95]) + 100*m.cos(x[96]))*x[303]) == 0)
    m.Equation(x[198] - x[197] - 0.5*((100*m.cos(x[96]) + 100*m.cos(x[97]))*x[303]) == 0)
    m.Equation(x[199] - x[198] - 0.5*((100*m.cos(x[97]) + 100*m.cos(x[98]))*x[303]) == 0)
    m.Equation(x[200] - x[199] - 0.5*((100*m.cos(x[98]) + 100*m.cos(x[99]))*x[303]) == 0)
    m.Equation(x[201] - x[200] - 0.5*((100*m.cos(x[99]) + 100*m.cos(x[100]))*x[303]) == 0)
    m.Equation(x[203] - x[202] - 0.5*((100*m.sin(x[0]) + 100*m.sin(x[1]))*x[303]) == 0)
    m.Equation(x[204] - x[203] - 0.5*((100*m.sin(x[1]) + 100*m.sin(x[2]))*x[303]) == 0)
    m.Equation(x[205] - x[204] - 0.5*((100*m.sin(x[2]) + 100*m.sin(x[3]))*x[303]) == 0)
    m.Equation(x[206] - x[205] - 0.5*((100*m.sin(x[3]) + 100*m.sin(x[4]))*x[303]) == 0)
    m.Equation(x[207] - x[206] - 0.5*((100*m.sin(x[4]) + 100*m.sin(x[5]))*x[303]) == 0)
    m.Equation(x[208] - x[207] - 0.5*((100*m.sin(x[5]) + 100*m.sin(x[6]))*x[303]) == 0)
    m.Equation(x[209] - x[208] - 0.5*((100*m.sin(x[6]) + 100*m.sin(x[7]))*x[303]) == 0)
    m.Equation(x[210] - x[209] - 0.5*((100*m.sin(x[7]) + 100*m.sin(x[8]))*x[303]) == 0)
    m.Equation(x[211] - x[210] - 0.5*((100*m.sin(x[8]) + 100*m.sin(x[9]))*x[303]) == 0)
    m.Equation(x[212] - x[211] - 0.5*((100*m.sin(x[9]) + 100*m.sin(x[10]))*x[303]) == 0)
    m.Equation(x[213] - x[212] - 0.5*((100*m.sin(x[10]) + 100*m.sin(x[11]))*x[303]) == 0)
    m.Equation(x[214] - x[213] - 0.5*((100*m.sin(x[11]) + 100*m.sin(x[12]))*x[303]) == 0)
    m.Equation(x[215] - x[214] - 0.5*((100*m.sin(x[12]) + 100*m.sin(x[13]))*x[303]) == 0)
    m.Equation(x[216] - x[215] - 0.5*((100*m.sin(x[13]) + 100*m.sin(x[14]))*x[303]) == 0)
    m.Equation(x[217] - x[216] - 0.5*((100*m.sin(x[14]) + 100*m.sin(x[15]))*x[303]) == 0)
    m.Equation(x[218] - x[217] - 0.5*((100*m.sin(x[15]) + 100*m.sin(x[16]))*x[303]) == 0)
    m.Equation(x[219] - x[218] - 0.5*((100*m.sin(x[16]) + 100*m.sin(x[17]))*x[303]) == 0)
    m.Equation(x[220] - x[219] - 0.5*((100*m.sin(x[17]) + 100*m.sin(x[18]))*x[303]) == 0)
    m.Equation(x[221] - x[220] - 0.5*((100*m.sin(x[18]) + 100*m.sin(x[19]))*x[303]) == 0)
    m.Equation(x[222] - x[221] - 0.5*((100*m.sin(x[19]) + 100*m.sin(x[20]))*x[303]) == 0)
    m.Equation(x[223] - x[222] - 0.5*((100*m.sin(x[20]) + 100*m.sin(x[21]))*x[303]) == 0)
    m.Equation(x[224] - x[223] - 0.5*((100*m.sin(x[21]) + 100*m.sin(x[22]))*x[303]) == 0)
    m.Equation(x[225] - x[224] - 0.5*((100*m.sin(x[22]) + 100*m.sin(x[23]))*x[303]) == 0)
    m.Equation(x[226] - x[225] - 0.5*((100*m.sin(x[23]) + 100*m.sin(x[24]))*x[303]) == 0)
    m.Equation(x[227] - x[226] - 0.5*((100*m.sin(x[24]) + 100*m.sin(x[25]))*x[303]) == 0)
    m.Equation(x[228] - x[227] - 0.5*((100*m.sin(x[25]) + 100*m.sin(x[26]))*x[303]) == 0)
    m.Equation(x[229] - x[228] - 0.5*((100*m.sin(x[26]) + 100*m.sin(x[27]))*x[303]) == 0)
    m.Equation(x[230] - x[229] - 0.5*((100*m.sin(x[27]) + 100*m.sin(x[28]))*x[303]) == 0)
    m.Equation(x[231] - x[230] - 0.5*((100*m.sin(x[28]) + 100*m.sin(x[29]))*x[303]) == 0)
    m.Equation(x[232] - x[231] - 0.5*((100*m.sin(x[29]) + 100*m.sin(x[30]))*x[303]) == 0)
    m.Equation(x[233] - x[232] - 0.5*((100*m.sin(x[30]) + 100*m.sin(x[31]))*x[303]) == 0)
    m.Equation(x[234] - x[233] - 0.5*((100*m.sin(x[31]) + 100*m.sin(x[32]))*x[303]) == 0)
    m.Equation(x[235] - x[234] - 0.5*((100*m.sin(x[32]) + 100*m.sin(x[33]))*x[303]) == 0)
    m.Equation(x[236] - x[235] - 0.5*((100*m.sin(x[33]) + 100*m.sin(x[34]))*x[303]) == 0)
    m.Equation(x[237] - x[236] - 0.5*((100*m.sin(x[34]) + 100*m.sin(x[35]))*x[303]) == 0)
    m.Equation(x[238] - x[237] - 0.5*((100*m.sin(x[35]) + 100*m.sin(x[36]))*x[303]) == 0)
    m.Equation(x[239] - x[238] - 0.5*((100*m.sin(x[36]) + 100*m.sin(x[37]))*x[303]) == 0)
    m.Equation(x[240] - x[239] - 0.5*((100*m.sin(x[37]) + 100*m.sin(x[38]))*x[303]) == 0)
    m.Equation(x[241] - x[240] - 0.5*((100*m.sin(x[38]) + 100*m.sin(x[39]))*x[303]) == 0)
    m.Equation(x[242] - x[241] - 0.5*((100*m.sin(x[39]) + 100*m.sin(x[40]))*x[303]) == 0)
    m.Equation(x[243] - x[242] - 0.5*((100*m.sin(x[40]) + 100*m.sin(x[41]))*x[303]) == 0)
    m.Equation(x[244] - x[243] - 0.5*((100*m.sin(x[41]) + 100*m.sin(x[42]))*x[303]) == 0)
    m.Equation(x[245] - x[244] - 0.5*((100*m.sin(x[42]) + 100*m.sin(x[43]))*x[303]) == 0)
    m.Equation(x[246] - x[245] - 0.5*((100*m.sin(x[43]) + 100*m.sin(x[44]))*x[303]) == 0)
    m.Equation(x[247] - x[246] - 0.5*((100*m.sin(x[44]) + 100*m.sin(x[45]))*x[303]) == 0)
    m.Equation(x[248] - x[247] - 0.5*((100*m.sin(x[45]) + 100*m.sin(x[46]))*x[303]) == 0)
    m.Equation(x[249] - x[248] - 0.5*((100*m.sin(x[46]) + 100*m.sin(x[47]))*x[303]) == 0)
    m.Equation(x[250] - x[249] - 0.5*((100*m.sin(x[47]) + 100*m.sin(x[48]))*x[303]) == 0)
    m.Equation(x[251] - x[250] - 0.5*((100*m.sin(x[48]) + 100*m.sin(x[49]))*x[303]) == 0)
    m.Equation(x[252] - x[251] - 0.5*((100*m.sin(x[49]) + 100*m.sin(x[50]))*x[303]) == 0)
    m.Equation(x[253] - x[252] - 0.5*((100*m.sin(x[50]) + 100*m.sin(x[51]))*x[303]) == 0)
    m.Equation(x[254] - x[253] - 0.5*((100*m.sin(x[51]) + 100*m.sin(x[52]))*x[303]) == 0)
    m.Equation(x[255] - x[254] - 0.5*((100*m.sin(x[52]) + 100*m.sin(x[53]))*x[303]) == 0)
    m.Equation(x[256] - x[255] - 0.5*((100*m.sin(x[53]) + 100*m.sin(x[54]))*x[303]) == 0)
    m.Equation(x[257] - x[256] - 0.5*((100*m.sin(x[54]) + 100*m.sin(x[55]))*x[303]) == 0)
    m.Equation(x[258] - x[257] - 0.5*((100*m.sin(x[55]) + 100*m.sin(x[56]))*x[303]) == 0)
    m.Equation(x[259] - x[258] - 0.5*((100*m.sin(x[56]) + 100*m.sin(x[57]))*x[303]) == 0)
    m.Equation(x[260] - x[259] - 0.5*((100*m.sin(x[57]) + 100*m.sin(x[58]))*x[303]) == 0)
    m.Equation(x[261] - x[260] - 0.5*((100*m.sin(x[58]) + 100*m.sin(x[59]))*x[303]) == 0)
    m.Equation(x[262] - x[261] - 0.5*((100*m.sin(x[59]) + 100*m.sin(x[60]))*x[303]) == 0)
    m.Equation(x[263] - x[262] - 0.5*((100*m.sin(x[60]) + 100*m.sin(x[61]))*x[303]) == 0)
    m.Equation(x[264] - x[263] - 0.5*((100*m.sin(x[61]) + 100*m.sin(x[62]))*x[303]) == 0)
    m.Equation(x[265] - x[264] - 0.5*((100*m.sin(x[62]) + 100*m.sin(x[63]))*x[303]) == 0)
    m.Equation(x[266] - x[265] - 0.5*((100*m.sin(x[63]) + 100*m.sin(x[64]))*x[303]) == 0)
    m.Equation(x[267] - x[266] - 0.5*((100*m.sin(x[64]) + 100*m.sin(x[65]))*x[303]) == 0)
    m.Equation(x[268] - x[267] - 0.5*((100*m.sin(x[65]) + 100*m.sin(x[66]))*x[303]) == 0)
    m.Equation(x[269] - x[268] - 0.5*((100*m.sin(x[66]) + 100*m.sin(x[67]))*x[303]) == 0)
    m.Equation(x[270] - x[269] - 0.5*((100*m.sin(x[67]) + 100*m.sin(x[68]))*x[303]) == 0)
    m.Equation(x[271] - x[270] - 0.5*((100*m.sin(x[68]) + 100*m.sin(x[69]))*x[303]) == 0)
    m.Equation(x[272] - x[271] - 0.5*((100*m.sin(x[69]) + 100*m.sin(x[70]))*x[303]) == 0)
    m.Equation(x[273] - x[272] - 0.5*((100*m.sin(x[70]) + 100*m.sin(x[71]))*x[303]) == 0)
    m.Equation(x[274] - x[273] - 0.5*((100*m.sin(x[71]) + 100*m.sin(x[72]))*x[303]) == 0)
    m.Equation(x[275] - x[274] - 0.5*((100*m.sin(x[72]) + 100*m.sin(x[73]))*x[303]) == 0)
    m.Equation(x[276] - x[275] - 0.5*((100*m.sin(x[73]) + 100*m.sin(x[74]))*x[303]) == 0)
    m.Equation(x[277] - x[276] - 0.5*((100*m.sin(x[74]) + 100*m.sin(x[75]))*x[303]) == 0)
    m.Equation(x[278] - x[277] - 0.5*((100*m.sin(x[75]) + 100*m.sin(x[76]))*x[303]) == 0)
    m.Equation(x[279] - x[278] - 0.5*((100*m.sin(x[76]) + 100*m.sin(x[77]))*x[303]) == 0)
    m.Equation(x[280] - x[279] - 0.5*((100*m.sin(x[77]) + 100*m.sin(x[78]))*x[303]) == 0)
    m.Equation(x[281] - x[280] - 0.5*((100*m.sin(x[78]) + 100*m.sin(x[79]))*x[303]) == 0)
    m.Equation(x[282] - x[281] - 0.5*((100*m.sin(x[79]) + 100*m.sin(x[80]))*x[303]) == 0)
    m.Equation(x[283] - x[282] - 0.5*((100*m.sin(x[80]) + 100*m.sin(x[81]))*x[303]) == 0)
    m.Equation(x[284] - x[283] - 0.5*((100*m.sin(x[81]) + 100*m.sin(x[82]))*x[303]) == 0)
    m.Equation(x[285] - x[284] - 0.5*((100*m.sin(x[82]) + 100*m.sin(x[83]))*x[303]) == 0)
    m.Equation(x[286] - x[285] - 0.5*((100*m.sin(x[83]) + 100*m.sin(x[84]))*x[303]) == 0)
    m.Equation(x[287] - x[286] - 0.5*((100*m.sin(x[84]) + 100*m.sin(x[85]))*x[303]) == 0)
    m.Equation(x[288] - x[287] - 0.5*((100*m.sin(x[85]) + 100*m.sin(x[86]))*x[303]) == 0)
    m.Equation(x[289] - x[288] - 0.5*((100*m.sin(x[86]) + 100*m.sin(x[87]))*x[303]) == 0)
    m.Equation(x[290] - x[289] - 0.5*((100*m.sin(x[87]) + 100*m.sin(x[88]))*x[303]) == 0)
    m.Equation(x[291] - x[290] - 0.5*((100*m.sin(x[88]) + 100*m.sin(x[89]))*x[303]) == 0)
    m.Equation(x[292] - x[291] - 0.5*((100*m.sin(x[89]) + 100*m.sin(x[90]))*x[303]) == 0)
    m.Equation(x[293] - x[292] - 0.5*((100*m.sin(x[90]) + 100*m.sin(x[91]))*x[303]) == 0)
    m.Equation(x[294] - x[293] - 0.5*((100*m.sin(x[91]) + 100*m.sin(x[92]))*x[303]) == 0)
    m.Equation(x[295] - x[294] - 0.5*((100*m.sin(x[92]) + 100*m.sin(x[93]))*x[303]) == 0)
    m.Equation(x[296] - x[295] - 0.5*((100*m.sin(x[93]) + 100*m.sin(x[94]))*x[303]) == 0)
    m.Equation(x[297] - x[296] - 0.5*((100*m.sin(x[94]) + 100*m.sin(x[95]))*x[303]) == 0)
    m.Equation(x[298] - x[297] - 0.5*((100*m.sin(x[95]) + 100*m.sin(x[96]))*x[303]) == 0)
    m.Equation(x[299] - x[298] - 0.5*((100*m.sin(x[96]) + 100*m.sin(x[97]))*x[303]) == 0)
    m.Equation(x[300] - x[299] - 0.5*((100*m.sin(x[97]) + 100*m.sin(x[98]))*x[303]) == 0)
    m.Equation(x[301] - x[300] - 0.5*((100*m.sin(x[98]) + 100*m.sin(x[99]))*x[303]) == 0)
    m.Equation(x[302] - x[301] - 0.5*((100*m.sin(x[99]) + 100*m.sin(x[100]))*x[303]) == 0)
    m.Minimize(100*x[303])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
