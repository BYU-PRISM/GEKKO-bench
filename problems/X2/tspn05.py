"""tspn05

Set:          X2, MINLPLib
Application:  Traveling Salesman Problem with Neighborhoods
Type:         MINLP, minimize
Solver size:  25 variables (10 integer), 10 equations, 5 slacks
Model:        20 variables, 10 constraints (5 equalities), 20 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; functions: sqrt
Reference:    191.2552078, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       tspn05.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(68, lb=68, ub=71))
    x.append(m.Var(65, lb=65, ub=87))
    x.append(m.Var(107, lb=107, ub=126))
    x.append(m.Var(38, lb=38, ub=49))
    x.append(m.Var(40, lb=40, ub=55))
    x.append(m.Var(54, lb=54, ub=68))
    x.append(m.Var(92, lb=92, ub=106))
    x.append(m.Var(113, lb=113, ub=117))
    x.append(m.Var(82, lb=82, ub=87))
    x.append(m.Var(76, lb=76, ub=85))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(0.444444444444444*x[0]**2 - 61.7777777777778*x[0] + 0.00826446280991736*x[1]**2 - 1.25619834710744*x[1] <= -2193.51331496786)
    m.Equation(0.0110803324099723*x[2]**2 - 2.58171745152355*x[2] + 0.0330578512396694*x[3]**2 - 2.87603305785124*x[3] <= -211.938760559511)
    m.Equation(0.0177777777777778*x[4]**2 - 1.68888888888889*x[4] + 0.0204081632653061*x[5]**2 - 2.48979591836735*x[5] <= -115.049886621315)
    m.Equation(0.0204081632653061*x[6]**2 - 4.04081632653061*x[6] + 0.25*x[7]**2 - 57.5*x[7] <= -3505.27040816327)
    m.Equation(0.16*x[8]**2 - 27.04*x[8] + 0.0493827160493827*x[9]**2 - 7.95061728395062*x[9] <= -1461.45234567901)
    m.Equation(x[10] + x[11] + x[12] + x[13] == 2)
    m.Equation(x[10] + x[14] + x[15] + x[16] == 2)
    m.Equation(x[11] + x[14] + x[17] + x[18] == 2)
    m.Equation(x[12] + x[15] + x[17] + x[19] == 2)
    m.Equation(x[13] + x[16] + x[18] + x[19] == 2)
    m.Minimize(m.sqrt((x[0] - x[2])**2 + (x[1] - x[3])**2)*x[10] + m.sqrt((x[0] - x[4])**2 + (x[1] - x[5])**2)*x[11]
        + m.sqrt((x[0] - x[6])**2 + (x[1] - x[7])**2)*x[12]
        + m.sqrt((x[0] - x[8])**2 + (x[1] - x[9])**2)*x[13]
        + m.sqrt((x[2] - x[4])**2 + (x[3] - x[5])**2)*x[14]
        + m.sqrt((x[2] - x[6])**2 + (x[3] - x[7])**2)*x[15]
        + m.sqrt((x[2] - x[8])**2 + (x[3] - x[9])**2)*x[16]
        + m.sqrt((x[4] - x[6])**2 + (x[5] - x[7])**2)*x[17]
        + m.sqrt((x[4] - x[8])**2 + (x[5] - x[9])**2)*x[18]
        + m.sqrt((x[6] - x[8])**2 + (x[7] - x[9])**2)*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
