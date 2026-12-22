"""eq6_1

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  76 variables (0 integer), 60 equations, 60 slacks
Model:        16 variables, 60 constraints (0 equalities), 32 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; nonlinear constraints; functions: sqrt
Reference:    670.6941104, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       eq6_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-18.999999, ub=18.999999) for _ in range(16)]
    m.Equation(-m.sqrt((x[0] - x[1])**2 + (x[8] - x[9])**2) <= -2.995353)
    m.Equation(-m.sqrt((x[0] - x[2])**2 + (x[8] - x[10])**2) <= -2.532248)
    m.Equation(-m.sqrt((x[0] - x[3])**2 + (x[8] - x[11])**2) <= -2.638959)
    m.Equation(-m.sqrt((x[0] - x[4])**2 + (x[8] - x[12])**2) <= -2.638959)
    m.Equation(-m.sqrt((x[0] - x[5])**2 + (x[8] - x[13])**2) <= -2.121321)
    m.Equation(-m.sqrt((x[0] - x[6])**2 + (x[8] - x[14])**2) <= -1.914214)
    m.Equation(-m.sqrt((x[0] - x[7])**2 + (x[8] - x[15])**2) <= -2.828428)
    m.Equation(-m.sqrt((x[1] - x[2])**2 + (x[9] - x[10])**2) <= -2.699173)
    m.Equation(-m.sqrt((x[1] - x[3])**2 + (x[9] - x[11])**2) <= -2.805884)
    m.Equation(-m.sqrt((x[1] - x[4])**2 + (x[9] - x[12])**2) <= -2.805884)
    m.Equation(-m.sqrt((x[1] - x[5])**2 + (x[9] - x[13])**2) <= -2.288246)
    m.Equation(-m.sqrt((x[1] - x[6])**2 + (x[9] - x[14])**2) <= -2.081139)
    m.Equation(-m.sqrt((x[1] - x[7])**2 + (x[9] - x[15])**2) <= -2.995353)
    m.Equation(-m.sqrt((x[2] - x[3])**2 + (x[10] - x[11])**2) <= -2.342779)
    m.Equation(-m.sqrt((x[2] - x[4])**2 + (x[10] - x[12])**2) <= -2.342779)
    m.Equation(-m.sqrt((x[2] - x[5])**2 + (x[10] - x[13])**2) <= -1.825141)
    m.Equation(-m.sqrt((x[2] - x[6])**2 + (x[10] - x[14])**2) <= -1.618034)
    m.Equation(-m.sqrt((x[2] - x[7])**2 + (x[10] - x[15])**2) <= -2.532248)
    m.Equation(-m.sqrt((x[3] - x[4])**2 + (x[11] - x[12])**2) <= -2.44949)
    m.Equation(-m.sqrt((x[3] - x[5])**2 + (x[11] - x[13])**2) <= -1.931852)
    m.Equation(-m.sqrt((x[3] - x[6])**2 + (x[11] - x[14])**2) <= -1.724745)
    m.Equation(-m.sqrt((x[3] - x[7])**2 + (x[11] - x[15])**2) <= -2.638959)
    m.Equation(-m.sqrt((x[4] - x[5])**2 + (x[12] - x[13])**2) <= -1.931852)
    m.Equation(-m.sqrt((x[4] - x[6])**2 + (x[12] - x[14])**2) <= -1.724745)
    m.Equation(-m.sqrt((x[4] - x[7])**2 + (x[12] - x[15])**2) <= -2.638959)
    m.Equation(-m.sqrt((x[5] - x[6])**2 + (x[13] - x[14])**2) <= -1.207107)
    m.Equation(-m.sqrt((x[5] - x[7])**2 + (x[13] - x[15])**2) <= -2.121321)
    m.Equation(-m.sqrt((x[6] - x[7])**2 + (x[14] - x[15])**2) <= -1.914214)
    m.Equation(-x[0] <= 1.210786)
    m.Equation(-x[1] <= 1.043861)
    m.Equation(-x[2] <= 1.506966)
    m.Equation(-x[3] <= 1.400255)
    m.Equation(-x[4] <= 1.400255)
    m.Equation(-x[5] <= 1.917893)
    m.Equation(-x[6] <= 2.125)
    m.Equation(-x[7] <= 1.210786)
    m.Equation(x[0] <= 1.210786)
    m.Equation(x[1] <= 1.043861)
    m.Equation(x[2] <= 1.506966)
    m.Equation(x[3] <= 1.400255)
    m.Equation(x[4] <= 1.400255)
    m.Equation(x[5] <= 1.917893)
    m.Equation(x[6] <= 2.125)
    m.Equation(x[7] <= 1.210786)
    m.Equation(-x[8] <= 3.710786)
    m.Equation(-x[9] <= 3.543861)
    m.Equation(-x[10] <= 4.006966)
    m.Equation(-x[11] <= 3.900255)
    m.Equation(-x[12] <= 3.900255)
    m.Equation(-x[13] <= 4.417893)
    m.Equation(-x[14] <= 4.625)
    m.Equation(-x[15] <= 3.710786)
    m.Equation(x[8] <= 3.710786)
    m.Equation(x[9] <= 3.543861)
    m.Equation(x[10] <= 4.006966)
    m.Equation(x[11] <= 3.900255)
    m.Equation(x[12] <= 3.900255)
    m.Equation(x[13] <= 4.417893)
    m.Equation(x[14] <= 4.625)
    m.Equation(x[15] <= 3.710786)
    m.Minimize(18*x[0]**2 - 10*(x[1]*x[0]) + 14*x[1]**2 + 18*x[8]**2 - 10*(x[9]*x[8]) + 14*x[9]**2 - 4*(x[2]*x[0])
        - 6*(x[2]*x[1]) + 10*x[2]**2 - 4*(x[10]*x[8]) - 6*(x[10]*x[9]) + 10*x[10]**2 - 8*(x[3]*x[0])
        + 23*x[3]**2 - 8*(x[11]*x[8]) + 23*x[11]**2 - 2*(x[4]*x[0]) - 4*(x[4]*x[1]) - 10*(x[4]*x[3])
        + 18*x[4]**2 - 2*(x[12]*x[8]) - 4*(x[12]*x[9]) - 10*(x[12]*x[11]) + 18*x[12]**2 - 4*(x[5]*x[1])
        - 4*(x[5]*x[3]) - 20*(x[5]*x[4]) + 20*x[5]**2 - 4*(x[13]*x[9]) - 4*(x[13]*x[11])
        - 20*(x[13]*x[12]) + 20*x[13]**2 - 12*(x[7]*x[0]) - 10*(x[7]*x[2]) - 20*(x[7]*x[3])
        - 2*(x[7]*x[5]) + 32*x[7]**2 - 12*(x[15]*x[8]) - 10*(x[15]*x[10]) - 20*(x[15]*x[11])
        - 2*(x[15]*x[13]) + 32*x[15]**2 - 4*(x[6]*x[1]) - 4*(x[6]*x[3]) - 10*(x[6]*x[5]) - 20*(x[6]*x[7])
        + 19*x[6]**2 - 4*(x[14]*x[9]) - 4*(x[14]*x[11]) - 10*(x[14]*x[13]) - 20*(x[14]*x[15])
        + 19*x[14]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
