"""HS268

Set:          Q1, Maros-Meszaros convex QP
Application:  Hock-Schittkowski QP
Type:         QP, minimize
Solver size:  10 variables (0 integer), 5 equations, 5 slacks
Model:        5 variables, 5 constraints (0 equalities), 60 linear or quadratic nonzeros
Features:     convex; inequality constraints only
Reference:    7.27595761418e-12, best known (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       HS268.QPS
Also in:      Q1/S268
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(5)]
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[4] >= -5)
    m.Equation(10*x[0] + 10*x[1] - 3*x[2] + 5*x[3] + 4*x[4] >= 20)
    m.Equation(x[1] - 8*x[0] - 2*x[2] - 5*x[3] + 3*x[4] >= -40)
    m.Equation(8*x[0] - x[1] + 2*x[2] + 5*x[3] - 3*x[4] >= 11)
    m.Equation(3*x[2] - 4*x[0] - 2*x[1] - 5*x[3] + x[4] >= -30)
    m.Minimize(18340*x[0] - 34198*x[1] + 4542*x[2] + 8672*x[3] + 86*x[4] + 10197*x[0]**2 - 24908*x[0]*x[1]
        - 2026*x[0]*x[2] + 3896*x[0]*x[3] + 658*x[0]*x[4] + 20909*x[1]**2 - 3466*x[1]*x[2]
        - 9828*x[1]*x[3] - 372*x[1]*x[4] + 1755*x[2]**2 + 2178*x[2]*x[3] - 348*x[2]*x[4] + 1515*x[3]**2
        - 44*x[3]*x[4] + 27*x[4]**2 + 14463)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
