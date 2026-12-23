"""eigminc

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Find the smallest eigenvalue of a symmetrix matrix. The problem is, given a symmetric matrix A,
              to find a unit vector q and scalar d such that A q = d q for which d is
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 22 equations, 0 slacks
Model:        22 variables, 22 constraints (22 equalities), 61 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -1.0000000001, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       eigminc.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0.2182178902359924, lb=-1, ub=1) for _ in range(21)]
    m.Equation(x[1]*x[1] + x[2]*x[2] + x[3]*x[3] + x[4]*x[4] + x[5]*x[5] + x[6]*x[6] + x[7]*x[7] + x[8]*x[8]
        + x[9]*x[9] + x[10]*x[10] + x[11]*x[11] + x[12]*x[12] + x[13]*x[13] + x[14]*x[14] + x[15]*x[15]
        + x[16]*x[16] + x[17]*x[17] + x[18]*x[18] + x[19]*x[19] + x[20]*x[20] + x[21]*x[21] == 1)
    m.Equation(x[1]*x[0] - 10*x[1] - x[2] == 0)
    m.Equation(x[2]*x[0] - x[1] - 9*x[2] - x[3] == 0)
    m.Equation(x[3]*x[0] - x[2] - 8*x[3] - x[4] == 0)
    m.Equation(x[4]*x[0] - x[3] - 7*x[4] - x[5] == 0)
    m.Equation(x[5]*x[0] - x[4] - 6*x[5] - x[6] == 0)
    m.Equation(x[6]*x[0] - x[5] - 5*x[6] - x[7] == 0)
    m.Equation(x[7]*x[0] - x[6] - 4*x[7] - x[8] == 0)
    m.Equation(x[8]*x[0] - x[7] - 3*x[8] - x[9] == 0)
    m.Equation(x[9]*x[0] - x[8] - 2*x[9] - x[10] == 0)
    m.Equation(x[10]*x[0] - x[9] - x[10] - x[11] == 0)
    m.Equation(x[11]*x[0] - x[10] - x[12] == 0)
    m.Equation(x[12] - x[11] - x[13] + x[12]*x[0] == 0)
    m.Equation(2*x[13] - x[12] - x[14] + x[13]*x[0] == 0)
    m.Equation(3*x[14] - x[13] - x[15] + x[14]*x[0] == 0)
    m.Equation(4*x[15] - x[14] - x[16] + x[15]*x[0] == 0)
    m.Equation(5*x[16] - x[15] - x[17] + x[16]*x[0] == 0)
    m.Equation(6*x[17] - x[16] - x[18] + x[17]*x[0] == 0)
    m.Equation(7*x[18] - x[17] - x[19] + x[18]*x[0] == 0)
    m.Equation(8*x[19] - x[18] - x[20] + x[19]*x[0] == 0)
    m.Equation(9*x[20] - x[19] - x[21] + x[20]*x[0] == 0)
    m.Equation(10*x[21] - x[20] + x[21]*x[0] == 0)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
