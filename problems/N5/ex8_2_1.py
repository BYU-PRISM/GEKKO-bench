"""ex8_2_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  batch process design under uncertainty
Type:         NLP, minimize
Solver size:  196 variables (0 integer), 141 equations, 141 slacks
Model:        55 variables, 141 constraints (0 equalities), 172 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: exp
Reference:    -979.178302197, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       ex8_2_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(55)]
    m.Equation(x[0]*m.exp(2.99573227355399 - x[50]) + x[25]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[1]*m.exp(2.99573227355399 - x[50]) + x[26]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[2]*m.exp(2.99573227355399 - x[50]) + x[27]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[3]*m.exp(2.99573227355399 - x[50]) + x[28]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[4]*m.exp(2.99573227355399 - x[50]) + x[29]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[5]*m.exp(2.99573227355399 - x[50]) + x[30]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[6]*m.exp(2.99573227355399 - x[50]) + x[31]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[7]*m.exp(2.99573227355399 - x[50]) + x[32]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[8]*m.exp(2.99573227355399 - x[50]) + x[33]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[9]*m.exp(2.99573227355399 - x[50]) + x[34]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[10]*m.exp(2.99573227355399 - x[50]) + x[35]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[11]*m.exp(2.99573227355399 - x[50]) + x[36]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[12]*m.exp(2.99573227355399 - x[50]) + x[37]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[13]*m.exp(2.99573227355399 - x[50]) + x[38]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[14]*m.exp(2.99573227355399 - x[50]) + x[39]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[15]*m.exp(2.99573227355399 - x[50]) + x[40]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[16]*m.exp(2.99573227355399 - x[50]) + x[41]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[17]*m.exp(2.99573227355399 - x[50]) + x[42]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[18]*m.exp(2.99573227355399 - x[50]) + x[43]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[19]*m.exp(2.99573227355399 - x[50]) + x[44]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[20]*m.exp(2.99573227355399 - x[50]) + x[45]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[21]*m.exp(2.99573227355399 - x[50]) + x[46]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[22]*m.exp(2.99573227355399 - x[50]) + x[47]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[23]*m.exp(2.99573227355399 - x[50]) + x[48]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[24]*m.exp(2.99573227355399 - x[50]) + x[49]*m.exp(2.77258872223978 - x[51]) <= 8)
    m.Equation(x[52] - x[50] >= 0.693147180559945)
    m.Equation(x[53] - x[50] >= 1.09861228866811)
    m.Equation(x[54] - x[50] >= 1.38629436111989)
    m.Equation(x[52] - x[51] >= 1.38629436111989)
    m.Equation(x[53] - x[51] >= 1.79175946922805)
    m.Equation(x[54] - x[51] >= 1.09861228866811)
    m.Equation(-x[50] <= -4.8283137373023)
    m.Equation(-x[51] <= -4.42284862919414)
    m.Equation(x[50] <= 7.02553831463852)
    m.Equation(x[51] <= 6.62007320653036)
    m.Equation(-x[52] >= -8.41183267575841)
    m.Equation(-x[53] >= -8.41183267575841)
    m.Equation(-x[54] >= -8.41183267575841)
    m.Equation(-x[52] <= -6.21460809842219)
    m.Equation(-x[53] <= -6.21460809842219)
    m.Equation(-x[54] <= -6.21460809842219)
    m.Equation(-x[0] <= -160)
    m.Equation(-x[1] <= -160)
    m.Equation(-x[2] <= -160)
    m.Equation(-x[3] <= -160)
    m.Equation(-x[4] <= -160)
    m.Equation(-x[5] <= -160)
    m.Equation(-x[6] <= -160)
    m.Equation(-x[7] <= -160)
    m.Equation(-x[8] <= -160)
    m.Equation(-x[9] <= -160)
    m.Equation(-x[10] <= -160)
    m.Equation(-x[11] <= -160)
    m.Equation(-x[12] <= -160)
    m.Equation(-x[13] <= -160)
    m.Equation(-x[14] <= -160)
    m.Equation(-x[15] <= -160)
    m.Equation(-x[16] <= -160)
    m.Equation(-x[17] <= -160)
    m.Equation(-x[18] <= -160)
    m.Equation(-x[19] <= -160)
    m.Equation(-x[20] <= -160)
    m.Equation(-x[21] <= -160)
    m.Equation(-x[22] <= -160)
    m.Equation(-x[23] <= -160)
    m.Equation(-x[24] <= -160)
    m.Equation(-x[25] <= -60)
    m.Equation(-x[26] <= -60)
    m.Equation(-x[27] <= -60)
    m.Equation(-x[28] <= -60)
    m.Equation(-x[29] <= -60)
    m.Equation(-x[30] <= -60)
    m.Equation(-x[31] <= -60)
    m.Equation(-x[32] <= -60)
    m.Equation(-x[33] <= -60)
    m.Equation(-x[34] <= -60)
    m.Equation(-x[35] <= -60)
    m.Equation(-x[36] <= -60)
    m.Equation(-x[37] <= -60)
    m.Equation(-x[38] <= -60)
    m.Equation(-x[39] <= -60)
    m.Equation(-x[40] <= -60)
    m.Equation(-x[41] <= -60)
    m.Equation(-x[42] <= -60)
    m.Equation(-x[43] <= -60)
    m.Equation(-x[44] <= -60)
    m.Equation(-x[45] <= -60)
    m.Equation(-x[46] <= -60)
    m.Equation(-x[47] <= -60)
    m.Equation(-x[48] <= -60)
    m.Equation(-x[49] <= -60)
    m.Equation(x[0] <= 163.752806164)
    m.Equation(x[1] <= 163.752806164)
    m.Equation(x[2] <= 163.752806164)
    m.Equation(x[3] <= 163.752806164)
    m.Equation(x[4] <= 163.752806164)
    m.Equation(x[5] <= 178.461227596)
    m.Equation(x[6] <= 178.461227596)
    m.Equation(x[7] <= 178.461227596)
    m.Equation(x[8] <= 178.461227596)
    m.Equation(x[9] <= 178.461227596)
    m.Equation(x[10] <= 200)
    m.Equation(x[11] <= 200)
    m.Equation(x[12] <= 200)
    m.Equation(x[13] <= 200)
    m.Equation(x[14] <= 200)
    m.Equation(x[15] <= 221.538772404)
    m.Equation(x[16] <= 221.538772404)
    m.Equation(x[17] <= 221.538772404)
    m.Equation(x[18] <= 221.538772404)
    m.Equation(x[19] <= 221.538772404)
    m.Equation(x[20] <= 236.247193836)
    m.Equation(x[21] <= 236.247193836)
    m.Equation(x[22] <= 236.247193836)
    m.Equation(x[23] <= 236.247193836)
    m.Equation(x[24] <= 236.247193836)
    m.Equation(x[25] <= 63.752806164)
    m.Equation(x[26] <= 78.461227596)
    m.Equation(x[27] <= 100)
    m.Equation(x[28] <= 121.538772404)
    m.Equation(x[29] <= 136.247193836)
    m.Equation(x[30] <= 63.752806164)
    m.Equation(x[31] <= 78.461227596)
    m.Equation(x[32] <= 100)
    m.Equation(x[33] <= 121.538772404)
    m.Equation(x[34] <= 136.247193836)
    m.Equation(x[35] <= 63.752806164)
    m.Equation(x[36] <= 78.461227596)
    m.Equation(x[37] <= 100)
    m.Equation(x[38] <= 121.538772404)
    m.Equation(x[39] <= 136.247193836)
    m.Equation(x[40] <= 63.752806164)
    m.Equation(x[41] <= 78.461227596)
    m.Equation(x[42] <= 100)
    m.Equation(x[43] <= 121.538772404)
    m.Equation(x[44] <= 136.247193836)
    m.Equation(x[45] <= 63.752806164)
    m.Equation(x[46] <= 78.461227596)
    m.Equation(x[47] <= 100)
    m.Equation(x[48] <= 121.538772404)
    m.Equation(x[49] <= 136.247193836)
    m.Minimize(3*m.exp(0.6*x[52]) - 1.54711033913716e-06*x[0] - 0.000219040316990534*x[1] - 0.00264813118267794*x[2]
        - 0.000219040316990534*x[3] - 1.54711033913716e-06*x[4] - 0.000219040316990533*x[5]
        - 0.0310117896917886*x[6] - 0.374923157717238*x[7] - 0.0310117896917886*x[8]
        - 0.000219040316990532*x[9] - 0.00264813118267793*x[10] - 0.374923157717237*x[11]
        - 4.5327075795914*x[12] - 0.374923157717237*x[13] - 0.00264813118267791*x[14]
        - 0.000219040316990532*x[15] - 0.0310117896917884*x[16] - 0.374923157717236*x[17]
        - 0.0310117896917884*x[18] - 0.000219040316990531*x[19] - 1.54711033913713e-06*x[20]
        - 0.000219040316990529*x[21] - 0.00264813118267789*x[22] - 0.000219040316990529*x[23]
        - 1.54711033913712e-06*x[24] - 1.9690495225382e-06*x[25] - 0.000278778585260679*x[26]
        - 0.00337034877795374*x[27] - 0.000278778585260679*x[28] - 1.9690495225382e-06*x[29]
        - 0.000278778585260679*x[30] - 0.0394695505168218*x[31] - 0.477174928003758*x[32]
        - 0.0394695505168218*x[33] - 0.000278778585260677*x[34] - 0.00337034877795372*x[35]
        - 0.477174928003756*x[36] - 5.7689005558436*x[37] - 0.477174928003756*x[38]
        - 0.00337034877795371*x[39] - 0.000278778585260677*x[40] - 0.0394695505168216*x[41]
        - 0.477174928003755*x[42] - 0.0394695505168216*x[43] - 0.000278778585260676*x[44]
        - 1.96904952253816e-06*x[45] - 0.000278778585260674*x[46] - 0.00337034877795367*x[47]
        - 0.000278778585260674*x[48] - 1.96904952253816e-06*x[49] + 3*m.exp(0.6*x[53])
        + 3*m.exp(0.6*x[54]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
