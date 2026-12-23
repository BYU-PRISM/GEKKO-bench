"""batch

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  107 variables (24 integer), 73 equations, 61 slacks
Model:        46 variables, 73 constraints (12 equalities), 168 linear or quadratic nonzeros
Features:     convexity not established; mixed binary; nonlinear constraints; functions: exp
Reference:    285506.508248, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       batch.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=4.45966, ub=397.747))
    x.append(m.Var(0, lb=3.7495, ub=882.353))
    x.append(m.Var(0, lb=4.49144, ub=833.333))
    x.append(m.Var(0, lb=3.14988, ub=638.298))
    x.append(m.Var(0, lb=3.04452, ub=666.667))
    x.append(m.Var(0, lb=0.729961, ub=2.11626))
    x.append(m.Var(0, lb=0.530628, ub=1.91626))
    x.append(m.Var(0, lb=1.09024, ub=2.47654))
    x.append(m.Var(0, lb=-0.133531, ub=1.25276))
    x.append(m.Var(0, lb=0.0487901, ub=1.43508))
    x += [m.Var(0, lb=0, ub=1.3862943611198906) for _ in range(6)]
    x += [m.Var(0, lb=5.703782474656201, ub=8.006367567650246) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    m.Equation(250000*m.exp(x[5] - x[0]) + 150000*m.exp(x[6] - x[1]) + 180000*m.exp(x[7] - x[2])
        + 160000*m.exp(x[8] - x[3]) + 120000*m.exp(x[9] - x[4]) <= 6000)
    m.Equation(x[16] - x[0] >= 2.066862759472976)
    m.Equation(x[17] - x[0] >= 0.6931471805599453)
    m.Equation(x[18] - x[0] >= 1.6486586255873816)
    m.Equation(x[19] - x[0] >= 1.589235205116581)
    m.Equation(x[20] - x[0] >= 1.8082887711792655)
    m.Equation(x[21] - x[0] >= 1.4350845252893227)
    m.Equation(x[16] - x[1] >= -0.35667494393873245)
    m.Equation(x[17] - x[1] >= -0.2231435513142097)
    m.Equation(x[18] - x[1] >= -0.10536051565782628)
    m.Equation(x[19] - x[1] >= 1.2237754316221157)
    m.Equation(x[20] - x[1] >= 0.7419373447293773)
    m.Equation(x[21] - x[1] >= 0.9162907318741551)
    m.Equation(x[16] - x[2] >= -0.35667494393873245)
    m.Equation(x[17] - x[2] >= 0.9555114450274363)
    m.Equation(x[18] - x[2] >= 0.47000362924573563)
    m.Equation(x[19] - x[2] >= 1.2809338454620642)
    m.Equation(x[20] - x[2] >= 1.1631508098056809)
    m.Equation(x[21] - x[2] >= 1.0647107369924282)
    m.Equation(x[16] - x[3] >= 1.547562508716013)
    m.Equation(x[17] - x[3] >= 0.8329091229351039)
    m.Equation(x[18] - x[3] >= 0.47000362924573563)
    m.Equation(x[19] - x[3] >= 0.9932517730102834)
    m.Equation(x[20] - x[3] >= 0.1823215567939546)
    m.Equation(x[21] - x[3] >= 0.9162907318741551)
    m.Equation(x[16] - x[4] >= 0.1823215567939546)
    m.Equation(x[17] - x[4] >= 1.2809338454620642)
    m.Equation(x[18] - x[4] >= 0.8754687373538999)
    m.Equation(x[19] - x[4] >= 1.5040773967762742)
    m.Equation(x[20] - x[4] >= 0.47000362924573563)
    m.Equation(x[21] - x[4] >= 0.7419373447293773)
    m.Equation(x[5] + x[10] >= 1.8562979903656263)
    m.Equation(x[5] + x[11] >= 1.547562508716013)
    m.Equation(x[5] + x[12] >= 2.1162555148025524)
    m.Equation(x[5] + x[13] >= 1.3609765531356006)
    m.Equation(x[5] + x[14] >= 0.7419373447293773)
    m.Equation(x[5] + x[15] >= 0.1823215567939546)
    m.Equation(x[6] + x[10] >= 1.916922612182061)
    m.Equation(x[6] + x[11] >= 1.8562979903656263)
    m.Equation(x[6] + x[12] >= 1.8718021769015913)
    m.Equation(x[6] + x[13] >= 1.4816045409242156)
    m.Equation(x[6] + x[14] >= 0.8329091229351039)
    m.Equation(x[6] + x[15] >= 1.1631508098056809)
    m.Equation(x[7] + x[10] >= 0)
    m.Equation(x[7] + x[11] >= 1.840549633397487)
    m.Equation(x[7] + x[12] >= 1.6863989535702288)
    m.Equation(x[7] + x[13] >= 2.4765384001174837)
    m.Equation(x[7] + x[14] >= 1.7404661748405046)
    m.Equation(x[7] + x[15] >= 1.824549292051046)
    m.Equation(x[8] + x[10] >= 1.1631508098056809)
    m.Equation(x[8] + x[11] >= 1.0986122886681098)
    m.Equation(x[8] + x[12] >= 1.252762968495368)
    m.Equation(x[8] + x[13] >= 1.1939224684724346)
    m.Equation(x[8] + x[14] >= 1.0296194171811581)
    m.Equation(x[8] + x[15] >= 1.2237754316221157)
    m.Equation(x[9] + x[10] >= 0.7419373447293773)
    m.Equation(x[9] + x[11] >= 0.9162907318741551)
    m.Equation(x[9] + x[12] >= 1.4350845252893227)
    m.Equation(x[9] + x[13] >= 1.2809338454620642)
    m.Equation(x[9] + x[14] >= 1.308332819650179)
    m.Equation(x[9] + x[15] >= 0.7884573603642703)
    m.Equation(0.6931471805599453*x[28] - x[10] + 1.0986122886681098*x[34] + 1.3862943611198906*x[40] == 0)
    m.Equation(0.6931471805599453*x[29] - x[11] + 1.0986122886681098*x[35] + 1.3862943611198906*x[41] == 0)
    m.Equation(0.6931471805599453*x[30] - x[12] + 1.0986122886681098*x[36] + 1.3862943611198906*x[42] == 0)
    m.Equation(0.6931471805599453*x[31] - x[13] + 1.0986122886681098*x[37] + 1.3862943611198906*x[43] == 0)
    m.Equation(0.6931471805599453*x[32] - x[14] + 1.0986122886681098*x[38] + 1.3862943611198906*x[44] == 0)
    m.Equation(0.6931471805599453*x[33] - x[15] + 1.0986122886681098*x[39] + 1.3862943611198906*x[45] == 0)
    m.Equation(x[22] + x[28] + x[34] + x[40] == 1)
    m.Equation(x[23] + x[29] + x[35] + x[41] == 1)
    m.Equation(x[24] + x[30] + x[36] + x[42] == 1)
    m.Equation(x[25] + x[31] + x[37] + x[43] == 1)
    m.Equation(x[26] + x[32] + x[38] + x[44] == 1)
    m.Equation(x[27] + x[33] + x[39] + x[45] == 1)
    m.Minimize(250*m.exp(x[10] + 0.6*x[16]) + 250*m.exp(x[11] + 0.6*x[17]) + 250*m.exp(x[12] + 0.6*x[18])
        + 250*m.exp(x[13] + 0.6*x[19]) + 250*m.exp(x[14] + 0.6*x[20]) + 250*m.exp(x[15] + 0.6*x[21]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
