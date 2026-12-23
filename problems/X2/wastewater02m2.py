"""wastewater02m2

Set:          X2, MINLPLib
Application:  Waste Water Treatment
Type:         NLP, minimize
Solver size:  44 variables (0 integer), 44 equations, 3 slacks
Model:        41 variables, 44 constraints (41 equalities), 118 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; wide coefficient range (2e+06)
Reference:    130.7025443, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       wastewater02m2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(41)]
    m.Equation(x[2]*x[4] - x[23] == 0)
    m.Equation(x[2]*x[5] - x[24] == 0)
    m.Equation(x[3]*x[6] - x[25] == 0)
    m.Equation(x[3]*x[7] - x[26] == 0)
    m.Equation(x[2]*x[8] - x[29] == 0)
    m.Equation(x[3]*x[9] - x[30] == 0)
    m.Equation(x[0]*x[4] - x[10] == 0)
    m.Equation(x[0]*x[5] - x[11] == 0)
    m.Equation(x[1]*x[6] - x[12] == 0)
    m.Equation(x[1]*x[7] - x[13] == 0)
    m.Equation(x[0]*x[8] - x[16] == 0)
    m.Equation(x[1]*x[9] - x[17] == 0)
    m.Equation(-x[14] - x[18] - x[19] == -60)
    m.Equation(-x[15] - x[20] - x[21] == -20)
    m.Equation(x[0] - x[10] - x[12] - x[18] - x[20] == 0)
    m.Equation(x[1] - x[11] - x[13] - x[19] - x[21] == 0)
    m.Equation(x[0] - x[10] - x[11] - x[16] == 0)
    m.Equation(x[1] - x[12] - x[13] - x[17] == 0)
    m.Equation(x[22] - x[14] - x[15] - x[16] - x[17] == 0)
    m.Equation(-x[27] - x[31] - x[32] == -24000)
    m.Equation(-x[28] - x[33] - x[34] == -16000)
    m.Equation(24000*x[37] - x[31] == 0)
    m.Equation(24000*x[38] - x[32] == 0)
    m.Equation(16000*x[39] - x[33] == 0)
    m.Equation(16000*x[40] - x[34] == 0)
    m.Equation(24000*x[35] - x[27] == 0)
    m.Equation(16000*x[36] - x[28] == 0)
    m.Equation(60*x[37] - x[18] == 0)
    m.Equation(60*x[38] - x[19] == 0)
    m.Equation(20*x[39] - x[20] == 0)
    m.Equation(20*x[40] - x[21] == 0)
    m.Equation(60*x[35] - x[14] == 0)
    m.Equation(20*x[36] - x[15] == 0)
    m.Equation(x[35] + x[37] + x[38] == 1)
    m.Equation(x[36] + x[39] + x[40] == 1)
    m.Equation(x[23] - 200*x[0] + x[25] + x[31] + x[33] <= 0)
    m.Equation(x[24] - 1000*x[1] + x[26] + x[32] + x[34] <= 0)
    m.Equation(0.01*x[23] - x[2] + 0.01*x[25] + 0.01*x[31] + 0.01*x[33] == 0)
    m.Equation(0.2*x[24] - x[3] + 0.2*x[26] + 0.2*x[32] + 0.2*x[34] == 0)
    m.Equation(x[2] - x[23] - x[24] - x[29] == 0)
    m.Equation(x[3] - x[25] - x[26] - x[30] == 0)
    m.Equation(x[4] + x[5] + x[8] == 1)
    m.Equation(x[6] + x[7] + x[9] == 1)
    m.Equation(x[27] - 10*x[22] + x[28] + x[29] + x[30] <= 0)
    m.Minimize(x[0] + x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
