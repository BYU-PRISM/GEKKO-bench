"""ex8_4_8

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  parameter estimation in implicit models
Type:         NLP, minimize
Solver size:  42 variables (0 integer), 30 equations, 0 slacks
Model:        42 variables, 30 constraints (30 equalities), 10 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions: exp log
              division
Reference:    3.32184638304, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex8_4_8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.29015241396, lb=0.285, ub=0.315))
    x.append(m.Var(0.62189400372, lb=0.546, ub=0.636))
    x.append(m.Var(1.00009353307628, lb=0.999071638557945, ub=1.00092836144205))
    x.append(m.Var(482.905120568, lb=481.55, ub=486.05))
    x.append(m.Var(0.39376636351, lb=0.385, ub=0.415))
    x.append(m.Var(0.57716475803, lb=0.557, ub=0.647))
    x.append(m.Var(0.999721176860282, lb=0.999071638557945, ub=1.00092836144205))
    x.append(m.Var(494.8032165615, lb=490.95, ub=495.45))
    x.append(m.Var(0.48701341169, lb=0.485, ub=0.515))
    x.append(m.Var(0.61201896021, lb=0.567, ub=0.657))
    x.append(m.Var(1.00092486639703, lb=0.999071638557945, ub=1.00092836144205))
    x.append(m.Var(500.254300201, lb=497.65, ub=502.15))
    x.append(m.Var(0.71473399117, lb=0.685, ub=0.715))
    x.append(m.Var(0.68060254203, lb=0.612, ub=0.702))
    x.append(m.Var(0.999314298281912, lb=0.999071638557945, ub=1.00092836144205))
    x.append(m.Var(502.0287344155, lb=499.15, ub=503.65))
    x.append(m.Var(0.88978553592, lb=0.885, ub=0.915))
    x.append(m.Var(0.79150724797, lb=0.769, ub=0.859))
    x.append(m.Var(1.00031365361411, lb=0.999071638557945, ub=1.00092836144205))
    x.append(m.Var(469.4091037145, lb=467.45, ub=471.95))
    x.append(m.Var(1.9, lb=1, ub=2))
    x.append(m.Var(1.6, lb=1, ub=2))
    x += [m.Var(1) for _ in range(10)]
    x += [m.Var(0) for _ in range(10)]
    m.Equation(m.exp(18.5875 - 3626.55/(323.15*x[2] - 34.29)) - x[32] == 0)
    m.Equation(m.exp(16.1764 - 2927.17/(323.15*x[2] - 50.22)) - x[33] == 0)
    m.Equation(m.exp(18.5875 - 3626.55/(323.15*x[6] - 34.29)) - x[34] == 0)
    m.Equation(m.exp(16.1764 - 2927.17/(323.15*x[6] - 50.22)) - x[35] == 0)
    m.Equation(m.exp(18.5875 - 3626.55/(323.15*x[10] - 34.29)) - x[36] == 0)
    m.Equation(m.exp(16.1764 - 2927.17/(323.15*x[10] - 50.22)) - x[37] == 0)
    m.Equation(m.exp(18.5875 - 3626.55/(323.15*x[14] - 34.29)) - x[38] == 0)
    m.Equation(m.exp(16.1764 - 2927.17/(323.15*x[14] - 50.22)) - x[39] == 0)
    m.Equation(m.exp(18.5875 - 3626.55/(323.15*x[18] - 34.29)) - x[40] == 0)
    m.Equation(m.exp(16.1764 - 2927.17/(323.15*x[18] - 50.22)) - x[41] == 0)
    m.Equation(x[22]*x[0]*x[32] - x[1]*x[3] == 0)
    m.Equation(x[24]*x[4]*x[34] - x[5]*x[7] == 0)
    m.Equation(x[26]*x[8]*x[36] - x[9]*x[11] == 0)
    m.Equation(x[28]*x[12]*x[38] - x[13]*x[15] == 0)
    m.Equation(x[30]*x[16]*x[40] - x[17]*x[19] == 0)
    m.Equation(x[23]*(1 - x[0])*x[33] - (1 - x[1])*x[3] == 0)
    m.Equation(x[25]*(1 - x[4])*x[35] - (1 - x[5])*x[7] == 0)
    m.Equation(x[27]*(1 - x[8])*x[37] - (1 - x[9])*x[11] == 0)
    m.Equation(x[29]*(1 - x[12])*x[39] - (1 - x[13])*x[15] == 0)
    m.Equation(x[31]*(1 - x[16])*x[41] - (1 - x[17])*x[19] == 0)
    m.Equation(x[20]/x[2]/(x[20]/x[21]*x[0]/(1 - x[0]) + 1)**2 - m.log(x[22]) == 0)
    m.Equation(x[20]/x[6]/(x[20]/x[21]*x[4]/(1 - x[4]) + 1)**2 - m.log(x[24]) == 0)
    m.Equation(x[20]/x[10]/(x[20]/x[21]*x[8]/(1 - x[8]) + 1)**2 - m.log(x[26]) == 0)
    m.Equation(x[20]/x[14]/(x[20]/x[21]*x[12]/(1 - x[12]) + 1)**2 - m.log(x[28]) == 0)
    m.Equation(x[20]/x[18]/(x[20]/x[21]*x[16]/(1 - x[16]) + 1)**2 - m.log(x[30]) == 0)
    m.Equation(x[21]/x[2]/(x[21]/x[20]*(1 - x[0])/x[0] + 1)**2 - m.log(x[23]) == 0)
    m.Equation(x[21]/x[6]/(x[21]/x[20]*(1 - x[4])/x[4] + 1)**2 - m.log(x[25]) == 0)
    m.Equation(x[21]/x[10]/(x[21]/x[20]*(1 - x[8])/x[8] + 1)**2 - m.log(x[27]) == 0)
    m.Equation(x[21]/x[14]/(x[21]/x[20]*(1 - x[12])/x[12] + 1)**2 - m.log(x[29]) == 0)
    m.Equation(x[21]/x[18]/(x[21]/x[20]*(1 - x[16])/x[16] + 1)**2 - m.log(x[31]) == 0)
    m.Minimize((200*x[0] - 60)**2 + (66.6666666666667*x[1] - 39.4)**2 + (3231.5*x[2] - 3231.5)**2
        + (1.33333333333333*x[3] - 645.066666666667)**2 + (200*x[4] - 80)**2
        + (66.6666666666667*x[5] - 40.1333333333333)**2 + (3231.5*x[6] - 3231.5)**2
        + (1.33333333333333*x[7] - 657.6)**2 + (200*x[8] - 100)**2 + (66.6666666666667*x[9] - 40.8)**2
        + (3231.5*x[10] - 3231.5)**2 + (1.33333333333333*x[11] - 666.533333333333)**2
        + (200*x[12] - 140)**2 + (66.6666666666667*x[13] - 43.8)**2 + (3231.5*x[14] - 3231.5)**2
        + (1.33333333333333*x[15] - 668.533333333333)**2 + (200*x[16] - 180)**2
        + (66.6666666666667*x[17] - 54.2666666666667)**2 + (3231.5*x[18] - 3231.5)**2
        + (1.33333333333333*x[19] - 626.266666666667)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
