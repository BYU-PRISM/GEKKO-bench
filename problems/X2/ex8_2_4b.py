"""ex8_2_4b

Set:          X2, MINLPLib
Application:  batch process design under uncertainty
Type:         NLP, minimize
Solver size:  142 variables (0 integer), 87 equations, 81 slacks
Model:        61 variables, 87 constraints (6 equalities), 68 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: exp
Reference:    -1197.131899, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex8_2_4b.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(160, lb=160, ub=163.752806164) for _ in range(5)]
    x += [m.Var(160, lb=160, ub=178.461227596) for _ in range(5)]
    x += [m.Var(160, lb=160, ub=200) for _ in range(5)]
    x += [m.Var(160, lb=160, ub=221.538772404) for _ in range(5)]
    x += [m.Var(160, lb=160, ub=236.247193836) for _ in range(5)]
    x.append(m.Var(60, lb=60, ub=63.752806164))
    x.append(m.Var(60, lb=60, ub=78.461227596))
    x.append(m.Var(60, lb=60, ub=100))
    x.append(m.Var(60, lb=60, ub=121.538772404))
    x.append(m.Var(60, lb=60, ub=136.247193836))
    x.append(m.Var(60, lb=60, ub=63.752806164))
    x.append(m.Var(60, lb=60, ub=78.461227596))
    x.append(m.Var(60, lb=60, ub=100))
    x.append(m.Var(60, lb=60, ub=121.538772404))
    x.append(m.Var(60, lb=60, ub=136.247193836))
    x.append(m.Var(60, lb=60, ub=63.752806164))
    x.append(m.Var(60, lb=60, ub=78.461227596))
    x.append(m.Var(60, lb=60, ub=100))
    x.append(m.Var(60, lb=60, ub=121.538772404))
    x.append(m.Var(60, lb=60, ub=136.247193836))
    x.append(m.Var(60, lb=60, ub=63.752806164))
    x.append(m.Var(60, lb=60, ub=78.461227596))
    x.append(m.Var(60, lb=60, ub=100))
    x.append(m.Var(60, lb=60, ub=121.538772404))
    x.append(m.Var(60, lb=60, ub=136.247193836))
    x.append(m.Var(60, lb=60, ub=63.752806164))
    x.append(m.Var(60, lb=60, ub=78.461227596))
    x.append(m.Var(60, lb=60, ub=100))
    x.append(m.Var(60, lb=60, ub=121.538772404))
    x.append(m.Var(60, lb=60, ub=136.247193836))
    x.append(m.Var(4.82831, lb=4.82831, ub=7.1591))
    x.append(m.Var(4.42285, lb=4.42285, ub=6.7071))
    x.append(m.Var(0.00622203373693604, lb=0.00622203373693604, ub=0.0640002391877942))
    x.append(m.Var(0.0155550843423401, lb=0.0155550843423401, ub=0.160000597969486))
    x.append(m.Var(0.00622203373693604, lb=0.00622203373693604, ub=0.0640002391877942))
    x.append(m.Var(0.019555254080048, lb=0.019555254080048, ub=0.191999736805455))
    x += [m.Var(0.00488881352001201, lb=0.00488881352001201, ub=0.0479999342013636) for _ in range(2)]
    x += [m.Var(6.21460809842219, lb=6.21460809842219, ub=8.41183267575841) for _ in range(3)]
    m.Equation(x[0]*x[52] + x[25]*x[55] <= 8)
    m.Equation(x[1]*x[52] + x[26]*x[55] <= 8)
    m.Equation(x[2]*x[52] + x[27]*x[55] <= 8)
    m.Equation(x[3]*x[52] + x[28]*x[55] <= 8)
    m.Equation(x[4]*x[52] + x[29]*x[55] <= 8)
    m.Equation(x[5]*x[52] + x[30]*x[55] <= 8)
    m.Equation(x[6]*x[52] + x[31]*x[55] <= 8)
    m.Equation(x[7]*x[52] + x[32]*x[55] <= 8)
    m.Equation(x[8]*x[52] + x[33]*x[55] <= 8)
    m.Equation(x[9]*x[52] + x[34]*x[55] <= 8)
    m.Equation(x[10]*x[52] + x[35]*x[55] <= 8)
    m.Equation(x[11]*x[52] + x[36]*x[55] <= 8)
    m.Equation(x[12]*x[52] + x[37]*x[55] <= 8)
    m.Equation(x[13]*x[52] + x[38]*x[55] <= 8)
    m.Equation(x[14]*x[52] + x[39]*x[55] <= 8)
    m.Equation(x[15]*x[52] + x[40]*x[55] <= 8)
    m.Equation(x[16]*x[52] + x[41]*x[55] <= 8)
    m.Equation(x[17]*x[52] + x[42]*x[55] <= 8)
    m.Equation(x[18]*x[52] + x[43]*x[55] <= 8)
    m.Equation(x[19]*x[52] + x[44]*x[55] <= 8)
    m.Equation(x[20]*x[52] + x[45]*x[55] <= 8)
    m.Equation(x[21]*x[52] + x[46]*x[55] <= 8)
    m.Equation(x[22]*x[52] + x[47]*x[55] <= 8)
    m.Equation(x[23]*x[52] + x[48]*x[55] <= 8)
    m.Equation(x[24]*x[52] + x[49]*x[55] <= 8)
    m.Equation(x[0]*x[53] + x[25]*x[56] <= 8)
    m.Equation(x[1]*x[53] + x[26]*x[56] <= 8)
    m.Equation(x[2]*x[53] + x[27]*x[56] <= 8)
    m.Equation(x[3]*x[53] + x[28]*x[56] <= 8)
    m.Equation(x[4]*x[53] + x[29]*x[56] <= 8)
    m.Equation(x[5]*x[53] + x[30]*x[56] <= 8)
    m.Equation(x[6]*x[53] + x[31]*x[56] <= 8)
    m.Equation(x[7]*x[53] + x[32]*x[56] <= 8)
    m.Equation(x[8]*x[53] + x[33]*x[56] <= 8)
    m.Equation(x[9]*x[53] + x[34]*x[56] <= 8)
    m.Equation(x[10]*x[53] + x[35]*x[56] <= 8)
    m.Equation(x[11]*x[53] + x[36]*x[56] <= 8)
    m.Equation(x[12]*x[53] + x[37]*x[56] <= 8)
    m.Equation(x[13]*x[53] + x[38]*x[56] <= 8)
    m.Equation(x[14]*x[53] + x[39]*x[56] <= 8)
    m.Equation(x[15]*x[53] + x[40]*x[56] <= 8)
    m.Equation(x[16]*x[53] + x[41]*x[56] <= 8)
    m.Equation(x[17]*x[53] + x[42]*x[56] <= 8)
    m.Equation(x[18]*x[53] + x[43]*x[56] <= 8)
    m.Equation(x[19]*x[53] + x[44]*x[56] <= 8)
    m.Equation(x[20]*x[53] + x[45]*x[56] <= 8)
    m.Equation(x[21]*x[53] + x[46]*x[56] <= 8)
    m.Equation(x[22]*x[53] + x[47]*x[56] <= 8)
    m.Equation(x[23]*x[53] + x[48]*x[56] <= 8)
    m.Equation(x[24]*x[53] + x[49]*x[56] <= 8)
    m.Equation(x[0]*x[54] + x[25]*x[57] <= 8)
    m.Equation(x[1]*x[54] + x[26]*x[57] <= 8)
    m.Equation(x[2]*x[54] + x[27]*x[57] <= 8)
    m.Equation(x[3]*x[54] + x[28]*x[57] <= 8)
    m.Equation(x[4]*x[54] + x[29]*x[57] <= 8)
    m.Equation(x[5]*x[54] + x[30]*x[57] <= 8)
    m.Equation(x[6]*x[54] + x[31]*x[57] <= 8)
    m.Equation(x[7]*x[54] + x[32]*x[57] <= 8)
    m.Equation(x[8]*x[54] + x[33]*x[57] <= 8)
    m.Equation(x[9]*x[54] + x[34]*x[57] <= 8)
    m.Equation(x[10]*x[54] + x[35]*x[57] <= 8)
    m.Equation(x[11]*x[54] + x[36]*x[57] <= 8)
    m.Equation(x[12]*x[54] + x[37]*x[57] <= 8)
    m.Equation(x[13]*x[54] + x[38]*x[57] <= 8)
    m.Equation(x[14]*x[54] + x[39]*x[57] <= 8)
    m.Equation(x[15]*x[54] + x[40]*x[57] <= 8)
    m.Equation(x[16]*x[54] + x[41]*x[57] <= 8)
    m.Equation(x[17]*x[54] + x[42]*x[57] <= 8)
    m.Equation(x[18]*x[54] + x[43]*x[57] <= 8)
    m.Equation(x[19]*x[54] + x[44]*x[57] <= 8)
    m.Equation(x[20]*x[54] + x[45]*x[57] <= 8)
    m.Equation(x[21]*x[54] + x[46]*x[57] <= 8)
    m.Equation(x[22]*x[54] + x[47]*x[57] <= 8)
    m.Equation(x[23]*x[54] + x[48]*x[57] <= 8)
    m.Equation(x[24]*x[54] + x[49]*x[57] <= 8)
    m.Equation(x[52] - m.exp(2.07944154167984 - x[50]) == 0)
    m.Equation(x[53] - m.exp(2.99573227355399 - x[50]) == 0)
    m.Equation(x[54] - m.exp(2.07944154167984 - x[50]) == 0)
    m.Equation(x[55] - m.exp(2.77258872223978 - x[51]) == 0)
    m.Equation(x[56] - m.exp(1.38629436111989 - x[51]) == 0)
    m.Equation(x[57] - m.exp(1.38629436111989 - x[51]) == 0)
    m.Equation(x[58] - x[50] >= 0.693147180559945)
    m.Equation(x[59] - x[50] >= 1.09861228866811)
    m.Equation(x[60] - x[50] >= 1.38629436111989)
    m.Equation(x[58] - x[51] >= 1.38629436111989)
    m.Equation(x[59] - x[51] >= 1.79175946922805)
    m.Equation(x[60] - x[51] >= 1.09861228866811)
    m.Minimize(0.3*(10*m.exp(0.6*x[58]) + 10*m.exp(0.6*x[59]) + 10*m.exp(0.6*x[60])) - 1.54711033913716e-06*x[0]
        - 0.000219040316990534*x[1] - 0.00264813118267794*x[2] - 0.000219040316990534*x[3]
        - 1.54711033913716e-06*x[4] - 0.000219040316990533*x[5] - 0.0310117896917886*x[6]
        - 0.374923157717238*x[7] - 0.0310117896917886*x[8] - 0.000219040316990532*x[9]
        - 0.00264813118267793*x[10] - 0.374923157717237*x[11] - 4.5327075795914*x[12]
        - 0.374923157717237*x[13] - 0.00264813118267791*x[14] - 0.000219040316990532*x[15]
        - 0.0310117896917884*x[16] - 0.374923157717236*x[17] - 0.0310117896917884*x[18]
        - 0.000219040316990531*x[19] - 1.54711033913713e-06*x[20] - 0.000219040316990529*x[21]
        - 0.00264813118267789*x[22] - 0.000219040316990529*x[23] - 1.54711033913712e-06*x[24]
        - 1.9690495225382e-06*x[25] - 0.000278778585260679*x[26] - 0.00337034877795374*x[27]
        - 0.000278778585260679*x[28] - 1.9690495225382e-06*x[29] - 0.000278778585260679*x[30]
        - 0.0394695505168218*x[31] - 0.477174928003758*x[32] - 0.0394695505168218*x[33]
        - 0.000278778585260677*x[34] - 0.00337034877795372*x[35] - 0.477174928003756*x[36]
        - 5.7689005558436*x[37] - 0.477174928003756*x[38] - 0.00337034877795371*x[39]
        - 0.000278778585260677*x[40] - 0.0394695505168216*x[41] - 0.477174928003755*x[42]
        - 0.0394695505168216*x[43] - 0.000278778585260676*x[44] - 1.96904952253816e-06*x[45]
        - 0.000278778585260674*x[46] - 0.00337034877795367*x[47] - 0.000278778585260674*x[48]
        - 1.96904952253816e-06*x[49])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
