"""avion2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Dassault France avion (airplane design) problem
Type:         NLP, minimize
Solver size:  49 variables (0 integer), 15 equations, 0 slacks
Model:        49 variables, 15 constraints (15 equalities), 43 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: sqrt division powers
Reference:    94680127.0155, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       avion2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(27.452, lb=10, ub=150))
    x.append(m.Var(10, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=5))
    x.append(m.Var(19.217, lb=7, ub=120))
    x.append(m.Var(1.5, lb=1.5, ub=8))
    x.append(m.Var(3.5688, lb=2, ub=20))
    x.append(m.Var(4.0696, lb=2, ub=30))
    x.append(m.Var(34.315, lb=30, ub=500))
    x.append(m.Var(5.1306, lb=0.01, ub=20))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(-0.14809, lb=-0.2, ub=-0.001))
    x.append(m.Var(0.7598, lb=0.1, ub=2))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(114.7, lb=100, ub=1000))
    x.append(m.Var(500, lb=500, ub=5000))
    x.append(m.Var(2325.6, lb=1000, ub=20000))
    x.append(m.Var(5.6788, lb=2, ub=30))
    x.append(m.Var(14197, lb=2000, ub=20000))
    x.append(m.Var(12589, lb=3000, ub=30000))
    x.append(m.Var(28394, lb=5000, ub=50000))
    x.append(m.Var(0.2, lb=0.2, ub=0.8))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(100, lb=100, ub=400))
    x.append(m.Var(15, lb=4, ub=15))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(500, lb=500, ub=10000))
    x.append(m.Var(10, lb=10, ub=50))
    x.append(m.Var(814.9, lb=250, ub=5000))
    x.append(m.Var(3140.5, lb=750, ub=15000))
    x.append(m.Var(190.85, lb=10, ub=5000))
    x.append(m.Var(1000, lb=100, ub=1000))
    x.append(m.Var(4.9367, lb=2, ub=20))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(5000, lb=500, ub=5000))
    x.append(m.Var(1, lb=1, ub=2))
    x.append(m.Var(1.5, lb=0, ub=10))
    x.append(m.Var(88.025, lb=20, ub=200))
    x.append(m.Var(1760.5, lb=500, ub=5000))
    x.append(m.Var(1, lb=1, ub=5))
    x.append(m.Var(1945, lb=250, ub=3000))
    x.append(m.Var(35, lb=35, ub=70))
    x.append(m.Var(100, lb=100, ub=3000))
    x.append(m.Var(200, lb=200, ub=400))
    x.append(m.Var(120, lb=120, ub=240))
    x.append(m.Var(700, lb=700, ub=1900))
    x += [m.Var(1, lb=1, ub=2) for _ in range(2)]
    m.Equation(x[5] - 0.13*x[0] == 0)
    m.Equation(x[3] - 0.7*x[0] == 0)
    m.Equation(x[4] - x[37] == 0)
    m.Equation(x[38] - 2*x[3] - 2*x[5] - 2*x[6] - x[7] == 0)
    m.Equation(x[39] - 20*x[38] == 0)
    m.Equation(x[20] - 2*x[18] == 0)
    m.Equation(x[29] - x[16] - x[28] == 0)
    m.Equation(x[41] - 0.137*x[18] == 0)
    m.Equation(x[42] - 35*x[36] == 0)
    m.Equation(x[43] - 0.043*x[16] == 0)
    m.Equation(x[44] - 200*x[47] == 0)
    m.Equation(x[45] - 120*x[48] == 0)
    m.Equation(x[46] - 300*x[40] == 400)
    m.Equation(0.5*x[16] - x[18] + x[19] + 660*x[36] + 95*x[47] + 70*x[48] == 380)
    m.Equation(x[26] - x[41] + x[42] + x[43] + x[44] + x[45] + x[46] == -290)
    m.Minimize((x[6] - 0.01*(x[1]*x[0]))**2 + (x[10] - (x[13] - x[12] - x[11]*x[8])/x[8]**2)**2
        + (x[12] - 2*x[9] + x[13] + 0.01*x[2]/x[8])**2 + (x[9] - 0.025*(x[12]*x[11]**2)/x[10])**2
        + (x[14] - 27.5*x[5] - 1.3*x[5]**2)**2 + (x[15] - 70*x[6] + 8.6*x[6]**2)**2
        + (x[16] + x[18]**2/24000 - 1000)**2 + (1000*x[17] - x[20]*x[21])**2
        + (x[27] + x[22] + x[29]/790 - x[26]/x[23] + x[25]*x[17] + 2)**2
        + (x[30] - 1000*x[17]/(x[24] + 20) - 12*m.sqrt(x[17]))**2 + (x[7] - 1.25*(x[0]*x[36]))**2
        + (x[0] - x[20]/x[31])**2 + (x[28] - 2.4*(x[3]*m.sqrt(x[3])*x[32])/m.sqrt(x[4]))**2
        + (x[12] - 0.785*(x[33]**2*x[17]))**2 + (x[13] - 0.785*(x[34]**2*x[17]))**2
        + (x[11] - 2*(x[27] - x[10]*x[8]**3)/(x[8]**2*(3 - x[12]*x[8])))**2
        + (x[35] - 1.15*(x[3]*(0.15*x[3] + 15)*((x[19]*x[4]/(50*(x[0]*x[32])))**1.5 + 8)))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
