"""ex14_2_8

Set:          X2, MINLPLib
Application:  homogeneous azeotropes
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 5 equations, 4 slacks
Model:        4 variables, 5 constraints (1 equalities), 7 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: log division
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex14_2_8.nl
Also in:      N5/ex14_2_8
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.878, lb=1e-06, ub=1))
    x.append(m.Var(0.122, lb=1e-06, ub=1))
    x.append(m.Var(55.726, lb=40, ub=90))
    x.append(m.Var(0, lb=0))
    m.Equation(10.68*m.log(2.5735*x[0] + 4.0464*x[1]) - x[3] - 9.344*m.log(2.336*x[0] + 3.24*x[1])
        - (2.5364416*x[1] - 0.993370999999997*x[0])/(2.5735*x[0] + 4.0464*x[1])
        - 1.696*m.log(1.69610217540928*x[0] + 3.24*x[1])
        - 0.64*m.log(0.657731453039811*x[0] + 0.0338737664203932*x[1])
        - 2.87658928949414*x[0]/(1.69610217540928*x[0] + 3.24*x[1])
        - 5.49537104832607*x[1]/(1.69610217540928*x[0] + 3.24*x[1])
        - 0.420948129945479*x[0]/(0.657731453039811*x[0] + 0.0338737664203932*x[1])
        - 2787.49800065313/(x[2] + 229.664) <= -10.164795069335)
    m.Equation(15.2*m.log(2.5735*x[0] + 4.0464*x[1]) - x[3] - 12.96*m.log(2.336*x[0] + 3.24*x[1])
        - (3.98813184*x[1] - 1.5619104*x[0])/(2.5735*x[0] + 4.0464*x[1])
        - 3.24*m.log(1.69610217540928*x[0] + 3.24*x[1]) - 5.49504*x[0]/(1.69610217540928*x[0] + 3.24*x[1])
        - 10.4976*x[1]/(1.69610217540928*x[0] + 3.24*x[1])
        - 0.0216792105090516*x[0]/(0.657731453039811*x[0] + 0.0338737664203932*x[1])
        - 2766.63/(x[2] + 222.65) <= -11.1422900361581)
    m.Equation(9.344*m.log(2.336*x[0] + 3.24*x[1]) - x[3] - 10.68*m.log(2.5735*x[0] + 4.0464*x[1])
        + (2.5364416*x[1] - 0.993370999999997*x[0])/(2.5735*x[0] + 4.0464*x[1])
        + 1.696*m.log(1.69610217540928*x[0] + 3.24*x[1])
        + 0.64*m.log(0.657731453039811*x[0] + 0.0338737664203932*x[1])
        + 2.87658928949414*x[0]/(1.69610217540928*x[0] + 3.24*x[1])
        + 5.49537104832607*x[1]/(1.69610217540928*x[0] + 3.24*x[1])
        + 0.420948129945479*x[0]/(0.657731453039811*x[0] + 0.0338737664203932*x[1])
        + 2787.49800065313/(x[2] + 229.664) <= 10.164795069335)
    m.Equation(12.96*m.log(2.336*x[0] + 3.24*x[1]) - x[3] - 15.2*m.log(2.5735*x[0] + 4.0464*x[1])
        + (3.98813184*x[1] - 1.5619104*x[0])/(2.5735*x[0] + 4.0464*x[1])
        + 3.24*m.log(1.69610217540928*x[0] + 3.24*x[1]) + 5.49504*x[0]/(1.69610217540928*x[0] + 3.24*x[1])
        + 10.4976*x[1]/(1.69610217540928*x[0] + 3.24*x[1])
        + 0.0216792105090516*x[0]/(0.657731453039811*x[0] + 0.0338737664203932*x[1])
        + 2766.63/(x[2] + 222.65) <= 11.1422900361581)
    m.Equation(x[0] + x[1] == 1)
    m.Minimize(x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
