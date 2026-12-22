"""ex4_1_3

Set:          X2, MINLPLib
Application:  univariate polynomial with several minima
Type:         NLP, minimize
Solver size:  1 variable (0 integer), 0 equations, 0 slacks
Model:        1 variable, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; bounds only
Reference:    -443.6717047, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex4_1_3.nl
Also in:      N5/ex4_1_3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(6.325, lb=0, ub=10))
    m.Minimize(8.9248e-05*x[0] - 0.0218343*x[0]**2 + 0.998266*x[0]**3 - 1.6995*x[0]**4 + 0.2*x[0]**5)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
