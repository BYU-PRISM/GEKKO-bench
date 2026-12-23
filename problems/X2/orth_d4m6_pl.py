"""orth_d4m6_pl

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  86 variables (0 integer), 86 equations, 44 slacks
Model:        42 variables, 86 constraints (42 equalities), 115 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints
Reference:    0.6495190528, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       orth_d4m6_pl.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(26)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(13)]
    x.append(m.Var(0, lb=0, ub=1))
    m.Equation(x[3] - x[0]*x[1]*x[2] == 0)
    m.Equation(x[5] - x[0]*x[1]*x[4] == 0)
    m.Equation(x[7] - x[0]*x[1]*x[6] == 0)
    m.Equation(x[9] - x[0]*x[1]*x[8] == 0)
    m.Equation(x[10] - x[0]*x[2]*x[4] == 0)
    m.Equation(x[11] - x[0]*x[2]*x[6] == 0)
    m.Equation(x[12] - x[0]*x[2]*x[8] == 0)
    m.Equation(x[13] - x[0]*x[4]*x[6] == 0)
    m.Equation(x[14] - x[0]*x[4]*x[8] == 0)
    m.Equation(x[15] - x[0]*x[6]*x[8] == 0)
    m.Equation(x[16] - x[1]*x[2]*x[4] == 0)
    m.Equation(x[17] - x[1]*x[2]*x[6] == 0)
    m.Equation(x[18] - x[1]*x[2]*x[8] == 0)
    m.Equation(x[19] - x[1]*x[4]*x[6] == 0)
    m.Equation(x[20] - x[1]*x[4]*x[8] == 0)
    m.Equation(x[21] - x[1]*x[6]*x[8] == 0)
    m.Equation(x[22] - x[2]*x[4]*x[6] == 0)
    m.Equation(x[23] - x[2]*x[4]*x[8] == 0)
    m.Equation(x[24] - x[2]*x[6]*x[8] == 0)
    m.Equation(x[25] - x[4]*x[6]*x[8] == 0)
    m.Equation(x[26]**2*x[16] + x[28]**2*x[17] + x[29]**2*x[18] + x[30]**2*x[19] + x[31]**2*x[20] + x[32]**2*x[21]
        + x[33]**2*x[22] + x[34]**2*x[23] + x[35]**2*x[24] + x[36]**2*x[25] == 1)
    m.Equation(x[26]**2*x[10] + x[28]**2*x[11] + x[29]**2*x[12] + x[30]**2*x[13] + x[31]**2*x[14] + x[32]**2*x[15]
        + x[37]**2*x[22] + x[38]**2*x[23] + x[39]**2*x[24] + x[40]**2*x[25] == 1)
    m.Equation(x[26]**2*x[5] + x[28]**2*x[7] + x[29]**2*x[9] + x[33]**2*x[13] + x[34]**2*x[14] + x[35]**2*x[15]
        + x[37]**2*x[19] + x[38]**2*x[20] + x[39]**2*x[21] + x[27]**2*x[25] == 1)
    m.Equation(x[26]**2*x[3] + x[30]**2*x[7] + x[31]**2*x[9] + x[33]**2*x[11] + x[34]**2*x[12] + x[36]**2*x[15]
        + x[37]**2*x[17] + x[38]**2*x[18] + x[40]**2*x[21] + x[27]**2*x[24] == 1)
    m.Equation(x[28]**2*x[3] + x[30]**2*x[5] + x[32]**2*x[9] + x[33]**2*x[10] + x[35]**2*x[12] + x[36]**2*x[14]
        + x[37]**2*x[16] + x[39]**2*x[18] + x[40]**2*x[20] + x[27]**2*x[23] == 1)
    m.Equation(x[29]**2*x[3] + x[31]**2*x[5] + x[32]**2*x[7] + x[34]**2*x[10] + x[35]**2*x[11] + x[36]**2*x[13]
        + x[38]**2*x[16] + x[39]**2*x[17] + x[40]**2*x[19] + x[27]**2*x[22] == 1)
    m.Equation(x[26]*x[32] - x[28]*x[31] + x[29]*x[30] == 0)
    m.Equation(x[26]*x[35] - x[28]*x[34] + x[29]*x[33] == 0)
    m.Equation(x[26]*x[39] - x[28]*x[38] + x[29]*x[37] == 0)
    m.Equation(x[26]*x[36] - x[30]*x[34] + x[31]*x[33] == 0)
    m.Equation(x[26]*x[40] - x[30]*x[38] + x[31]*x[37] == 0)
    m.Equation(x[26]*x[27] - x[33]*x[38] + x[34]*x[37] == 0)
    m.Equation(x[28]*x[36] - x[30]*x[35] + x[32]*x[33] == 0)
    m.Equation(x[28]*x[40] - x[30]*x[39] + x[32]*x[37] == 0)
    m.Equation(x[27]*x[28] - x[33]*x[39] + x[35]*x[37] == 0)
    m.Equation(x[29]*x[36] - x[31]*x[35] + x[32]*x[34] == 0)
    m.Equation(x[29]*x[40] - x[31]*x[39] + x[32]*x[38] == 0)
    m.Equation(x[27]*x[29] - x[34]*x[39] + x[35]*x[38] == 0)
    m.Equation(x[27]*x[30] - x[33]*x[40] + x[36]*x[37] == 0)
    m.Equation(x[27]*x[31] - x[34]*x[40] + x[36]*x[38] == 0)
    m.Equation(x[27]*x[32] - x[35]*x[40] + x[36]*x[39] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[4] + x[6] + x[8] == 4)
    m.Equation(x[26] - x[27] <= 0)
    m.Equation(x[28] - x[27] <= 0)
    m.Equation(x[29] - x[27] <= 0)
    m.Equation(x[30] - x[27] <= 0)
    m.Equation(x[31] - x[27] <= 0)
    m.Equation(x[32] - x[27] <= 0)
    m.Equation(x[33] - x[27] <= 0)
    m.Equation(x[34] - x[27] <= 0)
    m.Equation(x[35] - x[27] <= 0)
    m.Equation(x[36] - x[27] <= 0)
    m.Equation(x[37] - x[27] <= 0)
    m.Equation(x[38] - x[27] <= 0)
    m.Equation(x[39] - x[27] <= 0)
    m.Equation(x[40] - x[27] <= 0)
    m.Equation(-x[26] - x[41] <= 0)
    m.Equation(x[26] - x[41] <= 0)
    m.Equation(-x[28] - x[41] <= 0)
    m.Equation(x[28] - x[41] <= 0)
    m.Equation(-x[29] - x[41] <= 0)
    m.Equation(x[29] - x[41] <= 0)
    m.Equation(-x[30] - x[41] <= 0)
    m.Equation(x[30] - x[41] <= 0)
    m.Equation(-x[31] - x[41] <= 0)
    m.Equation(x[31] - x[41] <= 0)
    m.Equation(-x[32] - x[41] <= 0)
    m.Equation(x[32] - x[41] <= 0)
    m.Equation(-x[33] - x[41] <= 0)
    m.Equation(x[33] - x[41] <= 0)
    m.Equation(-x[34] - x[41] <= 0)
    m.Equation(x[34] - x[41] <= 0)
    m.Equation(-x[35] - x[41] <= 0)
    m.Equation(x[35] - x[41] <= 0)
    m.Equation(-x[36] - x[41] <= 0)
    m.Equation(x[36] - x[41] <= 0)
    m.Equation(-x[37] - x[41] <= 0)
    m.Equation(x[37] - x[41] <= 0)
    m.Equation(-x[38] - x[41] <= 0)
    m.Equation(x[38] - x[41] <= 0)
    m.Equation(-x[39] - x[41] <= 0)
    m.Equation(x[39] - x[41] <= 0)
    m.Equation(-x[40] - x[41] <= 0)
    m.Equation(x[40] - x[41] <= 0)
    m.Equation(-x[27] - x[41] <= 0)
    m.Equation(x[27] - x[41] <= 0)
    m.Minimize(x[41])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
