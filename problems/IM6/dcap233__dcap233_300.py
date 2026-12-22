"""dcap233__dcap233_300

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  51 variables (33 integer), 21 equations, 12 slacks
Model:        39 variables, 21 constraints (9 equalities), 108 linear or quadratic nonzeros
Features:     mixed binary
Reference:    1788.85981864, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap233__dcap233_300.mps.gz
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(28)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(1.476001*x[12] - x[0] + 0.890065*x[15] + 1.283561*x[18] <= 0)
    m.Equation(0.556636*x[21] - x[0] - x[4] + 1.076051*x[24] + 0.519181*x[27] <= 0)
    m.Equation(1.06262*x[30] - x[0] - x[4] - x[8] + 1.215224*x[33] + 0.856893*x[36] <= 0)
    m.Equation(1.476001*x[13] - x[2] + 0.890065*x[16] + 1.283561*x[19] <= 0)
    m.Equation(0.556636*x[22] - x[2] - x[6] + 1.076051*x[25] + 0.519181*x[28] <= 0)
    m.Equation(1.06262*x[31] - x[2] - x[6] - x[10] + 1.215224*x[34] + 0.856893*x[37] <= 0)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[24] + x[25] + x[26] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[27] + x[28] + x[29] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Minimize(5.744828*x[0] + 38.748126*x[1] + 8.034496*x[2] + 35.397545*x[3] + 8.719212*x[4] + 10.497824*x[5]
        + 5.420621*x[6] + 40.503562*x[7] + 8.005531*x[8] + 49.865888*x[9] + 8.639087*x[10]
        + 28.827683*x[11] + 7.599704*x[12] + 5.610821*x[13] + 729.578588*x[14] + 5.320842*x[15]
        + 9.95513*x[16] + 576.167783*x[17] + 7.34961*x[18] + 9.074751*x[19] + 875.544152*x[20]
        + 8.808409*x[21] + 9.679909*x[22] + 786.75661*x[23] + 5.697159*x[24] + 8.8955*x[25]
        + 982.148454*x[26] + 7.57205*x[27] + 9.663936*x[28] + 782.975484*x[29] + 5.781941*x[30]
        + 8.884881*x[31] + 844.539813*x[32] + 5.062987*x[33] + 7.093268*x[34] + 835.260459*x[35]
        + 5.46464*x[36] + 9.120661*x[37] + 588.048278*x[38])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
