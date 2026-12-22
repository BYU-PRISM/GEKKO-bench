"""st_testgr3

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  40 variables (20 integer), 20 equations, 20 slacks
Model:        20 variables, 20 constraints (0 equalities), 161 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only
Reference:    -20.59, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_testgr3.nl
Also in:      X1/st_testgr3, X3/st_testgr3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=100, integer=integer) for _ in range(20)]
    m.Equation(8*x[0] + 5*x[5] + 4*x[6] + 6*x[11] + 6*x[12] + 9*x[13] + 5*x[18] + x[19] <= 220)
    m.Equation(3*x[0] + 4*x[1] + 3*x[6] + 7*x[7] + 4*x[12] + 9*x[13] + 3*x[14] + 2*x[19] <= 175)
    m.Equation(2*x[1] + x[2] + 6*x[7] + 8*x[8] + 9*x[13] + 9*x[14] + 8*x[15] <= 215)
    m.Equation(7*x[2] + x[3] + 7*x[8] + 9*x[9] + 2*x[14] + 4*x[15] + 9*x[16] <= 195)
    m.Equation(4*x[3] + 4*x[4] + x[9] + 3*x[10] + 7*x[15] + 2*x[16] + 8*x[17] <= 145)
    m.Equation(9*x[4] + 5*x[5] + 5*x[10] + 7*x[11] + x[16] + 4*x[17] + 6*x[18] <= 185)
    m.Equation(5*x[0] + 5*x[5] + 3*x[6] + 8*x[11] + 5*x[12] + 9*x[17] + 9*x[18] + x[19] <= 225)
    m.Equation(x[0] + 9*x[1] + 9*x[6] + 3*x[7] + 9*x[12] + 7*x[13] + 4*x[18] + x[19] <= 215)
    m.Equation(3*x[0] + 6*x[1] + 3*x[2] + 4*x[7] + 2*x[8] + 6*x[13] + 3*x[14] + 8*x[18] + x[19] <= 175)
    m.Equation(x[1] + 2*x[2] + 8*x[3] + 4*x[8] + x[9] + 9*x[14] + 6*x[15] <= 155)
    m.Equation(9*x[2] + 3*x[3] + 6*x[4] + x[9] + 6*x[10] + 9*x[15] + 8*x[16] <= 210)
    m.Equation(6*x[3] + 3*x[4] + 3*x[5] + 6*x[10] + 3*x[11] + 8*x[16] + 9*x[17] <= 190)
    m.Equation(9*x[4] + 8*x[5] + 2*x[6] + 7*x[11] + 8*x[12] + 4*x[17] + 3*x[18] <= 205)
    m.Equation(4*x[0] + 6*x[5] + 9*x[6] + x[7] + 6*x[12] + 9*x[13] + 8*x[18] + 6*x[19] <= 245)
    m.Equation(7*x[0] + 3*x[1] + 7*x[6] + 4*x[7] + 2*x[8] + x[13] + 3*x[14] + 5*x[19] <= 160)
    m.Equation(7*x[1] + 9*x[2] + 7*x[7] + 9*x[8] + 5*x[9] + 2*x[14] + 6*x[15] <= 225)
    m.Equation(6*x[2] + 9*x[3] + 8*x[8] + 4*x[9] + 2*x[10] + 6*x[15] + 4*x[16] <= 195)
    m.Equation(5*x[3] + 5*x[4] + 7*x[9] + 8*x[10] + 9*x[11] + 8*x[16] + 6*x[17] <= 240)
    m.Equation(7*x[4] + 5*x[5] + 6*x[10] + 2*x[11] + 8*x[12] + 6*x[17] + 9*x[18] <= 215)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] <= 200)
    m.Minimize(0.00055*(x[0]*x[0]) - 0.0583*x[0] + 0.0019*(x[1]*x[1]) - 0.2318*x[1] + 0.0002*(x[2]*x[2]) + 0.0108*x[2]
        + 0.00095*(x[3]*x[3]) - 0.1634*x[3] + 0.0046*(x[4]*x[4]) - 0.138*x[4] + 0.0035*(x[5]*x[5])
        + 0.357*x[5] + 0.00315*(x[6]*x[6]) - 0.1953*x[6] + 0.00475*(x[7]*x[7]) + 0.361*x[7]
        + 0.0048*(x[8]*x[8]) - 0.1824*x[8] + 0.003*(x[9]*x[9]) + 0.162*x[9] + 0.00265*(x[10]*x[10])
        - 0.4346*x[10] + 0.0017*(x[11]*x[11]) - 0.1054*x[11] + 0.0012*(x[12]*x[12]) + 0.2376*x[12]
        + 0.00295*(x[13]*x[13]) - 0.0059*x[13] + 0.00315*(x[14]*x[14]) + 0.189*x[14]
        + 0.0021*(x[15]*x[15]) - 0.0252*x[15] + 0.00225*(x[16]*x[16]) - 0.099*x[16] + 0.0034*(x[17]*x[17])
        - 0.3604*x[17] + 0.001*(x[18]*x[18]) + 0.022*x[18] + 0.00305*(x[19]*x[19]) - 0.3294*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
