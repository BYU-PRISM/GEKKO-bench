"""degenlpb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  linear program with some degeneracy
Type:         LP, minimize
Solver size:  20 variables (0 integer), 15 equations, 0 slacks
Model:        20 variables, 15 constraints (15 equalities), 91 linear or quadratic nonzeros
Features:     equality constraints only; wide coefficient range (2e+08)
Reference:    -30.7312459693, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       degenlpb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=0, ub=1) for _ in range(20)]
    m.Equation(x[0] + 2*x[1] + 2*x[2] + 2*x[3] + x[4] + 2*x[5] + 2*x[6] + x[7] + 2*x[8] + x[9] == 0.70785)
    m.Equation(0.326*x[0] - 101*x[1] + 200*x[4] + 0.06*x[5] + 0.02*x[6] == 0)
    m.Equation(0.0066667*x[0] - 1.03*x[2] + 200*x[5] + 0.06*x[7] + 0.02*x[8] == 0)
    m.Equation(0.00066667*x[0] - 1.01*x[3] + 200*x[6] + 0.06*x[8] + 0.02*x[9] == 0)
    m.Equation(0.978*x[1] - 201*x[4] + 100*x[10] + 0.03*x[11] + 0.01*x[12] == 0)
    m.Equation(0.01*x[1] + 0.489*x[2] - 101.03*x[5] + 100*x[11] + 0.03*x[13] + 0.01*x[14] == 0)
    m.Equation(0.001*x[1] + 0.489*x[3] - 101.03*x[6] + 100*x[12] + 0.03*x[14] + 0.01*x[15] == 0)
    m.Equation(0.001*x[2] + 0.01*x[3] - 1.04*x[8] + 100*x[14] + 0.03*x[17] + 0.01*x[18] == 0)
    m.Equation(0.02*x[2] - 1.06*x[7] + 100*x[13] + 0.03*x[16] + 0.01*x[18] == 0)
    m.Equation(0.002*x[3] - 1.02*x[9] + 100*x[15] + 0.03*x[18] + 0.01*x[19] == 0)
    m.Equation(0.00252*x[12] - 2.5742e-06*x[10] - 0.61975*x[15] + 1.03*x[19] == 0)
    m.Equation(0.25221*x[11] - 0.00257*x[10] - 6.2*x[13] + 1.09*x[16] == 0)
    m.Equation(0.00629*x[10] - 0.20555*x[11] - 4.1106*x[12] + 101.04*x[14] + 505.1*x[15] - 256.72*x[18] == 0)
    m.Equation(0.00841*x[11] - 0.08406*x[12] - 0.20667*x[13] + 20.658*x[15] + 1.07*x[17] - 10.5*x[18] == 0)
    m.Equation(300*x[1] - x[0] + 0.09*x[2] + 0.03*x[3] == 0)
    m.Minimize(-(0.01*x[1]) - 33.333*x[2] - 100*x[3] - 0.01*x[4] - 33.343*x[5] - 100.01*x[6] - 33.333*x[7]
        - 133.33*x[8] - 100*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
