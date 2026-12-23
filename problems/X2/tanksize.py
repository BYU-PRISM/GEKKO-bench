"""tanksize

Set:          X2, MINLPLib
Application:  Tank Size Design
Type:         MINLP, minimize
Solver size:  93 variables (5 integer), 74 equations, 51 slacks
Model:        42 variables, 74 constraints (23 equalities), 229 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: sqrt; fixed
              variables
Reference:    1.268643754, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       tanksize.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(643, lb=643, ub=4018.36))
    x.append(m.Var(536, lb=536, ub=3348.63))
    x.append(m.Var(214, lb=214, ub=1339.45))
    x += [m.Var(0, lb=0) for _ in range(11)]
    x.append(m.Var(0))
    x.append(m.Param(1))
    x.append(m.Param(0))
    x.append(m.Var(0.550375356, lb=0, ub=1, integer=integer))
    x.append(m.Param(0))
    x.append(m.Var(0.292212117, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.224052867, lb=0, ub=1, integer=integer))
    x.append(m.Param(0))
    x.append(m.Var(0.856270347, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.067113723, lb=0, ub=1, integer=integer))
    x += [m.Var(0, lb=0) for _ in range(9)]
    x.append(m.Param(643))
    x += [m.Var(643, lb=643, ub=4018.36) for _ in range(2)]
    x += [m.Var(536, lb=536, ub=3348.63) for _ in range(3)]
    x += [m.Var(214, lb=214, ub=1339.45) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    m.Equation(x[27] - 50*(x[0]*x[18]) <= 0)
    m.Equation(x[28] - 50*(x[1]*x[19]) <= 0)
    m.Equation(x[29] - 50*(x[2]*x[20]) <= 0)
    m.Equation(x[30] - 50*(x[0]*x[21]) <= 0)
    m.Equation(x[31] - 50*(x[1]*x[22]) <= 0)
    m.Equation(x[32] - 50*(x[2]*x[23]) <= 0)
    m.Equation(x[33] - 50*(x[0]*x[24]) <= 0)
    m.Equation(x[34] - 50*(x[1]*x[25]) <= 0)
    m.Equation(x[35] - 50*(x[2]*x[26]) <= 0)
    m.Equation(x[27] - 15*(x[0]*x[18]) >= 0)
    m.Equation(x[28] - 15*(x[1]*x[19]) >= 0)
    m.Equation(x[29] - 15*(x[2]*x[20]) >= 0)
    m.Equation(x[30] - 15*(x[0]*x[21]) >= 0)
    m.Equation(x[31] - 15*(x[1]*x[22]) >= 0)
    m.Equation(x[32] - 15*(x[2]*x[23]) >= 0)
    m.Equation(x[33] - 7*(x[0]*x[24]) >= 0)
    m.Equation(x[34] - 7*(x[1]*x[25]) >= 0)
    m.Equation(x[35] - 7*(x[2]*x[26]) >= 0)
    m.Equation(x[15] - 0.3271*(m.sqrt(x[3]) + m.sqrt(x[4]) + m.sqrt(x[5])) == 0)
    m.Equation(x[46] - 0.0515901369863014*(x[6]*(x[0] + 0.4*x[18] + 0.2*x[21] + 0.1*x[24]))
        - 0.0515901369863014*(x[7]*(x[1] + 0.4*x[19] + 0.2*x[22] + 0.1*x[25]))
        - 0.0515901369863014*(x[8]*(x[2] + 0.4*x[20] + 0.2*x[23] + 0.1*x[26]))
        - 0.0528586301369863*(x[9]*(x[0] + 0.4*x[18] + 0.2*x[21] + 0.1*x[24]))
        - 0.0528586301369863*(x[10]*(x[1] + 0.4*x[19] + 0.2*x[22] + 0.1*x[25]))
        - 0.0528586301369863*(x[11]*(x[2] + 0.4*x[20] + 0.2*x[23] + 0.1*x[26]))
        - 0.0541268493150685*(x[12]*(x[0] + 0.4*x[18] + 0.2*x[21] + 0.1*x[24]))
        - 0.0541268493150685*(x[13]*(x[1] + 0.4*x[19] + 0.2*x[22] + 0.1*x[25]))
        - 0.0541268493150685*(x[14]*(x[2] + 0.4*x[20] + 0.2*x[23] + 0.1*x[26])) == 0)
    m.Equation((24.8739726027397*x[17] - x[15])*x[16] - x[45] - x[46] == 0)
    m.Equation(x[0] + x[1] + x[2] - x[16] + 0.4*x[18] + 0.4*x[19] + 0.4*x[20] + 0.2*x[21] + 0.2*x[22] + 0.2*x[23]
        + 0.1*x[24] + 0.1*x[25] + 0.1*x[26] == 0)
    m.Equation(x[18] + x[21] + x[24] <= 1)
    m.Equation(x[19] + x[22] + x[25] <= 1)
    m.Equation(x[20] + x[23] + x[26] <= 1)
    m.Equation(11.4794520547945*x[0] + 4.59178082191781*x[18] + 2.2958904109589*x[21] + 1.14794520547945*x[24] - x[27]
        - x[36] + x[37] == 0)
    m.Equation(11.4794520547945*x[1] + 4.59178082191781*x[19] + 2.2958904109589*x[22] + 1.14794520547945*x[25] - x[28]
        - x[37] + x[38] == 0)
    m.Equation(11.4794520547945*x[2] + 4.59178082191781*x[20] + 2.2958904109589*x[23] + 1.14794520547945*x[26] - x[29]
        + x[36] - x[38] == 0)
    m.Equation(9.56712328767123*x[0] + 3.82684931506849*x[18] + 1.91342465753425*x[21] + 0.956712328767123*x[24]
        - x[30] - x[39] + x[40] == 0)
    m.Equation(9.56712328767123*x[1] + 3.82684931506849*x[19] + 1.91342465753425*x[22] + 0.956712328767123*x[25]
        - x[31] - x[40] + x[41] == 0)
    m.Equation(9.56712328767123*x[2] + 3.82684931506849*x[20] + 1.91342465753425*x[23] + 0.956712328767123*x[26]
        - x[32] + x[39] - x[41] == 0)
    m.Equation(3.82739726027397*x[0] + 1.53095890410959*x[18] + 0.765479452054795*x[21] + 0.382739726027397*x[24]
        - x[33] - x[42] + x[43] == 0)
    m.Equation(3.82739726027397*x[1] + 1.53095890410959*x[19] + 0.765479452054795*x[22] + 0.382739726027397*x[25]
        - x[34] - x[43] + x[44] == 0)
    m.Equation(3.82739726027397*x[2] + 1.53095890410959*x[20] + 0.765479452054795*x[23] + 0.382739726027397*x[26]
        - x[35] + x[42] - x[44] == 0)
    m.Equation(x[36] - x[3] <= 0)
    m.Equation(x[37] - x[3] <= 0)
    m.Equation(x[38] - x[3] <= 0)
    m.Equation(x[39] - x[4] <= 0)
    m.Equation(x[40] - x[4] <= 0)
    m.Equation(x[41] - x[4] <= 0)
    m.Equation(x[42] - x[5] <= 0)
    m.Equation(x[43] - x[5] <= 0)
    m.Equation(x[44] - x[5] <= 0)
    m.Equation(x[0] - 40*x[18] - 40*x[21] - 40*x[24] <= 0)
    m.Equation(x[1] - 40*x[19] - 40*x[22] - 40*x[25] <= 0)
    m.Equation(x[2] - 40*x[20] - 40*x[23] - 40*x[26] <= 0)
    m.Equation(x[0] - x[18] - x[21] - x[24] >= 0)
    m.Equation(x[1] - x[19] - x[22] - x[25] >= 0)
    m.Equation(x[2] - x[20] - x[23] - x[26] >= 0)
    m.Equation(x[45] - 10*x[18] - 10*x[19] - 10*x[20] - 20*x[21] - 20*x[22] - 20*x[23] - 30*x[24] - 30*x[25]
        - 30*x[26] == 0)
    m.Equation(x[6] - 0.5*x[36] - 0.5*x[37] == -643)
    m.Equation(x[7] - 0.5*x[37] - 0.5*x[38] == -643)
    m.Equation(x[8] - 0.5*x[36] - 0.5*x[38] == -643)
    m.Equation(x[9] - 0.5*x[39] - 0.5*x[40] == -536)
    m.Equation(x[10] - 0.5*x[40] - 0.5*x[41] == -536)
    m.Equation(x[11] - 0.5*x[39] - 0.5*x[41] == -536)
    m.Equation(x[12] - 0.5*x[42] - 0.5*x[43] == -214)
    m.Equation(x[13] - 0.5*x[43] - 0.5*x[44] == -214)
    m.Equation(x[14] - 0.5*x[42] - 0.5*x[44] == -214)
    m.Equation(40*x[18] - x[0] + 40*x[21] + 40*x[24] >= 0)
    m.Equation(40*x[19] - x[1] + 40*x[22] + 40*x[25] >= 0)
    m.Equation(40*x[20] - x[2] + 40*x[23] + 40*x[26] >= 0)
    m.Equation(-x[18] - x[19] >= -1)
    m.Equation(-x[19] - x[20] >= -1)
    m.Equation(-x[20] >= -1)
    m.Equation(-x[21] - x[22] >= -1)
    m.Equation(-x[22] - x[23] >= -1)
    m.Equation(-x[23] >= -1)
    m.Equation(-x[24] - x[25] >= -1)
    m.Equation(-x[25] - x[26] >= -1)
    m.Equation(-x[26] >= -1)
    m.Equation(x[18] - x[19] + x[21] - x[22] + x[24] - x[25] >= 0)
    m.Equation(x[19] - x[20] + x[22] - x[23] + x[25] - x[26] >= 0)
    m.Equation(x[20] + x[23] + x[26] >= 0)
    m.Minimize(x[17])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
