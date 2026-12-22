"""arglinb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Variable dimension rank one linear problem
Type:         QP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; unconstrained
Reference:    4.63414634146, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       arglinb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(10)]
    m.Minimize((x[0] + 2*x[1] + 3*x[2] + 4*x[3] + 5*x[4] + 6*x[5] + 7*x[6] + 8*x[7] + 9*x[8] + 10*x[9] - 1)**2
        + (2*x[0] + 4*x[1] + 6*x[2] + 8*x[3] + 10*x[4] + 12*x[5] + 14*x[6] + 16*x[7] + 18*x[8] + 20*x[9] - 1)**2
        + (3*x[0] + 6*x[1] + 9*x[2] + 12*x[3] + 15*x[4] + 18*x[5] + 21*x[6] + 24*x[7] + 27*x[8] + 30*x[9] - 1)**2
        + (4*x[0] + 8*x[1] + 12*x[2] + 16*x[3] + 20*x[4] + 24*x[5] + 28*x[6] + 32*x[7] + 36*x[8] + 40*x[9] - 1)**2
        + (5*x[0] + 10*x[1] + 15*x[2] + 20*x[3] + 25*x[4] + 30*x[5] + 35*x[6] + 40*x[7] + 45*x[8] + 50*x[9] - 1)**2
        + (6*x[0] + 12*x[1] + 18*x[2] + 24*x[3] + 30*x[4] + 36*x[5] + 42*x[6] + 48*x[7] + 54*x[8] + 60*x[9] - 1)**2
        + (7*x[0] + 14*x[1] + 21*x[2] + 28*x[3] + 35*x[4] + 42*x[5] + 49*x[6] + 56*x[7] + 63*x[8] + 70*x[9] - 1)**2
        + (8*x[0] + 16*x[1] + 24*x[2] + 32*x[3] + 40*x[4] + 48*x[5] + 56*x[6] + 64*x[7] + 72*x[8] + 80*x[9] - 1)**2
        + (9*x[0] + 18*x[1] + 27*x[2] + 36*x[3] + 45*x[4] + 54*x[5] + 63*x[6] + 72*x[7] + 81*x[8] + 90*x[9] - 1)**2
        + (10*x[0] + 20*x[1] + 30*x[2] + 40*x[3] + 50*x[4] + 60*x[5] + 70*x[6] + 80*x[7] + 90*x[8] + 100*x[9] - 1)**2
        + (11*x[0] + 22*x[1] + 33*x[2] + 44*x[3] + 55*x[4] + 66*x[5] + 77*x[6] + 88*x[7] + 99*x[8] + 110*x[9] - 1)**2
        + (12*x[0] + 24*x[1] + 36*x[2] + 48*x[3] + 60*x[4] + 72*x[5] + 84*x[6] + 96*x[7] + 108*x[8] + 120*x[9] - 1)**2
        + (13*x[0] + 26*x[1] + 39*x[2] + 52*x[3] + 65*x[4] + 78*x[5] + 91*x[6] + 104*x[7] + 117*x[8] + 130*x[9] - 1)**2
        + (14*x[0] + 28*x[1] + 42*x[2] + 56*x[3] + 70*x[4] + 84*x[5] + 98*x[6] + 112*x[7] + 126*x[8] + 140*x[9] - 1)**2
        + (15*x[0] + 30*x[1] + 45*x[2] + 60*x[3] + 75*x[4] + 90*x[5] + 105*x[6] + 120*x[7] + 135*x[8] + 150*x[9] - 1)**2
        + (16*x[0] + 32*x[1] + 48*x[2] + 64*x[3] + 80*x[4] + 96*x[5] + 112*x[6] + 128*x[7] + 144*x[8] + 160*x[9] - 1)**2
        + (17*x[0] + 34*x[1] + 51*x[2] + 68*x[3] + 85*x[4] + 102*x[5] + 119*x[6] + 136*x[7] + 153*x[8] + 170*x[9] - 1)**2
        + (18*x[0] + 36*x[1] + 54*x[2] + 72*x[3] + 90*x[4] + 108*x[5] + 126*x[6] + 144*x[7] + 162*x[8] + 180*x[9] - 1)**2
        + (19*x[0] + 38*x[1] + 57*x[2] + 76*x[3] + 95*x[4] + 114*x[5] + 133*x[6] + 152*x[7] + 171*x[8] + 190*x[9] - 1)**2
        + (20*x[0] + 40*x[1] + 60*x[2] + 80*x[3] + 100*x[4] + 120*x[5] + 140*x[6] + 160*x[7] + 180*x[8] + 200*x[9] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
