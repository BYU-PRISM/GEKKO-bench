"""ex8_3_9

Set:          X2, MINLPLib
Application:  chemical reactor network design
Type:         NLP, minimize
Solver size:  78 variables (0 integer), 45 equations, 0 slacks
Model:        78 variables, 45 constraints (45 equalities), 112 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -0.7630019345, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex8_3_9.nl
Also in:      N5/ex8_3_9
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(10)]
    x += [m.Var(100, lb=0, ub=1000) for _ in range(5)]
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(10)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(30)]
    x.append(m.Var(100, lb=0, ub=1000))
    x += [m.Var(0.2, lb=0, ub=10) for _ in range(2)]
    x += [m.Var(1, lb=0, ub=10000) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=10000) for _ in range(5)]
    x += [m.Var(50, lb=0, ub=1000) for _ in range(5)]
    m.Equation(x[5]*x[0] - 0.45*x[73] - x[20]*x[30] - x[22]*x[35] - x[24]*x[40] - x[26]*x[45] - x[28]*x[50] == 0)
    m.Equation(x[6]*x[0] - 0.55*x[73] - x[21]*x[30] - x[23]*x[35] - x[25]*x[40] - x[27]*x[45] - x[29]*x[50] == 0)
    m.Equation(x[7]*x[1] - 0.45*x[74] - x[20]*x[31] - x[22]*x[36] - x[24]*x[41] - x[26]*x[46] - x[28]*x[51] == 0)
    m.Equation(x[8]*x[1] - 0.55*x[74] - x[21]*x[31] - x[23]*x[36] - x[25]*x[41] - x[27]*x[46] - x[29]*x[51] == 0)
    m.Equation(x[9]*x[2] - 0.45*x[75] - x[20]*x[32] - x[22]*x[37] - x[24]*x[42] - x[26]*x[47] - x[28]*x[52] == 0)
    m.Equation(x[10]*x[2] - 0.55*x[75] - x[21]*x[32] - x[23]*x[37] - x[25]*x[42] - x[27]*x[47] - x[29]*x[52] == 0)
    m.Equation(x[11]*x[3] - 0.45*x[76] - x[20]*x[33] - x[22]*x[38] - x[24]*x[43] - x[26]*x[48] - x[28]*x[53] == 0)
    m.Equation(x[12]*x[3] - 0.55*x[76] - x[21]*x[33] - x[23]*x[38] - x[25]*x[43] - x[27]*x[48] - x[29]*x[53] == 0)
    m.Equation(x[13]*x[4] - 0.45*x[77] - x[20]*x[34] - x[22]*x[39] - x[24]*x[44] - x[26]*x[49] - x[28]*x[54] == 0)
    m.Equation(x[14]*x[4] - 0.55*x[77] - x[21]*x[34] - x[23]*x[39] - x[25]*x[44] - x[27]*x[49] - x[29]*x[54] == 0)
    m.Equation(x[20]*x[15] - x[5]*x[0] + x[63]*x[68] == 0)
    m.Equation(x[21]*x[15] - x[6]*x[0] - x[63]*x[68] == 0)
    m.Equation(x[22]*x[16] - x[7]*x[1] + x[64]*x[69] == 0)
    m.Equation(x[23]*x[16] - x[8]*x[1] - x[64]*x[69] == 0)
    m.Equation(x[24]*x[17] - x[9]*x[2] + x[65]*x[70] == 0)
    m.Equation(x[25]*x[17] - x[10]*x[2] - x[65]*x[70] == 0)
    m.Equation(x[26]*x[18] - x[11]*x[3] + x[66]*x[71] == 0)
    m.Equation(x[27]*x[18] - x[12]*x[3] - x[66]*x[71] == 0)
    m.Equation(x[28]*x[19] - x[13]*x[4] + x[67]*x[72] == 0)
    m.Equation(x[29]*x[19] - x[14]*x[4] - x[67]*x[72] == 0)
    m.Equation(x[68] - x[20]*x[21] == 0)
    m.Equation(x[69] - x[22]*x[23] == 0)
    m.Equation(x[70] - x[24]*x[25] == 0)
    m.Equation(x[71] - x[26]*x[27] == 0)
    m.Equation(x[72] - x[28]*x[29] == 0)
    m.Equation(x[60]*x[61] - x[55]*x[20] - x[56]*x[22] - x[57]*x[24] - x[58]*x[26] - x[59]*x[28] == 0)
    m.Equation(x[60]*x[62] - x[55]*x[21] - x[56]*x[23] - x[57]*x[25] - x[58]*x[27] - x[59]*x[29] == 0)
    m.Equation(-x[73] - x[74] - x[75] - x[76] - x[77] == -100)
    m.Equation(x[0] - x[30] - x[35] - x[40] - x[45] - x[50] - x[73] == 0)
    m.Equation(x[1] - x[31] - x[36] - x[41] - x[46] - x[51] - x[74] == 0)
    m.Equation(x[2] - x[32] - x[37] - x[42] - x[47] - x[52] - x[75] == 0)
    m.Equation(x[3] - x[33] - x[38] - x[43] - x[48] - x[53] - x[76] == 0)
    m.Equation(x[4] - x[34] - x[39] - x[44] - x[49] - x[54] - x[77] == 0)
    m.Equation(x[15] - x[0] == 0)
    m.Equation(x[16] - x[1] == 0)
    m.Equation(x[17] - x[2] == 0)
    m.Equation(x[18] - x[3] == 0)
    m.Equation(x[19] - x[4] == 0)
    m.Equation(x[15] - x[30] - x[31] - x[32] - x[33] - x[34] - x[55] == 0)
    m.Equation(x[16] - x[35] - x[36] - x[37] - x[38] - x[39] - x[56] == 0)
    m.Equation(x[17] - x[40] - x[41] - x[42] - x[43] - x[44] - x[57] == 0)
    m.Equation(x[18] - x[45] - x[46] - x[47] - x[48] - x[49] - x[58] == 0)
    m.Equation(x[19] - x[50] - x[51] - x[52] - x[53] - x[54] - x[59] == 0)
    m.Equation(x[60] - x[55] - x[56] - x[57] - x[58] - x[59] == 0)
    m.Equation(x[63] + x[64] + x[65] + x[66] + x[67] == 100)
    m.Minimize(-x[62])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
