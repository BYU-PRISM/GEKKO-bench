"""ex8_4_6

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  parameter estimation in implicit models
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 8 equations, 0 slacks
Model:        14 variables, 8 constraints (8 equalities), 8 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions: exp
              division
Reference:    0.00110489900269, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex8_4_6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.355, lb=-10, ub=10))
    x.append(m.Var(2.007, lb=-10, ub=10))
    x.append(m.Var(-4.575, lb=-10, ub=10))
    x.append(m.Var(0.015, lb=0, ub=0.5))
    x.append(m.Var(0.11, lb=0, ub=0.5))
    x.append(m.Var(0.285, lb=0, ub=0.5))
    x.append(m.Var(0.171747132, lb=0, ub=1))
    x.append(m.Var(0.843266708, lb=0, ub=1))
    x.append(m.Var(0.550375356, lb=0, ub=1))
    x.append(m.Var(0.301137904, lb=0, ub=1))
    x.append(m.Var(0.292212117, lb=0, ub=1))
    x.append(m.Var(0.224052867, lb=0, ub=1))
    x.append(m.Var(0.349830504, lb=0, ub=1))
    x.append(m.Var(0.856270347, lb=0, ub=1))
    m.Equation(x[0]*m.exp(-(4*x[3])) - x[6] + x[1]*m.exp(-(4*x[4])) + x[2]*m.exp(-(4*x[5])) == 0)
    m.Equation(x[0]*m.exp(-(8*x[3])) - x[7] + x[1]*m.exp(-(8*x[4])) + x[2]*m.exp(-(8*x[5])) == 0)
    m.Equation(x[0]*m.exp(-(12*x[3])) - x[8] + x[1]*m.exp(-(12*x[4])) + x[2]*m.exp(-(12*x[5])) == 0)
    m.Equation(x[0]*m.exp(-(24*x[3])) - x[9] + x[1]*m.exp(-(24*x[4])) + x[2]*m.exp(-(24*x[5])) == 0)
    m.Equation(x[0]*m.exp(-(48*x[3])) - x[10] + x[1]*m.exp(-(48*x[4])) + x[2]*m.exp(-(48*x[5])) == 0)
    m.Equation(x[0]*m.exp(-(72*x[3])) - x[11] + x[1]*m.exp(-(72*x[4])) + x[2]*m.exp(-(72*x[5])) == 0)
    m.Equation(x[0]*m.exp(-(94*x[3])) - x[12] + x[1]*m.exp(-(94*x[4])) + x[2]*m.exp(-(94*x[5])) == 0)
    m.Equation(x[0]*m.exp(-(118*x[3])) - x[13] + x[1]*m.exp(-(118*x[4])) + x[2]*m.exp(-(118*x[5])) == 0)
    m.Minimize(((x[6] - 0.1622)/x[6])**2 + ((x[7] - 0.6791)/x[7])**2 + ((x[8] - 0.679)/x[8])**2
        + ((x[9] - 0.3875)/x[9])**2 + ((x[10] - 0.1822)/x[10])**2 + ((x[11] - 0.1249)/x[11])**2
        + ((x[12] - 0.0857)/x[12])**2 + ((x[13] - 0.0616)/x[13])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
