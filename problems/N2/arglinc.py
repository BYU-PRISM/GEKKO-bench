"""arglinc

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Variable dimension rank one linear problem, with zero rows and columns
Type:         QP, minimize
Solver size:  8 variables (0 integer), 0 equations, 0 slacks
Model:        8 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; unconstrained
Reference:    6.13513513514, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       arglinc.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(8)]
    m.Minimize((2*x[0] + 3*x[1] + 4*x[2] + 5*x[3] + 6*x[4] + 7*x[5] + 8*x[6] + 9*x[7] - 1)**2
        + (4*x[0] + 6*x[1] + 8*x[2] + 10*x[3] + 12*x[4] + 14*x[5] + 16*x[6] + 18*x[7] - 1)**2
        + (6*x[0] + 9*x[1] + 12*x[2] + 15*x[3] + 18*x[4] + 21*x[5] + 24*x[6] + 27*x[7] - 1)**2
        + (8*x[0] + 12*x[1] + 16*x[2] + 20*x[3] + 24*x[4] + 28*x[5] + 32*x[6] + 36*x[7] - 1)**2
        + (10*x[0] + 15*x[1] + 20*x[2] + 25*x[3] + 30*x[4] + 35*x[5] + 40*x[6] + 45*x[7] - 1)**2
        + (12*x[0] + 18*x[1] + 24*x[2] + 30*x[3] + 36*x[4] + 42*x[5] + 48*x[6] + 54*x[7] - 1)**2
        + (14*x[0] + 21*x[1] + 28*x[2] + 35*x[3] + 42*x[4] + 49*x[5] + 56*x[6] + 63*x[7] - 1)**2
        + (16*x[0] + 24*x[1] + 32*x[2] + 40*x[3] + 48*x[4] + 56*x[5] + 64*x[6] + 72*x[7] - 1)**2
        + (18*x[0] + 27*x[1] + 36*x[2] + 45*x[3] + 54*x[4] + 63*x[5] + 72*x[6] + 81*x[7] - 1)**2
        + (20*x[0] + 30*x[1] + 40*x[2] + 50*x[3] + 60*x[4] + 70*x[5] + 80*x[6] + 90*x[7] - 1)**2
        + (22*x[0] + 33*x[1] + 44*x[2] + 55*x[3] + 66*x[4] + 77*x[5] + 88*x[6] + 99*x[7] - 1)**2
        + (24*x[0] + 36*x[1] + 48*x[2] + 60*x[3] + 72*x[4] + 84*x[5] + 96*x[6] + 108*x[7] - 1)**2
        + (26*x[0] + 39*x[1] + 52*x[2] + 65*x[3] + 78*x[4] + 91*x[5] + 104*x[6] + 117*x[7] - 1)**2
        + (28*x[0] + 42*x[1] + 56*x[2] + 70*x[3] + 84*x[4] + 98*x[5] + 112*x[6] + 126*x[7] - 1)**2
        + (30*x[0] + 45*x[1] + 60*x[2] + 75*x[3] + 90*x[4] + 105*x[5] + 120*x[6] + 135*x[7] - 1)**2
        + (32*x[0] + 48*x[1] + 64*x[2] + 80*x[3] + 96*x[4] + 112*x[5] + 128*x[6] + 144*x[7] - 1)**2
        + (34*x[0] + 51*x[1] + 68*x[2] + 85*x[3] + 102*x[4] + 119*x[5] + 136*x[6] + 153*x[7] - 1)**2
        + (36*x[0] + 54*x[1] + 72*x[2] + 90*x[3] + 108*x[4] + 126*x[5] + 144*x[6] + 162*x[7] - 1)**2 + 2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
