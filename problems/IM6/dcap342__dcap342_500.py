"""dcap342__dcap342_500

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  56 variables (38 integer), 20 equations, 12 slacks
Model:        44 variables, 20 constraints (8 equalities), 121 linear or quadratic nonzeros
Features:     mixed binary
Reference:    1971.55146527, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap342__dcap342_500.mps.gz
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
    m.Equation(0.859957*x[12] - x[0] + 1.282727*x[16] + 0.788687*x[20] + 1.315625*x[24] <= 0)
    m.Equation(0.64329*x[28] - x[0] - x[6] + 0.801008*x[32] + 0.526751*x[36] + 1.421509*x[40] <= 0)
    m.Equation(0.859957*x[13] - x[2] + 1.282727*x[17] + 0.788687*x[21] + 1.315625*x[25] <= 0)
    m.Equation(0.64329*x[29] - x[2] - x[8] + 0.801008*x[33] + 0.526751*x[37] + 1.421509*x[41] <= 0)
    m.Equation(0.859957*x[14] - x[4] + 1.282727*x[18] + 0.788687*x[22] + 1.315625*x[26] <= 0)
    m.Equation(0.64329*x[30] - x[4] - x[10] + 0.801008*x[34] + 0.526751*x[38] + 1.421509*x[42] <= 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 1)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[36] + x[37] + x[38] + x[39] == 1)
    m.Equation(x[24] + x[25] + x[26] + x[27] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] == 1)
    m.Minimize(9.837229*x[0] + 32.891253*x[1] + 7.277747*x[2] + 42.892095*x[3] + 7.37276*x[4] + 13.856319*x[5]
        + 9.256015*x[6] + 26.641576*x[7] + 9.518978*x[8] + 14.545045*x[9] + 5.093898*x[10]
        + 30.304953*x[11] + 7.961452*x[12] + 6.788234*x[13] + 8.546722*x[14] + 604.621408*x[15]
        + 7.251821*x[16] + 9.861913*x[17] + 8.793938*x[18] + 915.278146*x[19] + 7.664338*x[20]
        + 9.408703*x[21] + 7.159333*x[22] + 689.454214*x[23] + 5.249369*x[24] + 7.478867*x[25]
        + 8.162997*x[26] + 888.564724*x[27] + 8.191859*x[28] + 9.233252*x[29] + 7.546033*x[30]
        + 563.890776*x[31] + 9.211717*x[32] + 8.317101*x[33] + 9.57755*x[34] + 924.5023*x[35]
        + 8.798201*x[36] + 9.767694*x[37] + 7.903163*x[38] + 715.046578*x[39] + 7.968439*x[40]
        + 6.361482*x[41] + 8.573484*x[42] + 594.869813*x[43])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
