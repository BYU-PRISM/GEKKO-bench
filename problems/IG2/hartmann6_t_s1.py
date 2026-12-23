"""hartmann6_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: hartmann6
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 0 equations, 0 slacks
Model:        6 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp
Reference:    -3.32236801142, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       hartmann6_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-0.20980974353191595, lb=-0.568, ub=0.165))
    x.append(m.Var(0.4751677142277971, lb=-0.196, ub=0.598))
    x.append(m.Var(0.41922418025219566, lb=0.398, ub=1.045))
    x.append(m.Var(0.32124022407496383, lb=0.112, ub=0.778))
    x.append(m.Var(0.22254593831980252, lb=-0.064, ub=0.623))
    x.append(m.Var(0.4554128737365601, lb=0.189, ub=0.993))
    m.Minimize(-m.exp(-(10*(x[0] + 0.022799999999999987)**2) - 3*(x[1] + 0.055400000000000005)**2
        - 17*(x[2] - 0.6348999999999999)**2 - 3.5*(x[3] - 0.0354)**2 - 1.7*(x[4] - 0.5633)**2
        - 8*(x[5] - 0.8106)**2)
        - 1.2*m.exp(-(0.05*(x[0] - 0.0789)**2) - 10*(x[1] - 0.18849999999999997)**2 - 17*(x[2] - 0.9087)**2
        - 0.1*(x[3] - 0.3966)**2 - 8*(x[4] + 0.16460000000000002)**2 - 14*(x[5] - 1.2211)**2)
        - 3*m.exp(-(3*(x[0] - 0.08080000000000001)**2) - 3.5*(x[1] + 0.0799)**2 - 1.7*(x[2] - 0.4302)**2
        - 10*(x[3] - 0.3113)**2 - 17*(x[4] - 0.03970000000000001)**2 - 8*(x[5] - 0.887)**2)
        - 3.2*m.exp(-(17*(x[0] - 0.25070000000000003)**2) - 8*(x[1] - 0.6578)**2 - 0.05*(x[2] - 0.9511999999999999)**2
        - 10*(x[3] - 0.5973)**2 - 0.1*(x[4] + 0.1559)**2 - 14*(x[5] - 0.2601)**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
