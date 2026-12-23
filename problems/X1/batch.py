"""batch

Set:          X1, SHOT test sets
Application:  Batch processing
Type:         MINLP, minimize
Solver size:  107 variables (24 integer), 73 equations, 61 slacks
Model:        46 variables, 73 constraints (12 equalities), 168 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: exp
Reference:    285506.508248, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       batch.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(4.45966, lb=4.45966, ub=397.747))
    x.append(m.Var(3.7495, lb=3.7495, ub=882.353))
    x.append(m.Var(4.49144, lb=4.49144, ub=833.333))
    x.append(m.Var(3.14988, lb=3.14988, ub=638.298))
    x.append(m.Var(3.04452, lb=3.04452, ub=666.667))
    x.append(m.Var(0.729961, lb=0.729961, ub=2.11626))
    x.append(m.Var(0.530628, lb=0.530628, ub=1.91626))
    x.append(m.Var(1.09024, lb=1.09024, ub=2.47654))
    x.append(m.Var(0, lb=-0.133531, ub=1.25276))
    x.append(m.Var(0.0487901, lb=0.0487901, ub=1.43508))
    x += [m.Var(0, lb=0, ub=1.38629436111989) for _ in range(6)]
    x += [m.Var(5.7037824746562, lb=5.7037824746562, ub=8.00636756765025) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    m.Equation(250000*m.exp(x[5] - x[0]) + 150000*m.exp(x[6] - x[1]) + 180000*m.exp(x[7] - x[2])
        + 160000*m.exp(x[8] - x[3]) + 120000*m.exp(x[9] - x[4]) <= 6000)
    m.Equation(x[16] - x[0] >= 2.06686275947298)
    m.Equation(x[17] - x[0] >= 0.693147180559945)
    m.Equation(x[18] - x[0] >= 1.64865862558738)
    m.Equation(x[19] - x[0] >= 1.58923520511658)
    m.Equation(x[20] - x[0] >= 1.80828877117927)
    m.Equation(x[21] - x[0] >= 1.43508452528932)
    m.Equation(x[16] - x[1] >= -0.356674943938732)
    m.Equation(x[17] - x[1] >= -0.22314355131421)
    m.Equation(x[18] - x[1] >= -0.105360515657826)
    m.Equation(x[19] - x[1] >= 1.22377543162212)
    m.Equation(x[20] - x[1] >= 0.741937344729377)
    m.Equation(x[21] - x[1] >= 0.916290731874155)
    m.Equation(x[16] - x[2] >= -0.356674943938732)
    m.Equation(x[17] - x[2] >= 0.955511445027436)
    m.Equation(x[18] - x[2] >= 0.470003629245736)
    m.Equation(x[19] - x[2] >= 1.28093384546206)
    m.Equation(x[20] - x[2] >= 1.16315080980568)
    m.Equation(x[21] - x[2] >= 1.06471073699243)
    m.Equation(x[16] - x[3] >= 1.54756250871601)
    m.Equation(x[17] - x[3] >= 0.832909122935104)
    m.Equation(x[18] - x[3] >= 0.470003629245736)
    m.Equation(x[19] - x[3] >= 0.993251773010283)
    m.Equation(x[20] - x[3] >= 0.182321556793955)
    m.Equation(x[21] - x[3] >= 0.916290731874155)
    m.Equation(x[16] - x[4] >= 0.182321556793955)
    m.Equation(x[17] - x[4] >= 1.28093384546206)
    m.Equation(x[18] - x[4] >= 0.8754687373539)
    m.Equation(x[19] - x[4] >= 1.50407739677627)
    m.Equation(x[20] - x[4] >= 0.470003629245736)
    m.Equation(x[21] - x[4] >= 0.741937344729377)
    m.Equation(x[10] + x[5] >= 1.85629799036563)
    m.Equation(x[11] + x[5] >= 1.54756250871601)
    m.Equation(x[12] + x[5] >= 2.11625551480255)
    m.Equation(x[13] + x[5] >= 1.3609765531356)
    m.Equation(x[14] + x[5] >= 0.741937344729377)
    m.Equation(x[15] + x[5] >= 0.182321556793955)
    m.Equation(x[10] + x[6] >= 1.91692261218206)
    m.Equation(x[11] + x[6] >= 1.85629799036563)
    m.Equation(x[12] + x[6] >= 1.87180217690159)
    m.Equation(x[13] + x[6] >= 1.48160454092422)
    m.Equation(x[14] + x[6] >= 0.832909122935104)
    m.Equation(x[15] + x[6] >= 1.16315080980568)
    m.Equation(x[10] + x[7] >= 0)
    m.Equation(x[11] + x[7] >= 1.84054963339749)
    m.Equation(x[12] + x[7] >= 1.68639895357023)
    m.Equation(x[13] + x[7] >= 2.47653840011748)
    m.Equation(x[14] + x[7] >= 1.7404661748405)
    m.Equation(x[15] + x[7] >= 1.82454929205105)
    m.Equation(x[10] + x[8] >= 1.16315080980568)
    m.Equation(x[11] + x[8] >= 1.09861228866811)
    m.Equation(x[12] + x[8] >= 1.25276296849537)
    m.Equation(x[13] + x[8] >= 1.19392246847243)
    m.Equation(x[14] + x[8] >= 1.02961941718116)
    m.Equation(x[15] + x[8] >= 1.22377543162212)
    m.Equation(x[10] + x[9] >= 0.741937344729377)
    m.Equation(x[11] + x[9] >= 0.916290731874155)
    m.Equation(x[12] + x[9] >= 1.43508452528932)
    m.Equation(x[13] + x[9] >= 1.28093384546206)
    m.Equation(x[14] + x[9] >= 1.30833281965018)
    m.Equation(x[15] + x[9] >= 0.78845736036427)
    m.Equation(x[10] - 0.693147180559945*x[28] - 1.09861228866811*x[34] - 1.38629436111989*x[40] == 0)
    m.Equation(x[11] - 0.693147180559945*x[29] - 1.09861228866811*x[35] - 1.38629436111989*x[41] == 0)
    m.Equation(x[12] - 0.693147180559945*x[30] - 1.09861228866811*x[36] - 1.38629436111989*x[42] == 0)
    m.Equation(x[13] - 0.693147180559945*x[31] - 1.09861228866811*x[37] - 1.38629436111989*x[43] == 0)
    m.Equation(x[14] - 0.693147180559945*x[32] - 1.09861228866811*x[38] - 1.38629436111989*x[44] == 0)
    m.Equation(x[15] - 0.693147180559945*x[33] - 1.09861228866811*x[39] - 1.38629436111989*x[45] == 0)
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
