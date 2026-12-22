"""ex8_6_2

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  Lennard-Jones atomic cluster
Type:         NLP, minimize
Solver size:  24 variables (0 integer), 0 equations, 0 slacks
Model:        24 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp sqrt; fixed variables
Reference:    -31.8886296448, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex8_6_2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Param(0))
    x.append(m.Var(3.43266708, lb=-5, ub=5))
    x.append(m.Var(0.50375356, lb=-5, ub=5))
    x.append(m.Var(-1.98862096, lb=-5, ub=5))
    x.append(m.Var(-2.07787883, lb=-5, ub=5))
    x.append(m.Var(-2.75947133, lb=-5, ub=5))
    x.append(m.Var(-1.50169496, lb=-5, ub=5))
    x.append(m.Var(3.56270347, lb=-5, ub=5))
    x.append(m.Var(-4.32886277, lb=-5, ub=5))
    x.append(m.Var(0.00210668999999974, lb=-5, ub=5))
    x += [m.Param(0) for _ in range(2)]
    x.append(m.Var(4.91133039, lb=-5, ub=5))
    x.append(m.Var(2.62250467, lb=-5, ub=5))
    x.append(m.Var(-3.69307517, lb=-5, ub=5))
    x.append(m.Var(1.39718759, lb=-5, ub=5))
    x.append(m.Var(-3.40482136, lb=-5, ub=5))
    x.append(m.Var(-2.49919467, lb=-5, ub=5))
    x.append(m.Var(1.68928609, lb=-5, ub=5))
    x.append(m.Var(-0.64643619, lb=-5, ub=5))
    x += [m.Param(0) for _ in range(3)]
    x.append(m.Var(-3.49898212, lb=-5, ub=5))
    x.append(m.Var(0.8911365, lb=-5, ub=5))
    x.append(m.Var(3.30892812, lb=-5, ub=5))
    x.append(m.Var(-2.69184262, lb=-5, ub=5))
    x.append(m.Var(1.6573446, lb=-5, ub=5))
    x.append(m.Var(2.75857606, lb=-5, ub=5))
    x.append(m.Var(-1.96341523, lb=-5, ub=5))
    m.Minimize((1 - m.exp(3 - 3*m.sqrt((x[0] - x[1])**2 + (x[10] - x[11])**2 + (x[20] - x[21])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[0] - x[2])**2 + (x[10] - x[12])**2 + (x[20] - x[22])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[0] - x[3])**2 + (x[10] - x[13])**2 + (x[20] - x[23])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[0] - x[4])**2 + (x[10] - x[14])**2 + (x[20] - x[24])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[0] - x[5])**2 + (x[10] - x[15])**2 + (x[20] - x[25])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[0] - x[6])**2 + (x[10] - x[16])**2 + (x[20] - x[26])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[0] - x[7])**2 + (x[10] - x[17])**2 + (x[20] - x[27])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[0] - x[8])**2 + (x[10] - x[18])**2 + (x[20] - x[28])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[0] - x[9])**2 + (x[10] - x[19])**2 + (x[20] - x[29])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[1] - x[2])**2 + (x[11] - x[12])**2 + (x[21] - x[22])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[1] - x[3])**2 + (x[11] - x[13])**2 + (x[21] - x[23])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[1] - x[4])**2 + (x[11] - x[14])**2 + (x[21] - x[24])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[1] - x[5])**2 + (x[11] - x[15])**2 + (x[21] - x[25])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[1] - x[6])**2 + (x[11] - x[16])**2 + (x[21] - x[26])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[1] - x[7])**2 + (x[11] - x[17])**2 + (x[21] - x[27])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[1] - x[8])**2 + (x[11] - x[18])**2 + (x[21] - x[28])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[1] - x[9])**2 + (x[11] - x[19])**2 + (x[21] - x[29])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[2] - x[3])**2 + (x[12] - x[13])**2 + (x[22] - x[23])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[2] - x[4])**2 + (x[12] - x[14])**2 + (x[22] - x[24])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[2] - x[5])**2 + (x[12] - x[15])**2 + (x[22] - x[25])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[2] - x[6])**2 + (x[12] - x[16])**2 + (x[22] - x[26])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[2] - x[7])**2 + (x[12] - x[17])**2 + (x[22] - x[27])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[2] - x[8])**2 + (x[12] - x[18])**2 + (x[22] - x[28])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[2] - x[9])**2 + (x[12] - x[19])**2 + (x[22] - x[29])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[3] - x[4])**2 + (x[13] - x[14])**2 + (x[23] - x[24])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[3] - x[5])**2 + (x[13] - x[15])**2 + (x[23] - x[25])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[3] - x[6])**2 + (x[13] - x[16])**2 + (x[23] - x[26])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[3] - x[7])**2 + (x[13] - x[17])**2 + (x[23] - x[27])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[3] - x[8])**2 + (x[13] - x[18])**2 + (x[23] - x[28])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[3] - x[9])**2 + (x[13] - x[19])**2 + (x[23] - x[29])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[4] - x[5])**2 + (x[14] - x[15])**2 + (x[24] - x[25])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[4] - x[6])**2 + (x[14] - x[16])**2 + (x[24] - x[26])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[4] - x[7])**2 + (x[14] - x[17])**2 + (x[24] - x[27])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[4] - x[8])**2 + (x[14] - x[18])**2 + (x[24] - x[28])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[4] - x[9])**2 + (x[14] - x[19])**2 + (x[24] - x[29])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[5] - x[6])**2 + (x[15] - x[16])**2 + (x[25] - x[26])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[5] - x[7])**2 + (x[15] - x[17])**2 + (x[25] - x[27])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[5] - x[8])**2 + (x[15] - x[18])**2 + (x[25] - x[28])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[5] - x[9])**2 + (x[15] - x[19])**2 + (x[25] - x[29])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[6] - x[7])**2 + (x[16] - x[17])**2 + (x[26] - x[27])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[6] - x[8])**2 + (x[16] - x[18])**2 + (x[26] - x[28])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[6] - x[9])**2 + (x[16] - x[19])**2 + (x[26] - x[29])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[7] - x[8])**2 + (x[17] - x[18])**2 + (x[27] - x[28])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[7] - x[9])**2 + (x[17] - x[19])**2 + (x[27] - x[29])**2)))**2
        + (1 - m.exp(3 - 3*m.sqrt((x[8] - x[9])**2 + (x[18] - x[19])**2 + (x[28] - x[29])**2)))**2 - 45)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
