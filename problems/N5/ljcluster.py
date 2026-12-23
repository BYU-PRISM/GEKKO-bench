"""ljcluster

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  Lennard-Jones atomic cluster
Type:         NLP, minimize
Solver size:  20 variables (0 integer), 0 equations, 0 slacks
Model:        20 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: sqrt powers
Reference:    -17.835351744, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       ljcluster.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(2)]
    x += [m.Var(2) for _ in range(2)]
    x += [m.Var(3) for _ in range(2)]
    x += [m.Var(4) for _ in range(2)]
    x += [m.Var(5) for _ in range(2)]
    x += [m.Var(6) for _ in range(2)]
    x += [m.Var(7) for _ in range(2)]
    x += [m.Var(8) for _ in range(2)]
    x += [m.Var(9) for _ in range(2)]
    x += [m.Var(10) for _ in range(2)]
    d0 = m.Intermediate(m.sqrt((x[2] - x[0])**2 + (x[3] - x[1])**2))
    d1 = m.Intermediate(m.sqrt((x[4] - x[0])**2 + (x[5] - x[1])**2))
    d2 = m.Intermediate(m.sqrt((x[4] - x[2])**2 + (x[5] - x[3])**2))
    d3 = m.Intermediate(m.sqrt((x[6] - x[0])**2 + (x[7] - x[1])**2))
    d4 = m.Intermediate(m.sqrt((x[6] - x[2])**2 + (x[7] - x[3])**2))
    d5 = m.Intermediate(m.sqrt((x[6] - x[4])**2 + (x[7] - x[5])**2))
    d6 = m.Intermediate(m.sqrt((x[8] - x[0])**2 + (x[9] - x[1])**2))
    d7 = m.Intermediate(m.sqrt((x[8] - x[2])**2 + (x[9] - x[3])**2))
    d8 = m.Intermediate(m.sqrt((x[8] - x[4])**2 + (x[9] - x[5])**2))
    d9 = m.Intermediate(m.sqrt((x[8] - x[6])**2 + (x[9] - x[7])**2))
    d10 = m.Intermediate(m.sqrt((x[10] - x[0])**2 + (x[11] - x[1])**2))
    d11 = m.Intermediate(m.sqrt((x[10] - x[2])**2 + (x[11] - x[3])**2))
    d12 = m.Intermediate(m.sqrt((x[10] - x[4])**2 + (x[11] - x[5])**2))
    d13 = m.Intermediate(m.sqrt((x[10] - x[6])**2 + (x[11] - x[7])**2))
    d14 = m.Intermediate(m.sqrt((x[10] - x[8])**2 + (x[11] - x[9])**2))
    d15 = m.Intermediate(m.sqrt((x[12] - x[0])**2 + (x[13] - x[1])**2))
    d16 = m.Intermediate(m.sqrt((x[12] - x[2])**2 + (x[13] - x[3])**2))
    d17 = m.Intermediate(m.sqrt((x[12] - x[4])**2 + (x[13] - x[5])**2))
    d18 = m.Intermediate(m.sqrt((x[12] - x[6])**2 + (x[13] - x[7])**2))
    d19 = m.Intermediate(m.sqrt((x[12] - x[8])**2 + (x[13] - x[9])**2))
    d20 = m.Intermediate(m.sqrt((x[12] - x[10])**2 + (x[13] - x[11])**2))
    d21 = m.Intermediate(m.sqrt((x[14] - x[0])**2 + (x[15] - x[1])**2))
    d22 = m.Intermediate(m.sqrt((x[14] - x[2])**2 + (x[15] - x[3])**2))
    d23 = m.Intermediate(m.sqrt((x[14] - x[4])**2 + (x[15] - x[5])**2))
    d24 = m.Intermediate(m.sqrt((x[14] - x[6])**2 + (x[15] - x[7])**2))
    d25 = m.Intermediate(m.sqrt((x[14] - x[8])**2 + (x[15] - x[9])**2))
    d26 = m.Intermediate(m.sqrt((x[14] - x[10])**2 + (x[15] - x[11])**2))
    d27 = m.Intermediate(m.sqrt((x[14] - x[12])**2 + (x[15] - x[13])**2))
    d28 = m.Intermediate(m.sqrt((x[16] - x[0])**2 + (x[17] - x[1])**2))
    d29 = m.Intermediate(m.sqrt((x[16] - x[2])**2 + (x[17] - x[3])**2))
    d30 = m.Intermediate(m.sqrt((x[16] - x[4])**2 + (x[17] - x[5])**2))
    d31 = m.Intermediate(m.sqrt((x[16] - x[6])**2 + (x[17] - x[7])**2))
    d32 = m.Intermediate(m.sqrt((x[16] - x[8])**2 + (x[17] - x[9])**2))
    d33 = m.Intermediate(m.sqrt((x[16] - x[10])**2 + (x[17] - x[11])**2))
    d34 = m.Intermediate(m.sqrt((x[16] - x[12])**2 + (x[17] - x[13])**2))
    d35 = m.Intermediate(m.sqrt((x[16] - x[14])**2 + (x[17] - x[15])**2))
    d36 = m.Intermediate(m.sqrt((x[18] - x[0])**2 + (x[19] - x[1])**2))
    d37 = m.Intermediate(m.sqrt((x[18] - x[2])**2 + (x[19] - x[3])**2))
    d38 = m.Intermediate(m.sqrt((x[18] - x[4])**2 + (x[19] - x[5])**2))
    d39 = m.Intermediate(m.sqrt((x[18] - x[6])**2 + (x[19] - x[7])**2))
    d40 = m.Intermediate(m.sqrt((x[18] - x[8])**2 + (x[19] - x[9])**2))
    d41 = m.Intermediate(m.sqrt((x[18] - x[10])**2 + (x[19] - x[11])**2))
    d42 = m.Intermediate(m.sqrt((x[18] - x[12])**2 + (x[19] - x[13])**2))
    d43 = m.Intermediate(m.sqrt((x[18] - x[14])**2 + (x[19] - x[15])**2))
    d44 = m.Intermediate(m.sqrt((x[18] - x[16])**2 + (x[19] - x[17])**2))
    t0 = m.Intermediate(d0**(-12) - 2*d0**(-6) + d1**(-12) - 2*d1**(-6) + d2**(-12) - 2*d2**(-6) + d3**(-12) - 2*d3**(-6)
        + d4**(-12) - 2*d4**(-6) + d5**(-12) - 2*d5**(-6) + d6**(-12) - 2*d6**(-6) + d7**(-12)
        - 2*d7**(-6) + d8**(-12) - 2*d8**(-6) + d9**(-12) - 2*d9**(-6) + d10**(-12) - 2*d10**(-6)
        + d11**(-12) - 2*d11**(-6) + d12**(-12) - 2*d12**(-6) + d13**(-12) - 2*d13**(-6) + d14**(-12)
        - 2*d14**(-6) + d15**(-12) - 2*d15**(-6) + d16**(-12) - 2*d16**(-6) + d17**(-12) - 2*d17**(-6)
        + d18**(-12) - 2*d18**(-6) + d19**(-12) - 2*d19**(-6) + d20**(-12) - 2*d20**(-6) + d21**(-12)
        - 2*d21**(-6) + d22**(-12) - 2*d22**(-6) + d23**(-12) - 2*d23**(-6) + d24**(-12) - 2*d24**(-6)
        + d25**(-12) - 2*d25**(-6) + d26**(-12) - 2*d26**(-6) + d27**(-12) - 2*d27**(-6) + d28**(-12)
        - 2*d28**(-6) + d29**(-12) - 2*d29**(-6) + d30**(-12) - 2*d30**(-6) + d31**(-12) - 2*d31**(-6)
        + d32**(-12) - 2*d32**(-6) + d33**(-12) - 2*d33**(-6) + d34**(-12) - 2*d34**(-6) + d35**(-12)
        - 2*d35**(-6) + d36**(-12) - 2*d36**(-6) + d37**(-12) - 2*d37**(-6) + d38**(-12) - 2*d38**(-6)
        + d39**(-12) - 2*d39**(-6))
    t1 = m.Intermediate(d40**(-12) - 2*d40**(-6) + d41**(-12) - 2*d41**(-6) + d42**(-12) - 2*d42**(-6) + d43**(-12)
        - 2*d43**(-6) + d44**(-12) - 2*d44**(-6))
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
