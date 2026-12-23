"""circle

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  smallest circle around points
Type:         NLP, minimize
Solver size:  13 variables (0 integer), 10 equations, 10 slacks
Model:        3 variables, 10 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    4.57424769413, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       circle.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(5.155228315))
    x.append(m.Var(5.793541075))
    x.append(m.Var(5.49209550544626, lb=0))
    m.Equation((2.545724188 - x[0])**2 + (9.983058643 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((8.589400372 - x[0])**2 + (6.208600402 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((5.953378204 - x[0])**2 + (9.920197351 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((3.710241136 - x[0])**2 + (7.860254203 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((3.629909053 - x[0])**2 + (2.176232347 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((3.016475803 - x[0])**2 + (6.757468831 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((4.148474536 - x[0])**2 + (2.435660776 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((8.706433123 - x[0])**2 + (3.250724797 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((1.604023507 - x[0])**2 + (7.020357481 - x[1])**2 - x[2]**2 <= 0)
    m.Equation((5.501896021 - x[0])**2 + (4.918207429 - x[1])**2 - x[2]**2 <= 0)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
