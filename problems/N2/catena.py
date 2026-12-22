"""catena

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The classical problem of the hanging catenary. Here the catenary consists of N+1 beams of length
              BL, with the first beam fixed at the origin and the final bean fixed at
Type:         NLP, minimize
Solver size:  32 variables (0 integer), 11 equations, 0 slacks
Model:        32 variables, 11 constraints (11 equalities), 11 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -23077.7463004, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       catena.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.6))
    x.append(m.Var(1.2))
    x.append(m.Var(1.7999999999999998))
    x.append(m.Var(2.4))
    x.append(m.Var(3))
    x.append(m.Var(3.5999999999999996))
    x.append(m.Var(4.199999999999999))
    x.append(m.Var(4.8))
    x.append(m.Var(5.3999999999999995))
    x.append(m.Var(6))
    x.append(m.Var(-0.6))
    x.append(m.Var(-1.2))
    x.append(m.Var(-1.7999999999999998))
    x.append(m.Var(-2.4))
    x.append(m.Var(-3))
    x.append(m.Var(-3.5999999999999996))
    x.append(m.Var(-4.199999999999999))
    x.append(m.Var(-4.8))
    x.append(m.Var(-5.3999999999999995))
    x.append(m.Var(-6))
    x.append(m.Var(-6.6))
    x += [m.Var(0) for _ in range(11)]
    m.Equation(x[0]**2 + x[10]**2 + x[21]**2 == 1)
    m.Equation((x[1] - x[0])**2 + (x[11] - x[10])**2 + (x[22] - x[21])**2 == 1)
    m.Equation((x[2] - x[1])**2 + (x[12] - x[11])**2 + (x[23] - x[22])**2 == 1)
    m.Equation((x[3] - x[2])**2 + (x[13] - x[12])**2 + (x[24] - x[23])**2 == 1)
    m.Equation((x[4] - x[3])**2 + (x[14] - x[13])**2 + (x[25] - x[24])**2 == 1)
    m.Equation((x[5] - x[4])**2 + (x[15] - x[14])**2 + (x[26] - x[25])**2 == 1)
    m.Equation((x[6] - x[5])**2 + (x[16] - x[15])**2 + (x[27] - x[26])**2 == 1)
    m.Equation((x[7] - x[6])**2 + (x[17] - x[16])**2 + (x[28] - x[27])**2 == 1)
    m.Equation((x[8] - x[7])**2 + (x[18] - x[17])**2 + (x[29] - x[28])**2 == 1)
    m.Equation((x[9] - x[8])**2 + (x[19] - x[18])**2 + (x[30] - x[29])**2 == 1)
    m.Equation((6.6 - x[9])**2 + (x[20] - x[19])**2 + (x[31] - x[30])**2 == 1)
    m.Minimize(445.90909090909093*x[10] + 445.90909090909093*x[11] + 445.90909090909093*x[12]
        + 445.90909090909093*x[13] + 445.90909090909093*x[14] + 445.90909090909093*x[15]
        + 445.90909090909093*x[16] + 445.90909090909093*x[17] + 445.90909090909093*x[18]
        + 445.90909090909093*x[19] + 222.95454545454547*x[20])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
