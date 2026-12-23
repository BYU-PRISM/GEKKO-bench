"""hs085

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 85 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  53 variables (0 integer), 48 equations, 48 slacks
Model:        5 variables, 48 constraints (0 equalities), 64 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              division
Reference:    -1.90515527658, local (Ipopt on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       hs085.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(900))
    x.append(m.Var(80))
    x.append(m.Var(115))
    x.append(m.Var(267))
    x.append(m.Var(27))
    d0 = m.Intermediate(x[1] + x[2] + 41.6)
    d1 = m.Intermediate(0.024*x[3] - 4.62)
    d2 = m.Intermediate(100*x[1])
    d3 = m.Intermediate(12.5/d1 + 12)
    d4 = m.Intermediate(1.74125*(d3*x[0]))
    d5 = m.Intermediate(0.052*x[0] + 0.002377*(d3*x[0]) + 78)
    d6 = m.Intermediate(0.5311*x[0] + 0.0003535*x[0]**2 + 0.08705*(d3*x[0]))
    d7 = m.Intermediate(d6/d5)
    d8 = m.Intermediate(19*d7)
    d9 = m.Intermediate(0.04782*x[0] + 0.6376*d8 + 1.54618*d7 + 0.1956*(x[0] - d7)**2/x[1])
    d10 = m.Intermediate(x[0] - d7 - d8)
    d11 = m.Intermediate(0.58*d7 - 0.452*d8)
    d12 = m.Intermediate(0.95 - d9/d2)
    d13 = m.Intermediate(d10*d12)
    d14 = m.Intermediate(-d13 - d8 - d7)
    d15 = m.Intermediate(0.995*d13 + 0.995*d8)
    d16 = m.Intermediate(1.71*d14 + 1.29*d13 + 1.258*d8 + 2.29*d7)
    d17 = m.Intermediate(0.0002632964718272775*d15)
    d18 = m.Intermediate(d15/d0)
    d19 = m.Intermediate(0.995*d16)
    d20 = m.Intermediate(1.70145*x[0] + d19 + 1998)
    d21 = m.Intermediate(3974.04*x[0] + 2324*d16 - 28740000*d3)
    d22 = m.Intermediate(d18 - 0.0663*d18/d17 - 0.3153)
    d23 = m.Intermediate(d19 - 1.75*d3)
    d24 = m.Intermediate(1.70145*x[0] + d23 + 1998)
    d25 = m.Intermediate(d4/d20)
    d26 = m.Intermediate(d21/d20 - 1328*d16 - 531*d11)
    d27 = m.Intermediate(96.82/d22)
    d28 = m.Intermediate(0.321*x[1] + 0.321*x[2] + d27 + 13.3536)
    d29 = m.Intermediate(146312/(d28 + x[4]))
    d30 = m.Intermediate(1.70145*x[0] + 53.58076*x[1] - 6.54664*x[2] + 48*x[3] - 0.1121*d29 + 0.995*d16 - 5501.1383)
    d31 = m.Intermediate(d24/d30)
    d32 = m.Intermediate(40*d23 - 331000*d31 - 61*(d31*d24))
    d33 = m.Intermediate(0.321*x[1] + 0.321*x[2] + x[4] + d27 + 13.3536)
    d34 = m.Intermediate(1.104 - 0.72*d31)
    d35 = m.Intermediate(d24/d31 - 3.27201923076923*x[0] - 1.923076923076923*d23 - 3842.307692307692)
    m.Equation(d3 >= 17.505)
    m.Equation(d7 >= 11.275)
    m.Equation(d8 >= 214.228)
    m.Equation(d13 >= 7.458)
    m.Equation(x[0] + d14 >= 0.961)
    m.Equation(d18 >= 1.612)
    m.Equation(d17 >= 0.146)
    m.Equation(0.321*x[1] + 0.321*x[2] + d27 >= 94.6364)
    m.Equation(1.71*x[0] + d16 >= 922.693)
    m.Equation(1.71*x[0] + d11 >= 926.832)
    m.Equation(0.016349860428020738*x[0] + d25 >= 18.766)
    m.Equation(1.70145*x[0] + d23 >= -925.837)
    m.Equation(64.4*x[1] + 58.4*x[2] + d29 >= 5338.448)
    m.Equation(d31 >= 0.063)
    m.Equation(68.05799999999999*x[0] + d32 >= -156835.66999999998)
    m.Equation(d26 - 3178.8900000000003*x[0] >= -11327287)
    m.Equation(-d3 >= -1053.6667)
    m.Equation(-d7 >= -35.03)
    m.Equation(-d8 >= -665.585)
    m.Equation(-d13 >= -584.463)
    m.Equation(-x[0] - d14 >= -265.916)
    m.Equation(-d18 >= -7.046)
    m.Equation(-d17 >= -0.222)
    m.Equation(-(0.321*x[1]) - 0.321*x[2] - d27 >= -260.01239999999996)
    m.Equation(-(1.71*x[0]) - d16 >= -1286.105)
    m.Equation(-(1.71*x[0]) - d11 >= -1444.046)
    m.Equation(-(0.016349860428020738*x[0]) - d25 >= -537.141)
    m.Equation(-(1.70145*x[0]) - d23 >= -1249.0390000000002)
    m.Equation(-(64.4*x[1]) - 58.4*x[2] - d29 >= -23221.086)
    m.Equation(-d31 >= -0.386)
    m.Equation(-(68.05799999999999*x[0]) - d32 >= 87920)
    m.Equation(3178.8900000000003*x[0] - d26 >= 1983892)
    m.Equation(d8 - 0.38888888888888895*d13 >= 0)
    m.Equation(-(3496*d3/d20) >= -21)
    m.Equation(62212/d33 - x[1] - x[2] >= 152.2)
    m.Equation(1.5*x[1] - x[2] >= 0)
    m.Equation(x[1] + x[2] >= 171.5)
    m.Equation(-x[1] - x[2] >= -363.63)
    m.Equation(x[0] >= 704.4148)
    m.Equation(x[0] <= 906.3855)
    m.Equation(x[1] >= 68.6)
    m.Equation(x[1] <= 288.88)
    m.Equation(x[2] >= 0)
    m.Equation(x[2] <= 134.75)
    m.Equation(x[3] >= 193)
    m.Equation(x[3] <= 287.0966)
    m.Equation(x[4] >= 25)
    m.Equation(x[4] <= 84.1988)
    m.Minimize(0.0025245992537394654*x[0] + 0.0075348*x[1] + 0.0068328*x[2] + 1.502e-06*d32 + 0.000117*d29
        - 5.843e-07*d26 + 0.0321*d25 + 2.358e-05*d23 + 0.004324*d13 + 0.0001*d35/d34 + 37.48*d3/d20 - 7.30631932)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
