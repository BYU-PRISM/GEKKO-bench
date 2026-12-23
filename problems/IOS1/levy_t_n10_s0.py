"""levy_t_n10_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: levy
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       levy_t_n10_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2.0001170335094915, lb=-10, ub=10))
    x.append(m.Var(-5.056721520174277, lb=-10, ub=10))
    x.append(m.Var(0.3605327693537692, lb=-10, ub=10))
    x.append(m.Var(-7.322692237675756, lb=-10, ub=10))
    x.append(m.Var(-0.2708475298874262, lb=-10, ub=10))
    x.append(m.Var(-8.824209817228013, lb=-10, ub=10))
    x.append(m.Var(7.849607725493971, lb=-10, ub=10))
    x.append(m.Var(-8.797384685485497, lb=-10, ub=10))
    x.append(m.Var(-9.066909652213946, lb=-10, ub=10))
    x.append(m.Var(2.7629445568317763, lb=-10, ub=10))
    m.Minimize((0.25*x[0] - 0.875)**2*(10*m.sin(0.7853981633974483*x[0] + 1.3926990816987241)**2 + 1)
        + (0.25*x[1] + 0.5)**2*(10*m.sin(0.7853981633974483*x[1] + 5.71238898038469)**2 + 1)
        + (0.25*x[2] - 0.625)**2*(10*m.sin(0.7853981633974483*x[2] + 2.1780972450961724)**2 + 1)
        + (0.25*x[3] - 1.25)**2*(10*m.sin(0.7853981633974483*x[3] + 0.21460183660255172)**2 + 1)
        + (0.25*x[4])**2*(10*m.sin(0.7853981633974483*x[4] + 4.141592653589793)**2 + 1)
        + (0.25*x[5] - 0.375)**2*(10*m.sin(0.7853981633974483*x[5] + 2.9634954084936207)**2 + 1)
        + (0.25*x[6] + 0.875)**2*(10*m.sin(0.7853981633974483*x[6] + 6.890486225480862)**2 + 1)
        + (0.25*x[7] - 1.125)**2*(10*m.sin(0.7853981633974483*x[7] + 0.6073009183012759)**2 + 1)
        + (0.25*x[8] + 0.25)**2*(10*m.sin(0.7853981633974483*x[8] + 4.926990816987241)**2 + 1)
        + m.sin(3.141592653589793*(0.25*x[0] + 0.125))**2
        + (0.25*x[9] - 0.5)**2*(m.sin(6.283185307179586*(0.25*x[9] + 0.5))**2 + 1))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
