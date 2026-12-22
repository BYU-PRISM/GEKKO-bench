"""weapons

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  weapon assignment
Type:         NLP, minimize
Solver size:  77 variables (0 integer), 12 equations, 12 slacks
Model:        65 variables, 12 constraints (0 equalities), 90 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; functions: powers
Reference:    -1735.56958134, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       weapons.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(10, lb=0) for _ in range(6)]
    x += [m.Var(5, lb=0) for _ in range(18)]
    x += [m.Var(15, lb=0) for _ in range(20)]
    x += [m.Var(7.5, lb=0) for _ in range(7)]
    x += [m.Var(12.5, lb=0) for _ in range(14)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] <= 200)
    m.Equation(x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[18]
        + x[19] + x[20] + x[21] + x[22] + x[23] <= 100)
    m.Equation(x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36]
        + x[37] + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] <= 300)
    m.Equation(x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] <= 150)
    m.Equation(x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63]
        + x[64] <= 250)
    m.Equation(x[6] + x[24] + x[51] >= 30)
    m.Equation(x[1] + x[11] + x[29] + x[56] >= 100)
    m.Equation(x[15] + x[33] + x[44] + x[58] >= 40)
    m.Equation(x[17] + x[37] + x[48] + x[62] >= 50)
    m.Equation(x[18] + x[38] + x[49] + x[63] >= 70)
    m.Equation(x[19] + x[39] + x[50] + x[64] >= 35)
    m.Equation(x[23] + x[43] >= 10)
    m.Minimize(60*(0.84**x[6]*0.96**x[24]*0.92**x[51]) + 50*(0.95**x[0]*0.83**x[7]*0.95**x[25]*0.94**x[52])
        + 50*(0.85**x[8]*0.96**x[26]*0.92**x[53]) + 75*(0.84**x[9]*0.96**x[27]*0.95**x[54])
        + 40*(0.85**x[10]*0.96**x[28]*0.95**x[55]) + 60*(0.85**x[1]*0.81**x[11]*0.9**x[29]*0.98**x[56])
        + 35*(0.9**x[2]*0.81**x[12]*0.92**x[30]*0.98**x[57]) + 30*(0.85**x[3]*0.82**x[13]*0.91**x[31])
        + 25*(0.8**x[4]*0.8**x[14]*0.92**x[32]) + 150*(0.86**x[15]*0.95**x[33]*0.96**x[44]*0.9**x[58])
        + 30*(0.99**x[34]*0.91**x[45]*0.95**x[59]) + 45*(0.98**x[16]*0.98**x[35]*0.92**x[46]*0.96**x[60])
        + 125*(0.99**x[36]*0.91**x[47]*0.91**x[61])
        + 200*(0.88**x[17]*0.98**x[37]*0.92**x[48]*0.98**x[62])
        + 200*(0.87**x[18]*0.97**x[38]*0.98**x[49]*0.99**x[63])
        + 130*(0.88**x[19]*0.98**x[39]*0.93**x[50]*0.99**x[64]) + 100*(0.85**x[20]*0.95**x[40])
        + 100*(0.95**x[5]*0.84**x[21]*0.92**x[41]) + 100*(0.85**x[22]*0.93**x[42])
        + 150*(0.85**x[23]*0.92**x[43]) - 1755)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
