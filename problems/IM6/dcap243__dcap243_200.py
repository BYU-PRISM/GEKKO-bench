"""dcap243__dcap243_200

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  60 variables (42 integer), 24 equations, 12 slacks
Model:        48 variables, 24 constraints (12 equalities), 132 linear or quadratic nonzeros
Features:     mixed binary
Reference:    2143.10223274, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap243__dcap243_200.mps.gz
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
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(37)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(1.236245*x[12] - x[0] + 1.328501*x[15] + 1.212728*x[18] + 0.940738*x[21] <= 0)
    m.Equation(0.90568*x[24] - x[0] - x[4] + 0.832256*x[27] + 0.669003*x[30] + 0.52702*x[33] <= 0)
    m.Equation(0.513866*x[36] - x[0] - x[4] - x[8] + 0.67754*x[39] + 1.161746*x[42] + 1.035574*x[45] <= 0)
    m.Equation(1.236245*x[13] - x[2] + 1.328501*x[16] + 1.212728*x[19] + 0.940738*x[22] <= 0)
    m.Equation(0.90568*x[25] - x[2] - x[6] + 0.832256*x[28] + 0.669003*x[31] + 0.52702*x[34] <= 0)
    m.Equation(0.513866*x[37] - x[2] - x[6] - x[10] + 0.67754*x[40] + 1.161746*x[43] + 1.035574*x[46] <= 0)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[24] + x[25] + x[26] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[27] + x[28] + x[29] == 1)
    m.Equation(x[39] + x[40] + x[41] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[42] + x[43] + x[44] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[45] + x[46] + x[47] == 1)
    m.Minimize(8.264308*x[0] + 21.114839*x[1] + 8.251015*x[2] + 48.009315*x[3] + 9.49578*x[4] + 16.47075*x[5]
        + 7.698886*x[6] + 33.437599*x[7] + 8.944306*x[8] + 14.935857*x[9] + 5.721434*x[10]
        + 44.864745*x[11] + 5.548071*x[12] + 8.45432*x[13] + 724.024116*x[14] + 5.935468*x[15]
        + 8.485294*x[16] + 532.460779*x[17] + 5.982632*x[18] + 8.633755*x[19] + 672.429748*x[20]
        + 7.641612*x[21] + 9.979744*x[22] + 864.436626*x[23] + 8.698992*x[24] + 9.540706*x[25]
        + 519.726188*x[26] + 9.025291*x[27] + 9.442909*x[28] + 833.423093*x[29] + 9.8017*x[30]
        + 8.663652*x[31] + 683.497017*x[32] + 7.869066*x[33] + 8.147753*x[34] + 893.932454*x[35]
        + 7.345866*x[36] + 9.510696*x[37] + 731.412379*x[38] + 7.287952*x[39] + 5.804445*x[40]
        + 640.862811*x[41] + 6.724021*x[42] + 6.359483*x[43] + 517.543264*x[44] + 5.223545*x[45]
        + 8.617023*x[46] + 571.104137*x[47])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
