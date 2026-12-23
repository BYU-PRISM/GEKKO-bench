"""hs107

Set:          N1, Hock-Schittkowski
Application:  static power scheduling problem
Type:         NLP, minimize
Solver size:  17 variables (0 integer), 14 equations, 8 slacks
Model:        9 variables, 14 constraints (6 equalities), 14 linear or quadratic nonzeros
Features:     convexity not established; nonlinear constraints; functions: trigonometric
Reference:    5055.01179427, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs107.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1.0454) for _ in range(2)]
    x += [m.Var(0) for _ in range(3)]
    x += [m.Var(0.8) for _ in range(2)]
    x += [m.Var(0.2) for _ in range(2)]
    d0 = m.Intermediate(m.sin(x[3]))
    d1 = m.Intermediate(m.cos(x[3]))
    d2 = m.Intermediate(m.sin(x[4]))
    d3 = m.Intermediate(m.cos(x[4]))
    d4 = m.Intermediate(m.sin(x[3] - x[4]))
    d5 = m.Intermediate(m.cos(x[3] - x[4]))
    m.Equation(0.47729399027100244*x[0]**2 - x[5] - x[0]*x[1]*(0.9346173710697385*d0 + 0.23864699513550122*d1)
        - x[0]*x[2]*(0.9346173710697385*d2 + 0.23864699513550122*d3) == -0.4)
    m.Equation(0.47729399027100244*x[1]**2 - x[6] + x[0]*x[1]*(0.9346173710697385*d0 - 0.23864699513550122*d1)
        + x[1]*x[2]*(0.9346173710697385*d4 - 0.23864699513550122*d5) == -0.4)
    m.Equation(0.47729399027100244*x[2]**2 + x[0]*x[2]*(0.9346173710697385*d2 - 0.23864699513550122*d3)
        - x[1]*x[2]*(0.9346173710697385*d4 + 0.23864699513550122*d5) == -0.8)
    m.Equation(1.869234742139477*x[0]**2 - x[7] + x[0]*x[1]*(0.23864699513550122*d0 - 0.9346173710697385*d1)
        + x[0]*x[2]*(0.23864699513550122*d2 - 0.9346173710697385*d3) == -0.2)
    m.Equation(1.869234742139477*x[1]**2 - x[8] - x[0]*x[1]*(0.23864699513550122*d0 + 0.9346173710697385*d1)
        - x[1]*x[2]*(0.23864699513550122*d4 + 0.9346173710697385*d5) == -0.2)
    m.Equation(1.869234742139477*x[2]**2 - x[0]*x[2]*(0.23864699513550122*d2 + 0.9346173710697385*d3)
        + x[1]*x[2]*(0.23864699513550122*d4 - 0.9346173710697385*d5) == 0.337)
    m.Equation(x[5] >= 0)
    m.Equation(x[6] >= 0)
    m.Equation(x[0] >= 0.90909)
    m.Equation(x[1] >= 0.90909)
    m.Equation(x[2] >= 0.90909)
    m.Equation(x[0] <= 1.0909)
    m.Equation(x[1] <= 1.0909)
    m.Equation(x[2] <= 1.0909)
    m.Minimize(3000*x[5] + 2000*x[6] + 1000*x[5]**3 + 666.667*x[6]**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
