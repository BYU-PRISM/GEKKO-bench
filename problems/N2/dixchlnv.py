"""dixchlnv

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  variant of a constrained problem set as a challenge for SQP methods by L.C.W. Dixon at the
              APMOD91 Conference
Type:         NLP, minimize
Solver size:  100 variables (0 integer), 50 equations, 0 slacks
Model:        100 variables, 50 constraints (50 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions: log
Reference:    0.0, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       dixchlnv.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [2, 0.3333333333333333, 4, 0.2, 6, 0.14285714285714285, 8, 0.1111111111111111, 10, 0.09090909090909091, 
        12, 0.07692307692307693, 14, 0.06666666666666667, 16, 0.058823529411764705, 18, 0.05263157894736842, 
        20, 0.047619047619047616, 22, 0.043478260869565216, 24, 0.04, 26, 0.037037037037037035, 28, 0.034482758620689655, 
        30, 0.03225806451612903, 32, 0.030303030303030304, 34, 0.02857142857142857, 36, 0.02702702702702703, 
        38, 0.02564102564102564, 40, 0.024390243902439025, 42, 0.023255813953488372, 44, 0.022222222222222223, 
        46, 0.02127659574468085, 48, 0.02040816326530612, 50, 0.0196078431372549, 52, 0.018867924528301886, 54, 
        0.01818181818181818, 56, 0.017543859649122806, 58, 0.01694915254237288, 60, 0.01639344262295082, 62, 
        0.015873015873015872, 64, 0.015384615384615385, 66, 0.014925373134328358, 68, 0.014492753623188406, 70, 
        0.014084507042253521, 72, 0.0136986301369863, 74, 0.013333333333333334, 76, 0.012987012987012988, 78, 
        0.012658227848101266, 80, 0.012345679012345678, 82, 0.012048192771084338, 84, 0.011764705882352941, 86, 
        0.011494252873563218, 88, 0.011235955056179775, 90, 0.01098901098901099, 92, 0.010752688172043012, 94, 
        0.010526315789473684, 96, 0.010309278350515464, 98, 0.010101010101010102, 100, 0.009900990099009901]
    lb = [1e-08]*100
    ub = [None]*100
    x = [m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(100)]
    m.Equation(m.log(x[0]) + m.log(x[1]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) == 0)
    m.Equation(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]) == 0)
    t0 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t1 = m.Intermediate(m.log(x[80]) + m.log(x[81]))
    m.Equation(t0 + t1 == 0)
    t2 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t3 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]))
    m.Equation(t2 + t3 == 0)
    t4 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t5 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]) + m.log(x[84]) + m.log(x[85]))
    m.Equation(t4 + t5 == 0)
    t6 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t7 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]) + m.log(x[84]) + m.log(x[85]) + m.log(x[86])
        + m.log(x[87]))
    m.Equation(t6 + t7 == 0)
    t8 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t9 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]) + m.log(x[84]) + m.log(x[85]) + m.log(x[86])
        + m.log(x[87]) + m.log(x[88]) + m.log(x[89]))
    m.Equation(t8 + t9 == 0)
    t10 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t11 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]) + m.log(x[84]) + m.log(x[85]) + m.log(x[86])
        + m.log(x[87]) + m.log(x[88]) + m.log(x[89]) + m.log(x[90]) + m.log(x[91]))
    m.Equation(t10 + t11 == 0)
    t12 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t13 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]) + m.log(x[84]) + m.log(x[85]) + m.log(x[86])
        + m.log(x[87]) + m.log(x[88]) + m.log(x[89]) + m.log(x[90]) + m.log(x[91]) + m.log(x[92])
        + m.log(x[93]))
    m.Equation(t12 + t13 == 0)
    t14 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t15 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]) + m.log(x[84]) + m.log(x[85]) + m.log(x[86])
        + m.log(x[87]) + m.log(x[88]) + m.log(x[89]) + m.log(x[90]) + m.log(x[91]) + m.log(x[92])
        + m.log(x[93]) + m.log(x[94]) + m.log(x[95]))
    m.Equation(t14 + t15 == 0)
    t16 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t17 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]) + m.log(x[84]) + m.log(x[85]) + m.log(x[86])
        + m.log(x[87]) + m.log(x[88]) + m.log(x[89]) + m.log(x[90]) + m.log(x[91]) + m.log(x[92])
        + m.log(x[93]) + m.log(x[94]) + m.log(x[95]) + m.log(x[96]) + m.log(x[97]))
    m.Equation(t16 + t17 == 0)
    t18 = m.Intermediate(m.log(x[0]) + m.log(x[1]) + m.log(x[2]) + m.log(x[3]) + m.log(x[4]) + m.log(x[5]) + m.log(x[6])
        + m.log(x[7]) + m.log(x[8]) + m.log(x[9]) + m.log(x[10]) + m.log(x[11]) + m.log(x[12])
        + m.log(x[13]) + m.log(x[14]) + m.log(x[15]) + m.log(x[16]) + m.log(x[17]) + m.log(x[18])
        + m.log(x[19]) + m.log(x[20]) + m.log(x[21]) + m.log(x[22]) + m.log(x[23]) + m.log(x[24])
        + m.log(x[25]) + m.log(x[26]) + m.log(x[27]) + m.log(x[28]) + m.log(x[29]) + m.log(x[30])
        + m.log(x[31]) + m.log(x[32]) + m.log(x[33]) + m.log(x[34]) + m.log(x[35]) + m.log(x[36])
        + m.log(x[37]) + m.log(x[38]) + m.log(x[39]) + m.log(x[40]) + m.log(x[41]) + m.log(x[42])
        + m.log(x[43]) + m.log(x[44]) + m.log(x[45]) + m.log(x[46]) + m.log(x[47]) + m.log(x[48])
        + m.log(x[49]) + m.log(x[50]) + m.log(x[51]) + m.log(x[52]) + m.log(x[53]) + m.log(x[54])
        + m.log(x[55]) + m.log(x[56]) + m.log(x[57]) + m.log(x[58]) + m.log(x[59]) + m.log(x[60])
        + m.log(x[61]) + m.log(x[62]) + m.log(x[63]) + m.log(x[64]) + m.log(x[65]) + m.log(x[66])
        + m.log(x[67]) + m.log(x[68]) + m.log(x[69]) + m.log(x[70]) + m.log(x[71]) + m.log(x[72])
        + m.log(x[73]) + m.log(x[74]) + m.log(x[75]) + m.log(x[76]) + m.log(x[77]) + m.log(x[78])
        + m.log(x[79]))
    t19 = m.Intermediate(m.log(x[80]) + m.log(x[81]) + m.log(x[82]) + m.log(x[83]) + m.log(x[84]) + m.log(x[85]) + m.log(x[86])
        + m.log(x[87]) + m.log(x[88]) + m.log(x[89]) + m.log(x[90]) + m.log(x[91]) + m.log(x[92])
        + m.log(x[93]) + m.log(x[94]) + m.log(x[95]) + m.log(x[96]) + m.log(x[97]) + m.log(x[98])
        + m.log(x[99]))
    m.Equation(t18 + t19 == 0)
    t20 = m.Intermediate(100*(x[1] - x[0]**2)**2 + (x[0] - 1)**2 + 90*(x[3] - x[2]**2)**2 + (x[2] - 1)**2 + 10.1*(x[1] - 1)**2
        + 10.1*(x[3] - 1)**2 + 19.8*((x[1] - 1)*(x[3] - 1)) + 100*(x[2] - x[1]**2)**2 + (x[1] - 1)**2
        + 90*(x[4] - x[3]**2)**2 + (x[3] - 1)**2 + 10.1*(x[2] - 1)**2 + 10.1*(x[4] - 1)**2
        + 19.8*((x[2] - 1)*(x[4] - 1)) + 100*(x[3] - x[2]**2)**2 + (x[2] - 1)**2 + 90*(x[5] - x[4]**2)**2
        + (x[4] - 1)**2 + 10.1*(x[3] - 1)**2 + 10.1*(x[5] - 1)**2 + 19.8*((x[3] - 1)*(x[5] - 1))
        + 100*(x[4] - x[3]**2)**2 + (x[3] - 1)**2 + 90*(x[6] - x[5]**2)**2 + (x[5] - 1)**2
        + 10.1*(x[4] - 1)**2 + 10.1*(x[6] - 1)**2 + 19.8*((x[4] - 1)*(x[6] - 1)) + 100*(x[5] - x[4]**2)**2
        + (x[4] - 1)**2 + 90*(x[7] - x[6]**2)**2 + (x[6] - 1)**2 + 10.1*(x[5] - 1)**2 + 10.1*(x[7] - 1)**2
        + 19.8*((x[5] - 1)*(x[7] - 1)) + 100*(x[6] - x[5]**2)**2 + (x[5] - 1)**2 + 90*(x[8] - x[7]**2)**2
        + (x[7] - 1)**2 + 10.1*(x[6] - 1)**2 + 10.1*(x[8] - 1)**2 + 19.8*((x[6] - 1)*(x[8] - 1))
        + 100*(x[7] - x[6]**2)**2 + (x[6] - 1)**2 + 90*(x[9] - x[8]**2)**2 + (x[8] - 1)**2
        + 10.1*(x[7] - 1)**2 + 10.1*(x[9] - 1)**2 + 19.8*((x[7] - 1)*(x[9] - 1)) + 100*(x[8] - x[7]**2)**2
        + (x[7] - 1)**2 + 90*(x[10] - x[9]**2)**2 + (x[9] - 1)**2 + 10.1*(x[8] - 1)**2
        + 10.1*(x[10] - 1)**2 + 19.8*((x[8] - 1)*(x[10] - 1)) + 100*(x[9] - x[8]**2)**2 + (x[8] - 1)**2
        + 90*(x[11] - x[10]**2)**2 + (x[10] - 1)**2 + 10.1*(x[9] - 1)**2 + 10.1*(x[11] - 1)**2
        + 19.8*((x[9] - 1)*(x[11] - 1)) + 100*(x[10] - x[9]**2)**2 + (x[9] - 1)**2
        + 90*(x[12] - x[11]**2)**2 + (x[11] - 1)**2 + 10.1*(x[10] - 1)**2 + 10.1*(x[12] - 1)**2
        + 19.8*((x[10] - 1)*(x[12] - 1)) + 100*(x[11] - x[10]**2)**2 + (x[10] - 1)**2
        + 90*(x[13] - x[12]**2)**2 + (x[12] - 1)**2 + 10.1*(x[11] - 1)**2 + 10.1*(x[13] - 1)**2
        + 19.8*((x[11] - 1)*(x[13] - 1)) + 100*(x[12] - x[11]**2)**2 + (x[11] - 1)**2
        + 90*(x[14] - x[13]**2)**2)
    t21 = m.Intermediate((x[13] - 1)**2 + 10.1*(x[12] - 1)**2 + 10.1*(x[14] - 1)**2 + 19.8*((x[12] - 1)*(x[14] - 1))
        + 100*(x[13] - x[12]**2)**2 + (x[12] - 1)**2 + 90*(x[15] - x[14]**2)**2 + (x[14] - 1)**2
        + 10.1*(x[13] - 1)**2 + 10.1*(x[15] - 1)**2 + 19.8*((x[13] - 1)*(x[15] - 1))
        + 100*(x[14] - x[13]**2)**2 + (x[13] - 1)**2 + 90*(x[16] - x[15]**2)**2 + (x[15] - 1)**2
        + 10.1*(x[14] - 1)**2 + 10.1*(x[16] - 1)**2 + 19.8*((x[14] - 1)*(x[16] - 1))
        + 100*(x[15] - x[14]**2)**2 + (x[14] - 1)**2 + 90*(x[17] - x[16]**2)**2 + (x[16] - 1)**2
        + 10.1*(x[15] - 1)**2 + 10.1*(x[17] - 1)**2 + 19.8*((x[15] - 1)*(x[17] - 1))
        + 100*(x[16] - x[15]**2)**2 + (x[15] - 1)**2 + 90*(x[18] - x[17]**2)**2 + (x[17] - 1)**2
        + 10.1*(x[16] - 1)**2 + 10.1*(x[18] - 1)**2 + 19.8*((x[16] - 1)*(x[18] - 1))
        + 100*(x[17] - x[16]**2)**2 + (x[16] - 1)**2 + 90*(x[19] - x[18]**2)**2 + (x[18] - 1)**2
        + 10.1*(x[17] - 1)**2 + 10.1*(x[19] - 1)**2 + 19.8*((x[17] - 1)*(x[19] - 1))
        + 100*(x[18] - x[17]**2)**2 + (x[17] - 1)**2 + 90*(x[20] - x[19]**2)**2 + (x[19] - 1)**2
        + 10.1*(x[18] - 1)**2 + 10.1*(x[20] - 1)**2 + 19.8*((x[18] - 1)*(x[20] - 1))
        + 100*(x[19] - x[18]**2)**2 + (x[18] - 1)**2 + 90*(x[21] - x[20]**2)**2 + (x[20] - 1)**2
        + 10.1*(x[19] - 1)**2 + 10.1*(x[21] - 1)**2 + 19.8*((x[19] - 1)*(x[21] - 1))
        + 100*(x[20] - x[19]**2)**2 + (x[19] - 1)**2 + 90*(x[22] - x[21]**2)**2 + (x[21] - 1)**2
        + 10.1*(x[20] - 1)**2 + 10.1*(x[22] - 1)**2 + 19.8*((x[20] - 1)*(x[22] - 1))
        + 100*(x[21] - x[20]**2)**2 + (x[20] - 1)**2 + 90*(x[23] - x[22]**2)**2 + (x[22] - 1)**2
        + 10.1*(x[21] - 1)**2 + 10.1*(x[23] - 1)**2 + 19.8*((x[21] - 1)*(x[23] - 1))
        + 100*(x[22] - x[21]**2)**2 + (x[21] - 1)**2 + 90*(x[24] - x[23]**2)**2 + (x[23] - 1)**2
        + 10.1*(x[22] - 1)**2 + 10.1*(x[24] - 1)**2 + 19.8*((x[22] - 1)*(x[24] - 1))
        + 100*(x[23] - x[22]**2)**2 + (x[22] - 1)**2 + 90*(x[25] - x[24]**2)**2 + (x[24] - 1)**2
        + 10.1*(x[23] - 1)**2 + 10.1*(x[25] - 1)**2)
    t22 = m.Intermediate(19.8*((x[23] - 1)*(x[25] - 1)) + 100*(x[24] - x[23]**2)**2 + (x[23] - 1)**2 + 90*(x[26] - x[25]**2)**2
        + (x[25] - 1)**2 + 10.1*(x[24] - 1)**2 + 10.1*(x[26] - 1)**2 + 19.8*((x[24] - 1)*(x[26] - 1))
        + 100*(x[25] - x[24]**2)**2 + (x[24] - 1)**2 + 90*(x[27] - x[26]**2)**2 + (x[26] - 1)**2
        + 10.1*(x[25] - 1)**2 + 10.1*(x[27] - 1)**2 + 19.8*((x[25] - 1)*(x[27] - 1))
        + 100*(x[26] - x[25]**2)**2 + (x[25] - 1)**2 + 90*(x[28] - x[27]**2)**2 + (x[27] - 1)**2
        + 10.1*(x[26] - 1)**2 + 10.1*(x[28] - 1)**2 + 19.8*((x[26] - 1)*(x[28] - 1))
        + 100*(x[27] - x[26]**2)**2 + (x[26] - 1)**2 + 90*(x[29] - x[28]**2)**2 + (x[28] - 1)**2
        + 10.1*(x[27] - 1)**2 + 10.1*(x[29] - 1)**2 + 19.8*((x[27] - 1)*(x[29] - 1))
        + 100*(x[28] - x[27]**2)**2 + (x[27] - 1)**2 + 90*(x[30] - x[29]**2)**2 + (x[29] - 1)**2
        + 10.1*(x[28] - 1)**2 + 10.1*(x[30] - 1)**2 + 19.8*((x[28] - 1)*(x[30] - 1))
        + 100*(x[29] - x[28]**2)**2 + (x[28] - 1)**2 + 90*(x[31] - x[30]**2)**2 + (x[30] - 1)**2
        + 10.1*(x[29] - 1)**2 + 10.1*(x[31] - 1)**2 + 19.8*((x[29] - 1)*(x[31] - 1))
        + 100*(x[30] - x[29]**2)**2 + (x[29] - 1)**2 + 90*(x[32] - x[31]**2)**2 + (x[31] - 1)**2
        + 10.1*(x[30] - 1)**2 + 10.1*(x[32] - 1)**2 + 19.8*((x[30] - 1)*(x[32] - 1))
        + 100*(x[31] - x[30]**2)**2 + (x[30] - 1)**2 + 90*(x[33] - x[32]**2)**2 + (x[32] - 1)**2
        + 10.1*(x[31] - 1)**2 + 10.1*(x[33] - 1)**2 + 19.8*((x[31] - 1)*(x[33] - 1))
        + 100*(x[32] - x[31]**2)**2 + (x[31] - 1)**2 + 90*(x[34] - x[33]**2)**2 + (x[33] - 1)**2
        + 10.1*(x[32] - 1)**2 + 10.1*(x[34] - 1)**2 + 19.8*((x[32] - 1)*(x[34] - 1))
        + 100*(x[33] - x[32]**2)**2 + (x[32] - 1)**2 + 90*(x[35] - x[34]**2)**2 + (x[34] - 1)**2
        + 10.1*(x[33] - 1)**2 + 10.1*(x[35] - 1)**2 + 19.8*((x[33] - 1)*(x[35] - 1))
        + 100*(x[34] - x[33]**2)**2 + (x[33] - 1)**2 + 90*(x[36] - x[35]**2)**2 + (x[35] - 1)**2
        + 10.1*(x[34] - 1)**2 + 10.1*(x[36] - 1)**2 + 19.8*((x[34] - 1)*(x[36] - 1))
        + 100*(x[35] - x[34]**2)**2 + (x[34] - 1)**2)
    t23 = m.Intermediate(90*(x[37] - x[36]**2)**2 + (x[36] - 1)**2 + 10.1*(x[35] - 1)**2 + 10.1*(x[37] - 1)**2
        + 19.8*((x[35] - 1)*(x[37] - 1)) + 100*(x[36] - x[35]**2)**2 + (x[35] - 1)**2
        + 90*(x[38] - x[37]**2)**2 + (x[37] - 1)**2 + 10.1*(x[36] - 1)**2 + 10.1*(x[38] - 1)**2
        + 19.8*((x[36] - 1)*(x[38] - 1)) + 100*(x[37] - x[36]**2)**2 + (x[36] - 1)**2
        + 90*(x[39] - x[38]**2)**2 + (x[38] - 1)**2 + 10.1*(x[37] - 1)**2 + 10.1*(x[39] - 1)**2
        + 19.8*((x[37] - 1)*(x[39] - 1)) + 100*(x[38] - x[37]**2)**2 + (x[37] - 1)**2
        + 90*(x[40] - x[39]**2)**2 + (x[39] - 1)**2 + 10.1*(x[38] - 1)**2 + 10.1*(x[40] - 1)**2
        + 19.8*((x[38] - 1)*(x[40] - 1)) + 100*(x[39] - x[38]**2)**2 + (x[38] - 1)**2
        + 90*(x[41] - x[40]**2)**2 + (x[40] - 1)**2 + 10.1*(x[39] - 1)**2 + 10.1*(x[41] - 1)**2
        + 19.8*((x[39] - 1)*(x[41] - 1)) + 100*(x[40] - x[39]**2)**2 + (x[39] - 1)**2
        + 90*(x[42] - x[41]**2)**2 + (x[41] - 1)**2 + 10.1*(x[40] - 1)**2 + 10.1*(x[42] - 1)**2
        + 19.8*((x[40] - 1)*(x[42] - 1)) + 100*(x[41] - x[40]**2)**2 + (x[40] - 1)**2
        + 90*(x[43] - x[42]**2)**2 + (x[42] - 1)**2 + 10.1*(x[41] - 1)**2 + 10.1*(x[43] - 1)**2
        + 19.8*((x[41] - 1)*(x[43] - 1)) + 100*(x[42] - x[41]**2)**2 + (x[41] - 1)**2
        + 90*(x[44] - x[43]**2)**2 + (x[43] - 1)**2 + 10.1*(x[42] - 1)**2 + 10.1*(x[44] - 1)**2
        + 19.8*((x[42] - 1)*(x[44] - 1)) + 100*(x[43] - x[42]**2)**2 + (x[42] - 1)**2
        + 90*(x[45] - x[44]**2)**2 + (x[44] - 1)**2 + 10.1*(x[43] - 1)**2 + 10.1*(x[45] - 1)**2
        + 19.8*((x[43] - 1)*(x[45] - 1)) + 100*(x[44] - x[43]**2)**2 + (x[43] - 1)**2
        + 90*(x[46] - x[45]**2)**2 + (x[45] - 1)**2 + 10.1*(x[44] - 1)**2 + 10.1*(x[46] - 1)**2
        + 19.8*((x[44] - 1)*(x[46] - 1)) + 100*(x[45] - x[44]**2)**2 + (x[44] - 1)**2
        + 90*(x[47] - x[46]**2)**2 + (x[46] - 1)**2 + 10.1*(x[45] - 1)**2 + 10.1*(x[47] - 1)**2
        + 19.8*((x[45] - 1)*(x[47] - 1)) + 100*(x[46] - x[45]**2)**2 + (x[45] - 1)**2
        + 90*(x[48] - x[47]**2)**2 + (x[47] - 1)**2 + 10.1*(x[46] - 1)**2)
    t24 = m.Intermediate(10.1*(x[48] - 1)**2 + 19.8*((x[46] - 1)*(x[48] - 1)) + 100*(x[47] - x[46]**2)**2 + (x[46] - 1)**2
        + 90*(x[49] - x[48]**2)**2 + (x[48] - 1)**2 + 10.1*(x[47] - 1)**2 + 10.1*(x[49] - 1)**2
        + 19.8*((x[47] - 1)*(x[49] - 1)) + 100*(x[48] - x[47]**2)**2 + (x[47] - 1)**2
        + 90*(x[50] - x[49]**2)**2 + (x[49] - 1)**2 + 10.1*(x[48] - 1)**2 + 10.1*(x[50] - 1)**2
        + 19.8*((x[48] - 1)*(x[50] - 1)) + 100*(x[49] - x[48]**2)**2 + (x[48] - 1)**2
        + 90*(x[51] - x[50]**2)**2 + (x[50] - 1)**2 + 10.1*(x[49] - 1)**2 + 10.1*(x[51] - 1)**2
        + 19.8*((x[49] - 1)*(x[51] - 1)) + 100*(x[50] - x[49]**2)**2 + (x[49] - 1)**2
        + 90*(x[52] - x[51]**2)**2 + (x[51] - 1)**2 + 10.1*(x[50] - 1)**2 + 10.1*(x[52] - 1)**2
        + 19.8*((x[50] - 1)*(x[52] - 1)) + 100*(x[51] - x[50]**2)**2 + (x[50] - 1)**2
        + 90*(x[53] - x[52]**2)**2 + (x[52] - 1)**2 + 10.1*(x[51] - 1)**2 + 10.1*(x[53] - 1)**2
        + 19.8*((x[51] - 1)*(x[53] - 1)) + 100*(x[52] - x[51]**2)**2 + (x[51] - 1)**2
        + 90*(x[54] - x[53]**2)**2 + (x[53] - 1)**2 + 10.1*(x[52] - 1)**2 + 10.1*(x[54] - 1)**2
        + 19.8*((x[52] - 1)*(x[54] - 1)) + 100*(x[53] - x[52]**2)**2 + (x[52] - 1)**2
        + 90*(x[55] - x[54]**2)**2 + (x[54] - 1)**2 + 10.1*(x[53] - 1)**2 + 10.1*(x[55] - 1)**2
        + 19.8*((x[53] - 1)*(x[55] - 1)) + 100*(x[54] - x[53]**2)**2 + (x[53] - 1)**2
        + 90*(x[56] - x[55]**2)**2 + (x[55] - 1)**2 + 10.1*(x[54] - 1)**2 + 10.1*(x[56] - 1)**2
        + 19.8*((x[54] - 1)*(x[56] - 1)) + 100*(x[55] - x[54]**2)**2 + (x[54] - 1)**2
        + 90*(x[57] - x[56]**2)**2 + (x[56] - 1)**2 + 10.1*(x[55] - 1)**2 + 10.1*(x[57] - 1)**2
        + 19.8*((x[55] - 1)*(x[57] - 1)) + 100*(x[56] - x[55]**2)**2 + (x[55] - 1)**2
        + 90*(x[58] - x[57]**2)**2 + (x[57] - 1)**2 + 10.1*(x[56] - 1)**2 + 10.1*(x[58] - 1)**2
        + 19.8*((x[56] - 1)*(x[58] - 1)) + 100*(x[57] - x[56]**2)**2 + (x[56] - 1)**2
        + 90*(x[59] - x[58]**2)**2 + (x[58] - 1)**2 + 10.1*(x[57] - 1)**2 + 10.1*(x[59] - 1)**2
        + 19.8*((x[57] - 1)*(x[59] - 1)) + 100*(x[58] - x[57]**2)**2)
    t25 = m.Intermediate((x[57] - 1)**2 + 90*(x[60] - x[59]**2)**2 + (x[59] - 1)**2 + 10.1*(x[58] - 1)**2 + 10.1*(x[60] - 1)**2
        + 19.8*((x[58] - 1)*(x[60] - 1)) + 100*(x[59] - x[58]**2)**2 + (x[58] - 1)**2
        + 90*(x[61] - x[60]**2)**2 + (x[60] - 1)**2 + 10.1*(x[59] - 1)**2 + 10.1*(x[61] - 1)**2
        + 19.8*((x[59] - 1)*(x[61] - 1)) + 100*(x[60] - x[59]**2)**2 + (x[59] - 1)**2
        + 90*(x[62] - x[61]**2)**2 + (x[61] - 1)**2 + 10.1*(x[60] - 1)**2 + 10.1*(x[62] - 1)**2
        + 19.8*((x[60] - 1)*(x[62] - 1)) + 100*(x[61] - x[60]**2)**2 + (x[60] - 1)**2
        + 90*(x[63] - x[62]**2)**2 + (x[62] - 1)**2 + 10.1*(x[61] - 1)**2 + 10.1*(x[63] - 1)**2
        + 19.8*((x[61] - 1)*(x[63] - 1)) + 100*(x[62] - x[61]**2)**2 + (x[61] - 1)**2
        + 90*(x[64] - x[63]**2)**2 + (x[63] - 1)**2 + 10.1*(x[62] - 1)**2 + 10.1*(x[64] - 1)**2
        + 19.8*((x[62] - 1)*(x[64] - 1)) + 100*(x[63] - x[62]**2)**2 + (x[62] - 1)**2
        + 90*(x[65] - x[64]**2)**2 + (x[64] - 1)**2 + 10.1*(x[63] - 1)**2 + 10.1*(x[65] - 1)**2
        + 19.8*((x[63] - 1)*(x[65] - 1)) + 100*(x[64] - x[63]**2)**2 + (x[63] - 1)**2
        + 90*(x[66] - x[65]**2)**2 + (x[65] - 1)**2 + 10.1*(x[64] - 1)**2 + 10.1*(x[66] - 1)**2
        + 19.8*((x[64] - 1)*(x[66] - 1)) + 100*(x[65] - x[64]**2)**2 + (x[64] - 1)**2
        + 90*(x[67] - x[66]**2)**2 + (x[66] - 1)**2 + 10.1*(x[65] - 1)**2 + 10.1*(x[67] - 1)**2
        + 19.8*((x[65] - 1)*(x[67] - 1)) + 100*(x[66] - x[65]**2)**2 + (x[65] - 1)**2
        + 90*(x[68] - x[67]**2)**2 + (x[67] - 1)**2 + 10.1*(x[66] - 1)**2 + 10.1*(x[68] - 1)**2
        + 19.8*((x[66] - 1)*(x[68] - 1)) + 100*(x[67] - x[66]**2)**2 + (x[66] - 1)**2
        + 90*(x[69] - x[68]**2)**2 + (x[68] - 1)**2 + 10.1*(x[67] - 1)**2 + 10.1*(x[69] - 1)**2
        + 19.8*((x[67] - 1)*(x[69] - 1)) + 100*(x[68] - x[67]**2)**2 + (x[67] - 1)**2
        + 90*(x[70] - x[69]**2)**2 + (x[69] - 1)**2 + 10.1*(x[68] - 1)**2 + 10.1*(x[70] - 1)**2
        + 19.8*((x[68] - 1)*(x[70] - 1)) + 100*(x[69] - x[68]**2)**2 + (x[68] - 1)**2
        + 90*(x[71] - x[70]**2)**2 + (x[70] - 1)**2)
    t26 = m.Intermediate(10.1*(x[69] - 1)**2 + 10.1*(x[71] - 1)**2 + 19.8*((x[69] - 1)*(x[71] - 1)) + 100*(x[70] - x[69]**2)**2
        + (x[69] - 1)**2 + 90*(x[72] - x[71]**2)**2 + (x[71] - 1)**2 + 10.1*(x[70] - 1)**2
        + 10.1*(x[72] - 1)**2 + 19.8*((x[70] - 1)*(x[72] - 1)) + 100*(x[71] - x[70]**2)**2
        + (x[70] - 1)**2 + 90*(x[73] - x[72]**2)**2 + (x[72] - 1)**2 + 10.1*(x[71] - 1)**2
        + 10.1*(x[73] - 1)**2 + 19.8*((x[71] - 1)*(x[73] - 1)) + 100*(x[72] - x[71]**2)**2
        + (x[71] - 1)**2 + 90*(x[74] - x[73]**2)**2 + (x[73] - 1)**2 + 10.1*(x[72] - 1)**2
        + 10.1*(x[74] - 1)**2 + 19.8*((x[72] - 1)*(x[74] - 1)) + 100*(x[73] - x[72]**2)**2
        + (x[72] - 1)**2 + 90*(x[75] - x[74]**2)**2 + (x[74] - 1)**2 + 10.1*(x[73] - 1)**2
        + 10.1*(x[75] - 1)**2 + 19.8*((x[73] - 1)*(x[75] - 1)) + 100*(x[74] - x[73]**2)**2
        + (x[73] - 1)**2 + 90*(x[76] - x[75]**2)**2 + (x[75] - 1)**2 + 10.1*(x[74] - 1)**2
        + 10.1*(x[76] - 1)**2 + 19.8*((x[74] - 1)*(x[76] - 1)) + 100*(x[75] - x[74]**2)**2
        + (x[74] - 1)**2 + 90*(x[77] - x[76]**2)**2 + (x[76] - 1)**2 + 10.1*(x[75] - 1)**2
        + 10.1*(x[77] - 1)**2 + 19.8*((x[75] - 1)*(x[77] - 1)) + 100*(x[76] - x[75]**2)**2
        + (x[75] - 1)**2 + 90*(x[78] - x[77]**2)**2 + (x[77] - 1)**2 + 10.1*(x[76] - 1)**2
        + 10.1*(x[78] - 1)**2 + 19.8*((x[76] - 1)*(x[78] - 1)) + 100*(x[77] - x[76]**2)**2
        + (x[76] - 1)**2 + 90*(x[79] - x[78]**2)**2 + (x[78] - 1)**2 + 10.1*(x[77] - 1)**2
        + 10.1*(x[79] - 1)**2 + 19.8*((x[77] - 1)*(x[79] - 1)) + 100*(x[78] - x[77]**2)**2
        + (x[77] - 1)**2 + 90*(x[80] - x[79]**2)**2 + (x[79] - 1)**2 + 10.1*(x[78] - 1)**2
        + 10.1*(x[80] - 1)**2 + 19.8*((x[78] - 1)*(x[80] - 1)) + 100*(x[79] - x[78]**2)**2
        + (x[78] - 1)**2 + 90*(x[81] - x[80]**2)**2 + (x[80] - 1)**2 + 10.1*(x[79] - 1)**2
        + 10.1*(x[81] - 1)**2 + 19.8*((x[79] - 1)*(x[81] - 1)) + 100*(x[80] - x[79]**2)**2
        + (x[79] - 1)**2 + 90*(x[82] - x[81]**2)**2 + (x[81] - 1)**2 + 10.1*(x[80] - 1)**2
        + 10.1*(x[82] - 1)**2 + 19.8*((x[80] - 1)*(x[82] - 1)))
    t27 = m.Intermediate(100*(x[81] - x[80]**2)**2 + (x[80] - 1)**2 + 90*(x[83] - x[82]**2)**2 + (x[82] - 1)**2
        + 10.1*(x[81] - 1)**2 + 10.1*(x[83] - 1)**2 + 19.8*((x[81] - 1)*(x[83] - 1))
        + 100*(x[82] - x[81]**2)**2 + (x[81] - 1)**2 + 90*(x[84] - x[83]**2)**2 + (x[83] - 1)**2
        + 10.1*(x[82] - 1)**2 + 10.1*(x[84] - 1)**2 + 19.8*((x[82] - 1)*(x[84] - 1))
        + 100*(x[83] - x[82]**2)**2 + (x[82] - 1)**2 + 90*(x[85] - x[84]**2)**2 + (x[84] - 1)**2
        + 10.1*(x[83] - 1)**2 + 10.1*(x[85] - 1)**2 + 19.8*((x[83] - 1)*(x[85] - 1))
        + 100*(x[84] - x[83]**2)**2 + (x[83] - 1)**2 + 90*(x[86] - x[85]**2)**2 + (x[85] - 1)**2
        + 10.1*(x[84] - 1)**2 + 10.1*(x[86] - 1)**2 + 19.8*((x[84] - 1)*(x[86] - 1))
        + 100*(x[85] - x[84]**2)**2 + (x[84] - 1)**2 + 90*(x[87] - x[86]**2)**2 + (x[86] - 1)**2
        + 10.1*(x[85] - 1)**2 + 10.1*(x[87] - 1)**2 + 19.8*((x[85] - 1)*(x[87] - 1))
        + 100*(x[86] - x[85]**2)**2 + (x[85] - 1)**2 + 90*(x[88] - x[87]**2)**2 + (x[87] - 1)**2
        + 10.1*(x[86] - 1)**2 + 10.1*(x[88] - 1)**2 + 19.8*((x[86] - 1)*(x[88] - 1))
        + 100*(x[87] - x[86]**2)**2 + (x[86] - 1)**2 + 90*(x[89] - x[88]**2)**2 + (x[88] - 1)**2
        + 10.1*(x[87] - 1)**2 + 10.1*(x[89] - 1)**2 + 19.8*((x[87] - 1)*(x[89] - 1))
        + 100*(x[88] - x[87]**2)**2 + (x[87] - 1)**2 + 90*(x[90] - x[89]**2)**2 + (x[89] - 1)**2
        + 10.1*(x[88] - 1)**2 + 10.1*(x[90] - 1)**2 + 19.8*((x[88] - 1)*(x[90] - 1))
        + 100*(x[89] - x[88]**2)**2 + (x[88] - 1)**2 + 90*(x[91] - x[90]**2)**2 + (x[90] - 1)**2
        + 10.1*(x[89] - 1)**2 + 10.1*(x[91] - 1)**2 + 19.8*((x[89] - 1)*(x[91] - 1))
        + 100*(x[90] - x[89]**2)**2 + (x[89] - 1)**2 + 90*(x[92] - x[91]**2)**2 + (x[91] - 1)**2
        + 10.1*(x[90] - 1)**2 + 10.1*(x[92] - 1)**2 + 19.8*((x[90] - 1)*(x[92] - 1))
        + 100*(x[91] - x[90]**2)**2 + (x[90] - 1)**2 + 90*(x[93] - x[92]**2)**2 + (x[92] - 1)**2
        + 10.1*(x[91] - 1)**2 + 10.1*(x[93] - 1)**2 + 19.8*((x[91] - 1)*(x[93] - 1))
        + 100*(x[92] - x[91]**2)**2 + (x[91] - 1)**2 + 90*(x[94] - x[93]**2)**2)
    t28 = m.Intermediate((x[93] - 1)**2 + 10.1*(x[92] - 1)**2 + 10.1*(x[94] - 1)**2 + 19.8*((x[92] - 1)*(x[94] - 1))
        + 100*(x[93] - x[92]**2)**2 + (x[92] - 1)**2 + 90*(x[95] - x[94]**2)**2 + (x[94] - 1)**2
        + 10.1*(x[93] - 1)**2 + 10.1*(x[95] - 1)**2 + 19.8*((x[93] - 1)*(x[95] - 1))
        + 100*(x[94] - x[93]**2)**2 + (x[93] - 1)**2 + 90*(x[96] - x[95]**2)**2 + (x[95] - 1)**2
        + 10.1*(x[94] - 1)**2 + 10.1*(x[96] - 1)**2 + 19.8*((x[94] - 1)*(x[96] - 1))
        + 100*(x[95] - x[94]**2)**2 + (x[94] - 1)**2 + 90*(x[97] - x[96]**2)**2 + (x[96] - 1)**2
        + 10.1*(x[95] - 1)**2 + 10.1*(x[97] - 1)**2 + 19.8*((x[95] - 1)*(x[97] - 1))
        + 100*(x[96] - x[95]**2)**2 + (x[95] - 1)**2 + 90*(x[98] - x[97]**2)**2 + (x[97] - 1)**2
        + 10.1*(x[96] - 1)**2 + 10.1*(x[98] - 1)**2 + 19.8*((x[96] - 1)*(x[98] - 1))
        + 100*(x[97] - x[96]**2)**2 + (x[96] - 1)**2 + 90*(x[99] - x[98]**2)**2 + (x[98] - 1)**2
        + 10.1*(x[97] - 1)**2 + 10.1*(x[99] - 1)**2 + 19.8*((x[97] - 1)*(x[99] - 1)))
    m.Minimize(t20 + t21 + t22 + t23 + t24 + t25 + t26 + t27 + t28)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
