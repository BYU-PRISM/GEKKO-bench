"""biggs3

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Biggs EXP problem in 3 variables
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 0 slacks
Model:        6 variables, 3 constraints (3 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: exp
Reference:    1.3024988585e-26, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       biggs3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x.append(m.Var(2))
    x += [m.Var(1) for _ in range(2)]
    x.append(m.Var(4))
    x.append(m.Var(3))
    m.Equation(x[2] == 1)
    m.Equation(x[4] == 4)
    m.Equation(x[5] == 3)
    m.Minimize((x[2]*m.exp(-(0.1*x[0])) - x[3]*m.exp(-(0.1*x[1])) + x[5]*m.exp(-(0.1*x[4])) - 1.0764003502856656)**2
        + (x[2]*m.exp(-(0.2*x[0])) - x[3]*m.exp(-(0.2*x[1])) + x[5]*m.exp(-(0.2*x[4])) - 1.490041229246583)**2
        + (x[2]*m.exp(-(0.30000000000000004*x[0])) - x[3]*m.exp(-(0.30000000000000004*x[1]))
        + x[5]*m.exp(-(0.30000000000000004*x[4])) - 1.3954655145790043)**2
        + (x[2]*m.exp(-(0.4*x[0])) - x[3]*m.exp(-(0.4*x[1])) + x[5]*m.exp(-(0.4*x[4])) - 1.1844314055759346)**2
        + (x[2]*m.exp(-(0.5*x[0])) - x[3]*m.exp(-(0.5*x[1])) + x[5]*m.exp(-(0.5*x[4])) - 0.9788467744270442)**2
        + (x[2]*m.exp(-(0.6000000000000001*x[0])) - x[3]*m.exp(-(0.6000000000000001*x[1]))
        + x[5]*m.exp(-(0.6000000000000001*x[4])) - 0.8085717350789321)**2
        + (x[2]*m.exp(-(0.7000000000000001*x[0])) - x[3]*m.exp(-(0.7000000000000001*x[1]))
        + x[5]*m.exp(-(0.7000000000000001*x[4])) - 0.6744560818392907)**2
        + (x[2]*m.exp(-(0.8*x[0])) - x[3]*m.exp(-(0.8*x[1])) + x[5]*m.exp(-(0.8*x[4])) - 0.5699382629128076)**2
        + (x[2]*m.exp(-(0.9*x[0])) - x[3]*m.exp(-(0.9*x[1])) + x[5]*m.exp(-(0.9*x[4])) - 0.48792377806204335)**2
        + (x[2]*m.exp(-x[0]) - x[3]*m.exp(-x[1]) + x[5]*m.exp(-x[4]) - 0.4225993581888325)**2
        + (x[2]*m.exp(-(1.1*x[0])) - x[3]*m.exp(-(1.1*x[1])) + x[5]*m.exp(-(1.1*x[4])) - 0.3696195949033336)**2
        + (x[2]*m.exp(-(1.2000000000000002*x[0])) - x[3]*m.exp(-(1.2000000000000002*x[1]))
        + x[5]*m.exp(-(1.2000000000000002*x[4])) - 0.3258527319974954)**2
        + (x[2]*m.exp(-(1.3*x[0])) - x[3]*m.exp(-(1.3*x[1])) + x[5]*m.exp(-(1.3*x[4])) - 0.28907018464926004)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
