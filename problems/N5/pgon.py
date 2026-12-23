"""pgon

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  largest small polygon
Type:         NLP, maximize
Solver size:  32 variables (0 integer), 22 equations, 20 slacks
Model:        12 variables, 22 constraints (2 equalities), 12 linear or quadratic nonzeros
Features:     convexity not established; nonlinear constraints; functions: trigonometric
Reference:    0.674981459609, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       pgon.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.4897959183673469, lb=0, ub=1))
    x.append(m.Var(0.8163265306122449, lb=0, ub=1))
    x += [m.Var(0.9795918367346939, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(0.8163265306122449, lb=0, ub=1))
    x.append(m.Var(0.4897959183673469, lb=0, ub=1))
    x.append(m.Var(0.5235987755982988, lb=0))
    x.append(m.Var(1.0471975511965976, lb=0))
    x.append(m.Var(1.5707963267948966, lb=0))
    x.append(m.Var(2.0943951023931953, lb=0))
    x.append(m.Var(2.6179938779914944, lb=0))
    x.append(m.Var(3.141592653589793, lb=0))
    m.Equation(x[0]**2 + x[1]**2 - 2*(x[0]*x[1]*m.cos(x[7] - x[6])) <= 1)
    m.Equation(x[0]**2 + x[2]**2 - 2*(x[0]*x[2]*m.cos(x[8] - x[6])) <= 1)
    m.Equation(x[0]**2 + x[3]**2 - 2*(x[0]*x[3]*m.cos(x[9] - x[6])) <= 1)
    m.Equation(x[0]**2 + x[4]**2 - 2*(x[0]*x[4]*m.cos(x[10] - x[6])) <= 1)
    m.Equation(x[0]**2 + x[5]**2 - 2*(x[0]*x[5]*m.cos(x[11] - x[6])) <= 1)
    m.Equation(x[1]**2 + x[2]**2 - 2*(x[1]*x[2]*m.cos(x[8] - x[7])) <= 1)
    m.Equation(x[1]**2 + x[3]**2 - 2*(x[1]*x[3]*m.cos(x[9] - x[7])) <= 1)
    m.Equation(x[1]**2 + x[4]**2 - 2*(x[1]*x[4]*m.cos(x[10] - x[7])) <= 1)
    m.Equation(x[1]**2 + x[5]**2 - 2*(x[1]*x[5]*m.cos(x[11] - x[7])) <= 1)
    m.Equation(x[2]**2 + x[3]**2 - 2*(x[2]*x[3]*m.cos(x[9] - x[8])) <= 1)
    m.Equation(x[2]**2 + x[4]**2 - 2*(x[2]*x[4]*m.cos(x[10] - x[8])) <= 1)
    m.Equation(x[2]**2 + x[5]**2 - 2*(x[2]*x[5]*m.cos(x[11] - x[8])) <= 1)
    m.Equation(x[3]**2 + x[4]**2 - 2*(x[3]*x[4]*m.cos(x[10] - x[9])) <= 1)
    m.Equation(x[3]**2 + x[5]**2 - 2*(x[3]*x[5]*m.cos(x[11] - x[9])) <= 1)
    m.Equation(x[4]**2 + x[5]**2 - 2*(x[4]*x[5]*m.cos(x[11] - x[10])) <= 1)
    m.Equation(x[7] - x[6] >= 0)
    m.Equation(x[8] - x[7] >= 0)
    m.Equation(x[9] - x[8] >= 0)
    m.Equation(x[10] - x[9] >= 0)
    m.Equation(x[11] - x[10] >= 0)
    m.Equation(x[11] == 3.141592653589793)
    m.Equation(x[5] == 0)
    m.Maximize(0.5*(x[1]*x[0]*m.sin(x[7] - x[6])) + 0.5*(x[2]*x[1]*m.sin(x[8] - x[7]))
        + 0.5*(x[3]*x[2]*m.sin(x[9] - x[8])) + 0.5*(x[4]*x[3]*m.sin(x[10] - x[9]))
        + 0.5*(x[5]*x[4]*m.sin(x[11] - x[10])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
