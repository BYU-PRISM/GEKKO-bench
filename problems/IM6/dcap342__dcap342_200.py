"""dcap342__dcap342_200

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  56 variables (38 integer), 20 equations, 12 slacks
Model:        44 variables, 20 constraints (8 equalities), 121 linear or quadratic nonzeros
Features:     mixed binary
Reference:    2709.91669246, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap342__dcap342_200.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(33)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(1.126768*x[12] - x[0] + 1.378144*x[16] + 1.133425*x[20] + 1.109183*x[24] <= 0)
    m.Equation(1.360938*x[28] - x[0] - x[6] + 1.123844*x[32] + 0.551204*x[36] + 0.660453*x[40] <= 0)
    m.Equation(1.126768*x[13] - x[2] + 1.378144*x[17] + 1.133425*x[21] + 1.109183*x[25] <= 0)
    m.Equation(1.360938*x[29] - x[2] - x[8] + 1.123844*x[33] + 0.551204*x[37] + 0.660453*x[41] <= 0)
    m.Equation(1.126768*x[14] - x[4] + 1.378144*x[18] + 1.133425*x[22] + 1.109183*x[26] <= 0)
    m.Equation(1.360938*x[30] - x[4] - x[10] + 1.123844*x[34] + 0.551204*x[38] + 0.660453*x[42] <= 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 1)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[36] + x[37] + x[38] + x[39] == 1)
    m.Equation(x[24] + x[25] + x[26] + x[27] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] == 1)
    m.Minimize(5.379022*x[0] + 16.252779*x[1] + 5.433128*x[2] + 30.205502*x[3] + 6.020236*x[4] + 32.604247*x[5]
        + 6.283103*x[6] + 23.463178*x[7] + 5.691979*x[8] + 30.073362*x[9] + 6.044977*x[10]
        + 26.753843*x[11] + 8.486296*x[12] + 7.474492*x[13] + 6.200122*x[14] + 715.850374*x[15]
        + 7.009532*x[16] + 6.189404*x[17] + 6.081545*x[18] + 569.895777*x[19] + 7.140006*x[20]
        + 8.717794*x[21] + 7.271597*x[22] + 595.643693*x[23] + 5.243012*x[24] + 6.6304*x[25]
        + 7.280814*x[26] + 682.652205*x[27] + 5.13183*x[28] + 5.154903*x[29] + 5.596154*x[30]
        + 941.536957*x[31] + 8.54347*x[32] + 7.329021*x[33] + 6.962409*x[34] + 636.133743*x[35]
        + 6.859956*x[36] + 9.170533*x[37] + 7.466615*x[38] + 635.34059*x[39] + 6.959472*x[40]
        + 5.782893*x[41] + 5.975004*x[42] + 580.723006*x[43])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
