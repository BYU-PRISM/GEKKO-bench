"""ex8_4_3

Set:          X2, MINLPLib
Application:  parameter estimation in implicit models
Type:         NLP, minimize
Solver size:  52 variables (0 integer), 25 equations, 0 slacks
Model:        52 variables, 25 constraints (25 equalities), 50 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: division
Reference:    0.004649715665, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex8_4_3.nl
Also in:      N5/ex8_4_3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-0.215252868, lb=-0.387, ub=0.613))
    x.append(m.Var(0.176375356, lb=-0.374, ub=0.626))
    x.append(m.Var(-0.035787883, lb=-0.328, ub=0.672))
    x.append(m.Var(0.00483050400000007, lb=-0.345, ub=0.655))
    x.append(m.Var(-0.213886277, lb=-0.281, ub=0.719))
    x.append(m.Var(0.743117627, lb=-0.255, ub=0.745))
    x.append(m.Var(0.765133039, lb=-0.226, ub=0.774))
    x.append(m.Var(-0.105307517, lb=-0.236, ub=0.764))
    x.append(m.Var(-0.028482136, lb=-0.188, ub=0.812))
    x.append(m.Var(0.492928609, lb=-0.176, ub=0.824))
    x.append(m.Var(0.192700266, lb=-0.167, ub=0.833))
    x.append(m.Var(0.03049159, lb=-0.101, ub=0.899))
    x.append(m.Var(0.50611365, lb=-0.083, ub=0.917))
    x.append(m.Var(0.149815738, lb=-0.081, ub=0.919))
    x.append(m.Var(0.714857606, lb=-0.061, ub=0.939))
    x.append(m.Var(0.085492291, lb=-0.025, ub=0.975))
    x.append(m.Var(0.166172762, lb=0.00600000000000001, ub=1.006))
    x.append(m.Var(0.303114545, lb=0.038, ub=1.038))
    x.append(m.Var(0.631955922, lb=0.038, ub=1.038))
    x.append(m.Var(0.719248677, lb=0.091, ub=1.091))
    x.append(m.Var(0.491306994, lb=0.078, ub=1.078))
    x.append(m.Var(0.440212267, lb=0.126, ub=1.126))
    x.append(m.Var(0.497550272, lb=0.159, ub=1.159))
    x.append(m.Var(0.813727127, lb=0.168, ub=1.168))
    x.append(m.Var(0.95696172, lb=0.187, ub=1.187))
    x.append(m.Var(8.046573392, lb=2, ub=10))
    x.append(m.Var(2.194266708, lb=1.351, ub=2.351))
    x.append(m.Var(1.655137904, lb=1.354, ub=2.354))
    x.append(m.Var(1.573052867, lb=1.349, ub=2.349))
    x.append(m.Var(2.171270347, lb=1.315, ub=2.315))
    x.append(m.Var(1.828210669, lb=1.328, ub=2.328))
    x.append(m.Var(1.925733378, lb=1.347, ub=2.347))
    x.append(m.Var(2.066250467, lb=1.304, ub=2.304))
    x.append(m.Var(1.971718759, lb=1.332, ub=2.332))
    x.append(m.Var(1.588080533, lb=1.338, ub=2.338))
    x.append(m.Var(1.752356381, lb=1.317, ub=2.317))
    x.append(m.Var(1.671441368, lb=1.32, ub=2.32))
    x.append(m.Var(1.495101788, lb=1.345, ub=2.345))
    x.append(m.Var(2.159892812, lb=1.329, ub=2.329))
    x.append(m.Var(1.99773446, lb=1.332, ub=2.332))
    x.append(m.Var(1.623658477, lb=1.32, ub=2.32))
    x.append(m.Var(1.822384866, lb=1.32, ub=2.32))
    x.append(m.Var(2.171462311, lb=1.299, ub=2.299))
    x.append(m.Var(1.623814322, lb=1.338, ub=2.338))
    x.append(m.Var(2.057719071, lb=1.335, ub=2.335))
    x.append(m.Var(1.774797865, lb=1.311, ub=2.311))
    x.append(m.Var(1.411695357, lb=1.294, ub=2.294))
    x.append(m.Var(1.371551514, lb=1.325, ub=2.325))
    x.append(m.Var(1.483099593, lb=1.301, ub=2.301))
    x.append(m.Var(1.870745547, lb=1.31, ub=2.31))
    x.append(m.Var(1.599805864, lb=1.302, ub=2.302))
    x.append(m.Var(6.949956349, lb=1, ub=10))
    m.Equation(x[51] - x[26] + 1/(x[0] - x[25]) == 0)
    m.Equation(x[51] - x[27] + 1/(x[1] - x[25]) == 0)
    m.Equation(x[51] - x[28] + 1/(x[2] - x[25]) == 0)
    m.Equation(x[51] - x[29] + 1/(x[3] - x[25]) == 0)
    m.Equation(x[51] - x[30] + 1/(x[4] - x[25]) == 0)
    m.Equation(x[51] - x[31] + 1/(x[5] - x[25]) == 0)
    m.Equation(x[51] - x[32] + 1/(x[6] - x[25]) == 0)
    m.Equation(x[51] - x[33] + 1/(x[7] - x[25]) == 0)
    m.Equation(x[51] - x[34] + 1/(x[8] - x[25]) == 0)
    m.Equation(x[51] - x[35] + 1/(x[9] - x[25]) == 0)
    m.Equation(x[51] - x[36] + 1/(x[10] - x[25]) == 0)
    m.Equation(x[51] - x[37] + 1/(x[11] - x[25]) == 0)
    m.Equation(x[51] - x[38] + 1/(x[12] - x[25]) == 0)
    m.Equation(x[51] - x[39] + 1/(x[13] - x[25]) == 0)
    m.Equation(x[51] - x[40] + 1/(x[14] - x[25]) == 0)
    m.Equation(x[51] - x[41] + 1/(x[15] - x[25]) == 0)
    m.Equation(x[51] - x[42] + 1/(x[16] - x[25]) == 0)
    m.Equation(x[51] - x[43] + 1/(x[17] - x[25]) == 0)
    m.Equation(x[51] - x[44] + 1/(x[18] - x[25]) == 0)
    m.Equation(x[51] - x[45] + 1/(x[19] - x[25]) == 0)
    m.Equation(x[51] - x[46] + 1/(x[20] - x[25]) == 0)
    m.Equation(x[51] - x[47] + 1/(x[21] - x[25]) == 0)
    m.Equation(x[51] - x[48] + 1/(x[22] - x[25]) == 0)
    m.Equation(x[51] - x[49] + 1/(x[23] - x[25]) == 0)
    m.Equation(x[51] - x[50] + 1/(x[24] - x[25]) == 0)
    m.Minimize((x[0] - 0.113)**2 + (x[26] - 1.851)**2 + (x[1] - 0.126)**2 + (x[27] - 1.854)**2 + (x[2] - 0.172)**2
        + (x[28] - 1.849)**2 + (x[3] - 0.155)**2 + (x[29] - 1.815)**2 + (x[4] - 0.219)**2
        + (x[30] - 1.828)**2 + (x[5] - 0.245)**2 + (x[31] - 1.847)**2 + (x[6] - 0.274)**2
        + (x[32] - 1.804)**2 + (x[7] - 0.264)**2 + (x[33] - 1.832)**2 + (x[8] - 0.312)**2
        + (x[34] - 1.838)**2 + (x[9] - 0.324)**2 + (x[35] - 1.817)**2 + (x[10] - 0.333)**2
        + (x[36] - 1.82)**2 + (x[11] - 0.399)**2 + (x[37] - 1.845)**2 + (x[12] - 0.417)**2
        + (x[38] - 1.829)**2 + (x[13] - 0.419)**2 + (x[39] - 1.832)**2 + (x[14] - 0.439)**2
        + (x[40] - 1.82)**2 + (x[15] - 0.475)**2 + (x[41] - 1.82)**2 + (x[16] - 0.506)**2
        + (x[42] - 1.799)**2 + (x[17] - 0.538)**2 + (x[43] - 1.838)**2 + (x[18] - 0.538)**2
        + (x[44] - 1.835)**2 + (x[19] - 0.591)**2 + (x[45] - 1.811)**2 + (x[20] - 0.578)**2
        + (x[46] - 1.794)**2 + (x[21] - 0.626)**2 + (x[47] - 1.825)**2 + (x[22] - 0.659)**2
        + (x[48] - 1.801)**2 + (x[23] - 0.668)**2 + (x[49] - 1.81)**2 + (x[24] - 0.687)**2
        + (x[50] - 1.802)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
