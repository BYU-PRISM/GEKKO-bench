"""dcap332__dcap332_300

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  48 variables (30 integer), 18 equations, 12 slacks
Model:        36 variables, 18 constraints (6 equalities), 99 linear or quadratic nonzeros
Features:     mixed binary
Reference:    875.843949928, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap332__dcap332_300.mps.gz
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(25)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(1.483179*x[12] - x[0] + 0.760938*x[16] + 0.898459*x[20] <= 0)
    m.Equation(0.941311*x[24] - x[0] - x[6] + 1.261263*x[28] + 1.41246*x[32] <= 0)
    m.Equation(1.483179*x[13] - x[2] + 0.760938*x[17] + 0.898459*x[21] <= 0)
    m.Equation(0.941311*x[25] - x[2] - x[8] + 1.261263*x[29] + 1.41246*x[33] <= 0)
    m.Equation(1.483179*x[14] - x[4] + 0.760938*x[18] + 0.898459*x[22] <= 0)
    m.Equation(0.941311*x[26] - x[4] - x[10] + 1.261263*x[30] + 1.41246*x[34] <= 0)
    m.Equation(x[12] + x[13] + x[14] + x[15] == 1)
    m.Equation(x[24] + x[25] + x[26] + x[27] == 1)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Minimize(6.067948*x[0] + 17.516641*x[1] + 8.255885*x[2] + 48.70855*x[3] + 6.965028*x[4] + 40.740132*x[5]
        + 8.014659*x[6] + 14.64452*x[7] + 7.938995*x[8] + 35.761618*x[9] + 7.64937*x[10] + 31.996006*x[11]
        + 9.475058*x[12] + 7.551445*x[13] + 7.111227*x[14] + 671.717835*x[15] + 5.510234*x[16]
        + 5.822978*x[17] + 6.060037*x[18] + 694.964481*x[19] + 9.493138*x[20] + 5.962005*x[21]
        + 9.058891*x[22] + 702.465232*x[23] + 9.453148*x[24] + 7.381531*x[25] + 6.152096*x[26]
        + 771.689434*x[27] + 7.919411*x[28] + 8.862843*x[29] + 7.826021*x[30] + 613.84435*x[31]
        + 7.880258*x[32] + 8.314157*x[33] + 9.863432*x[34] + 995.068597*x[35])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
