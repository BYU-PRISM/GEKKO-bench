"""ball_mk3_20

Set:          X2, MINLPLib
Application:  Geometry
Type:         MINLP, minimize
Solver size:  21 variables (20 integer), 1 equation, 1 slack
Model:        20 variables, 1 constraint (0 equalities), 20 linear or quadratic nonzeros
Features:     infeasible; convex; pure integer; inequality constraints only; quadratic constraints
Reference:    infeasible (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       ball_mk3_20.nl
Also in:      X3/ball_mk3_20
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=-1, ub=2, integer=integer) for _ in range(20)]
    m.Equation(0.0560877535068921*x[18]**2 - 0.0560877535068921*x[18] + 0.0234361418326102*x[17]**2
        - 0.0234361418326102*x[17] + 0.0804348252437088*x[16]**2 - 0.0804348252437088*x[16]
        + 0.083180630465482*x[15]**2 - 0.083180630465482*x[15] + 0.0168840147598981*x[14]**2
        - 0.0168840147598981*x[14] + 0.0642555768399037*x[13]**2 - 0.0642555768399037*x[13]
        + 0.0515967329760445*x[12]**2 - 0.0515967329760445*x[12] + 0.0291406913653282*x[11]**2
        - 0.0291406913653282*x[11] + 0.0358736092274657*x[10]**2 - 0.0358736092274657*x[10]
        + 0.0403619397376071*x[9]**2 - 0.0403619397376071*x[9] + 0.0604484044580273*x[8]**2
        - 0.0604484044580273*x[8] + 0.0534869191762675*x[7]**2 - 0.0534869191762675*x[7]
        + 0.0820022096762534*x[6]**2 - 0.0820022096762534*x[6] + 0.0369575272885052*x[5]**2
        - 0.0369575272885052*x[5] + 0.00889217633273991*x[4]**2 - 0.00889217633273991*x[4]
        + 0.0674863595874412*x[3]**2 - 0.0674863595874412*x[3] + 0.0436989257405813*x[2]**2
        - 0.0436989257405813*x[2] + 0.0218982155241878*x[1]**2 - 0.0218982155241878*x[1]
        + 0.0699896991762921*x[0]**2 - 0.0699896991762921*x[0] + 0.0738876470847639*x[19]**2
        - 0.0738876470847639*x[19] <= -9.99999999999335e-05)
    m.Minimize(-x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] - x[12] - x[13]
        - x[14] - x[15] - x[16] - x[17] - x[18] - x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
