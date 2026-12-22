"""ex8_1_2

Set:          X2, MINLPLib
Application:  small nonconvex NLP
Type:         NLP, minimize
Solver size:  1 variable (0 integer), 0 equations, 0 slacks
Model:        1 variable, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; bounds only; functions: trigonometric division
Reference:    -1.070861019, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex8_1_2.nl
Also in:      N5/ex8_1_2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=6.28318))
    m.Minimize(588600/(10.8095222429746 - 4.21478541710781*m.cos(x[0] - 2.09439333333333))**6
        - 1079.1/(10.8095222429746 - 4.21478541710781*m.cos(x[0] - 2.09439333333333))**3
        + 600800/(10.8095222429746 - 4.21478541710781*m.cos(x[0]))**6
        - 1071.5/(10.8095222429746 - 4.21478541710781*m.cos(x[0]))**3
        + 481300/(10.8095222429746 - 4.21478541710781*m.cos(x[0] + 2.09439333333333))**6
        - 1064.6/(10.8095222429746 - 4.21478541710781*m.cos(x[0] + 2.09439333333333))**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
