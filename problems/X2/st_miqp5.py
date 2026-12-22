"""st_miqp5

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  20 variables (2 integer), 13 equations, 13 slacks
Model:        7 variables, 13 constraints (0 equalities), 72 linear or quadratic nonzeros
Features:     convex; mixed binary; inequality constraints only
Reference:    -333.8888889, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_miqp5.nl
Also in:      X3/st_miqp5
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=-8.75189948987, ub=14.5864991498))
    x.append(m.Var(8.98296319621e-17, lb=8.98296319621e-17, ub=19.4187214575))
    x.append(m.Var(0, lb=-7.24380468458, ub=22.6826188429))
    x.append(m.Var(0, lb=-6.0023781122, ub=3.80464419615))
    x.append(m.Var(0, lb=-0.797166188733, ub=11.5189336042))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    m.Equation(0.729324957489*x[0] + 3.8837442915*x[1] - 1.93414531698*x[2] + 1.80314509442*x[3] + 2.89695789508*x[4] <= 60)
    m.Equation(2.62556984696*x[0] + 4.85468036438*x[1] - 1.13150591228*x[2] + 1.10500971967*x[3] - 1.01838569726*x[4] <= 60)
    m.Equation(0.209520819817*x[4] - 0.291729982996*x[0] - 0.222506183367*x[1] - 0.0524800119769*x[2]
        - 0.904837825133*x[3] <= 0)
    m.Equation(0.291729982996*x[0] + 0.222506183367*x[1] + 0.0524800119769*x[2] + 0.904837825133*x[3]
        - 0.209520819817*x[4] <= 1)
    m.Equation(0.445391966818*x[2] - 0.145864991498*x[0] - 0.586607210695*x[1] + 0.301519984248*x[3]
        + 0.587645368916*x[4] <= 0)
    m.Equation(0.145864991498*x[0] + 0.586607210695*x[1] - 0.445391966818*x[2] - 0.301519984248*x[3]
        - 0.587645368916*x[4] <= 1)
    m.Equation(0.505695871289*x[1] - 0.583459965992*x[0] - 0.328188665272*x[2] + 0.199986646277*x[3]
        + 0.506106406938*x[4] >= 0)
    m.Equation(0.729324957489*x[0] + 0.0809113394063*x[1] - 0.345682002598*x[2] - 0.101625962101*x[3]
        + 0.57594668021*x[4] >= 0)
    m.Equation(0.145864991498*x[0] + 0.586607210695*x[1] + 0.756087294764*x[2] - 0.200079270407*x[3]
        + 0.151379235251*x[4] >= 0)
    m.Equation(0.291729982996*x[0] + 0.222506183367*x[1] + 0.0524800119769*x[2] + 0.904837825133*x[3]
        - 0.209520819817*x[4] - x[5] <= 0)
    m.Equation(0.209520819817*x[4] - 0.291729982996*x[0] - 0.222506183367*x[1] - 0.0524800119769*x[2]
        - 0.904837825133*x[3] + x[5] <= 0)
    m.Equation(0.145864991498*x[0] + 0.586607210695*x[1] - 0.445391966818*x[2] - 0.301519984248*x[3]
        - 0.587645368916*x[4] - x[6] <= 0)
    m.Equation(0.445391966818*x[2] - 0.145864991498*x[0] - 0.586607210695*x[1] + 0.301519984248*x[3]
        + 0.587645368916*x[4] + x[6] <= 0)
    m.Minimize(5*(x[0]*x[0]) - 54.0615511462*x[2] - 45.2691026456*x[3] - 33.0896119339*x[4] - 0.875189948987*x[0]
        + 52*(x[1]*x[1]) - 192.710582631*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
