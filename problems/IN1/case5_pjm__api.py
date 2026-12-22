"""case5_pjm__api

Set:          IN1, PGLib-OPF, AC power flow
Application:  AC optimal power flow, case5_pjm__api
Type:         NLP, minimize
Solver size:  62 variables (0 integer), 53 equations, 12 slacks
Model:        44 variables, 53 constraints (41 equalities), 76 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions:
              trigonometric; two-sided rows
Reference:    78949.9082608, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       pglib_opf_case5_pjm__api.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(5)]
    x.append(m.Var(0, lb=-4, ub=4))
    x += [m.Var(0, lb=-4.26, ub=4.26) for _ in range(4)]
    x.append(m.Var(0, lb=-2.4, ub=2.4))
    x += [m.Var(1, lb=0.9, ub=1.1) for _ in range(5)]
    x.append(m.Var(0, lb=-4, ub=4))
    x += [m.Var(0, lb=-4.26, ub=4.26) for _ in range(4)]
    x.append(m.Var(0, lb=-2.4, ub=2.4))
    x.append(m.Var(0, lb=-4, ub=4))
    x += [m.Var(0, lb=-4.26, ub=4.26) for _ in range(4)]
    x.append(m.Var(0, lb=-2.4, ub=2.4))
    x.append(m.Var(0, lb=-4, ub=4))
    x += [m.Var(0, lb=-4.26, ub=4.26) for _ in range(4)]
    x.append(m.Var(0, lb=-2.4, ub=2.4))
    x.append(m.Var(0, lb=0, ub=3.58))
    x.append(m.Var(0, lb=0, ub=3.74))
    x.append(m.Var(0, lb=0, ub=11.5))
    x.append(m.Var(0, lb=0, ub=10.67))
    x.append(m.Var(0, lb=0, ub=0.01))
    x.append(m.Var(0, lb=-1.79, ub=1.79))
    x.append(m.Var(0, lb=-1.87, ub=1.87))
    x.append(m.Var(0, lb=-5.75, ub=5.75))
    x.append(m.Var(0, lb=-5.34, ub=5.34))
    x.append(m.Var(0, lb=-4.5, ub=4.5))
    m.Equation(x[5] - 3.523484020999965*x[11]**2 + 3.523484020999965*(x[11]*x[12]*m.cos(x[0] - x[1]))
        - 35.234840209999646*(x[11]*x[12]*m.sin(x[0] - x[1])) == 0)
    m.Equation(x[16] - 35.231280209999646*x[11]**2 + 35.234840209999646*(x[11]*x[12]*m.cos(x[0] - x[1]))
        + 3.523484020999965*(x[11]*x[12]*m.sin(x[0] - x[1])) == 0)
    m.Equation(x[22] - 3.523484020999965*x[12]**2 + 3.523484020999965*(x[12]*x[11]*m.cos(x[0] - x[1]))
        + 35.234840209999646*(x[12]*x[11]*m.sin(x[0] - x[1])) == 0)
    m.Equation(x[28] - 35.231280209999646*x[12]**2 + 35.234840209999646*(x[12]*x[11]*m.cos(x[0] - x[1]))
        - 3.523484020999965*(x[12]*x[11]*m.sin(x[0] - x[1])) == 0)
    m.Equation(x[6] - 3.2569046378322044*x[11]**2 + 3.2569046378322044*(x[11]*x[14]*m.cos(x[0] - x[3]))
        - 32.56904637832204*(x[11]*x[14]*m.sin(x[0] - x[3])) == 0)
    m.Equation(x[17] - 32.56575637832204*x[11]**2 + 32.56904637832204*(x[11]*x[14]*m.cos(x[0] - x[3]))
        + 3.2569046378322044*(x[11]*x[14]*m.sin(x[0] - x[3])) == 0)
    m.Equation(x[23] - 3.2569046378322044*x[14]**2 + 3.2569046378322044*(x[14]*x[11]*m.cos(x[0] - x[3]))
        + 32.56904637832204*(x[14]*x[11]*m.sin(x[0] - x[3])) == 0)
    m.Equation(x[29] - 32.56575637832204*x[14]**2 + 32.56904637832204*(x[14]*x[11]*m.cos(x[0] - x[3]))
        - 3.2569046378322044*(x[14]*x[11]*m.sin(x[0] - x[3])) == 0)
    m.Equation(x[7] - 15.470297029702971*x[11]**2 + 15.470297029702971*(x[11]*x[15]*m.cos(x[0] - x[4]))
        - 154.7029702970297*(x[11]*x[15]*m.sin(x[0] - x[4])) == 0)
    m.Equation(x[18] - 154.68734029702972*x[11]**2 + 154.7029702970297*(x[11]*x[15]*m.cos(x[0] - x[4]))
        + 15.470297029702971*(x[11]*x[15]*m.sin(x[0] - x[4])) == 0)
    m.Equation(x[24] - 15.470297029702971*x[15]**2 + 15.470297029702971*(x[15]*x[11]*m.cos(x[0] - x[4]))
        + 154.7029702970297*(x[15]*x[11]*m.sin(x[0] - x[4])) == 0)
    m.Equation(x[30] - 154.68734029702972*x[15]**2 + 154.7029702970297*(x[15]*x[11]*m.cos(x[0] - x[4]))
        - 15.470297029702971*(x[15]*x[11]*m.sin(x[0] - x[4])) == 0)
    m.Equation(x[8] - 9.167583425009166*x[12]**2 + 9.167583425009166*(x[12]*x[13]*m.cos(x[1] - x[2]))
        - 91.67583425009167*(x[12]*x[13]*m.sin(x[1] - x[2])) == 0)
    m.Equation(x[19] - 91.66657425009167*x[12]**2 + 91.67583425009167*(x[12]*x[13]*m.cos(x[1] - x[2]))
        + 9.167583425009166*(x[12]*x[13]*m.sin(x[1] - x[2])) == 0)
    m.Equation(x[25] - 9.167583425009166*x[13]**2 + 9.167583425009166*(x[13]*x[12]*m.cos(x[1] - x[2]))
        + 91.67583425009167*(x[13]*x[12]*m.sin(x[1] - x[2])) == 0)
    m.Equation(x[31] - 91.66657425009167*x[13]**2 + 91.67583425009167*(x[13]*x[12]*m.cos(x[1] - x[2]))
        - 9.167583425009166*(x[13]*x[12]*m.sin(x[1] - x[2])) == 0)
    m.Equation(x[9] - 3.3336667000033335*x[13]**2 + 3.3336667000033335*(x[13]*x[14]*m.cos(x[2] - x[3]))
        - 33.33666700003334*(x[13]*x[14]*m.sin(x[2] - x[3])) == 0)
    m.Equation(x[20] - 33.33329700003334*x[13]**2 + 33.33666700003334*(x[13]*x[14]*m.cos(x[2] - x[3]))
        + 3.3336667000033335*(x[13]*x[14]*m.sin(x[2] - x[3])) == 0)
    m.Equation(x[26] - 3.3336667000033335*x[14]**2 + 3.3336667000033335*(x[14]*x[13]*m.cos(x[2] - x[3]))
        + 33.33666700003334*(x[14]*x[13]*m.sin(x[2] - x[3])) == 0)
    m.Equation(x[32] - 33.33329700003334*x[14]**2 + 33.33666700003334*(x[14]*x[13]*m.cos(x[2] - x[3]))
        - 3.3336667000033335*(x[14]*x[13]*m.sin(x[2] - x[3])) == 0)
    m.Equation(x[10] - 3.3336667000033335*x[14]**2 + 3.3336667000033335*(x[14]*x[15]*m.cos(x[3] - x[4]))
        - 33.33666700003334*(x[14]*x[15]*m.sin(x[3] - x[4])) == 0)
    m.Equation(x[21] - 33.33329700003334*x[14]**2 + 33.33666700003334*(x[14]*x[15]*m.cos(x[3] - x[4]))
        + 3.3336667000033335*(x[14]*x[15]*m.sin(x[3] - x[4])) == 0)
    m.Equation(x[27] - 3.3336667000033335*x[15]**2 + 3.3336667000033335*(x[15]*x[14]*m.cos(x[3] - x[4]))
        + 33.33666700003334*(x[15]*x[14]*m.sin(x[3] - x[4])) == 0)
    m.Equation(x[33] - 33.33329700003334*x[15]**2 + 33.33666700003334*(x[15]*x[14]*m.cos(x[3] - x[4]))
        - 3.3336667000033335*(x[15]*x[14]*m.sin(x[3] - x[4])) == 0)
    m.Equation(x[5]**2 + x[16]**2 <= 16)
    m.Equation(x[22]**2 + x[28]**2 <= 16)
    m.Equation(x[6]**2 + x[17]**2 <= 18.147599999999997)
    m.Equation(x[23]**2 + x[29]**2 <= 18.147599999999997)
    m.Equation(x[7]**2 + x[18]**2 <= 18.147599999999997)
    m.Equation(x[24]**2 + x[30]**2 <= 18.147599999999997)
    m.Equation(x[8]**2 + x[19]**2 <= 18.147599999999997)
    m.Equation(x[25]**2 + x[31]**2 <= 18.147599999999997)
    m.Equation(x[9]**2 + x[20]**2 <= 18.147599999999997)
    m.Equation(x[26]**2 + x[32]**2 <= 18.147599999999997)
    m.Equation(x[10]**2 + x[21]**2 <= 5.76)
    m.Equation(x[27]**2 + x[33]**2 <= 5.76)
    m.Equation(x[3] == 0)
    r0 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r0 == x[0] - x[1])
    r1 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r1 == x[0] - x[3])
    r2 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r2 == x[0] - x[4])
    r3 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r3 == x[1] - x[2])
    r4 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r4 == x[2] - x[3])
    r5 = m.Var(0, lb=-0.5235987755982988, ub=0.5235987755982988)
    m.Equation(r5 == x[3] - x[4])
    m.Equation(x[5] + x[6] + x[7] - x[34] - x[35] == 0)
    m.Equation(x[8] + x[22] == -8.0609)
    m.Equation(x[9] + x[25] - x[36] == -8.0609)
    m.Equation(x[10] + x[23] + x[26] - x[37] == -10.7478)
    m.Equation(x[24] + x[27] - x[38] == 0)
    m.Equation(x[16] + x[17] + x[18] - x[39] - x[40] == 0)
    m.Equation(x[19] + x[28] == -0.9861)
    m.Equation(x[20] + x[31] - x[41] == -0.9861)
    m.Equation(x[21] + x[29] + x[32] - x[42] == -1.3147)
    m.Equation(x[30] + x[33] - x[43] == 0)
    m.Minimize(1400*x[34] + 1500*x[35] + 3000*x[36] + 4000*x[37] + 1000*x[38])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
