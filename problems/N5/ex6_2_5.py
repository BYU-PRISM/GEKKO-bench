"""ex6_2_5

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 3 equations, 0 slacks
Model:        9 variables, 3 constraints (3 equalities), 15 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -70.7520778443, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_2_5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(31.459, lb=1e-07, ub=40.30707))
    x.append(m.Var(0.901998, lb=1e-07, ub=40.30707))
    x.append(m.Var(1e-07, lb=1e-07, ub=40.30707))
    x.append(m.Var(3.10348, lb=1e-07, ub=5.14979))
    x.append(m.Var(9.6e-06, lb=1e-07, ub=5.14979))
    x.append(m.Var(1e-07, lb=1e-07, ub=5.14979))
    x.append(m.Var(26.1669, lb=1e-07, ub=54.54314))
    x.append(m.Var(15.0141, lb=1e-07, ub=54.54314))
    x.append(m.Var(1e-07, lb=1e-07, ub=54.54314))
    m.Equation(x[0] + x[1] + x[2] == 40.30707)
    m.Equation(x[3] + x[4] + x[5] == 5.14979)
    m.Equation(x[6] + x[7] + x[8] == 54.54314)
    m.Minimize(2.4892296099828*x[6] - 0.25246384438525904*x[0] - 0.25246384438525904*x[1] - 3.42153230885457*x[3]
        - 3.42153230885457*x[4] + 2.4892296099828*x[7]
        + x[2]*(m.log(x[2]/(x[2] + x[5] + x[8])) + 0.156969560191053)
        + x[5]*(m.log(x[5]/(x[2] + x[5] + x[8])) + 0.156969560191053)
        + x[8]*(m.log(x[8]/(x[2] + x[5] + x[8])) + 0.156969560191053)
        + (26.9071667605344*x[0] + 41.7710875549227*x[3] + 6.30931398488382*x[6])*m.log(3.9235*x[0] + 6.0909*x[3] + 0.92*x[6])
        + 9.58716676053442*(x[0]*m.log(x[0])) + 16.9310875549227*(x[3]*m.log(x[3]))
        + 0.309313984883821*(x[6]*m.log(x[6]))
        - 9.58716676053442*(x[0]*m.log(3.9235*x[0] + 6.0909*x[3] + 0.92*x[6]))
        - 16.9310875549227*(x[3]*m.log(3.9235*x[0] + 6.0909*x[3] + 0.92*x[6]))
        - 0.309313984883821*(x[6]*m.log(3.9235*x[0] + 6.0909*x[3] + 0.92*x[6])) + 18.32*(x[0]*m.log(x[0]))
        + 25.84*(x[3]*m.log(x[3])) + 7*(x[6]*m.log(x[6]))
        - 18.32*(x[0]*m.log(3.664*x[0] + 5.168*x[3] + 1.4*x[6]))
        - 25.84*(x[3]*m.log(3.664*x[0] + 5.168*x[3] + 1.4*x[6]))
        - 7*(x[6]*m.log(3.664*x[0] + 5.168*x[3] + 1.4*x[6]))
        + (4.0643*x[0] + 5.7409*x[3] + 1.6741*x[6])*m.log(4.0643*x[0] + 5.7409*x[3] + 1.6741*x[6])
        + 4.0643*(x[0]*m.log(x[0])) + 5.7409*(x[3]*m.log(x[3])) + 1.6741*(x[6]*m.log(x[6]))
        - 4.0643*(x[0]*m.log(4.0643*x[0] + 3.22644664511275*x[3] + 1.44980651607875*x[6]))
        - 5.7409*(x[3]*m.log(5.31147575751424*x[0] + 5.7409*x[3] + 0.00729924451284409*x[6]))
        - 1.6741*(x[6]*m.log(2.25846661774355*x[0] + 3.70876916588753*x[3] + 1.6741*x[6]))
        + (26.9071667605344*x[1] + 41.7710875549227*x[4] + 6.30931398488382*x[7])*m.log(3.9235*x[1] + 6.0909*x[4] + 0.92*x[7])
        + 9.58716676053442*(x[1]*m.log(x[1])) + 16.9310875549227*(x[4]*m.log(x[4]))
        + 0.309313984883821*(x[7]*m.log(x[7]))
        - 9.58716676053442*(x[1]*m.log(3.9235*x[1] + 6.0909*x[4] + 0.92*x[7]))
        - 16.9310875549227*(x[4]*m.log(3.9235*x[1] + 6.0909*x[4] + 0.92*x[7]))
        - 0.309313984883821*(x[7]*m.log(3.9235*x[1] + 6.0909*x[4] + 0.92*x[7])) + 18.32*(x[1]*m.log(x[1]))
        + 25.84*(x[4]*m.log(x[4])) + 7*(x[7]*m.log(x[7]))
        - 18.32*(x[1]*m.log(3.664*x[1] + 5.168*x[4] + 1.4*x[7]))
        - 25.84*(x[4]*m.log(3.664*x[1] + 5.168*x[4] + 1.4*x[7]))
        - 7*(x[7]*m.log(3.664*x[1] + 5.168*x[4] + 1.4*x[7]))
        + (4.0643*x[1] + 5.7409*x[4] + 1.6741*x[7])*m.log(4.0643*x[1] + 5.7409*x[4] + 1.6741*x[7])
        + 4.0643*(x[1]*m.log(x[1])) + 5.7409*(x[4]*m.log(x[4])) + 1.6741*(x[7]*m.log(x[7]))
        - 4.0643*(x[1]*m.log(4.0643*x[1] + 3.22644664511275*x[4] + 1.44980651607875*x[7]))
        - 5.7409*(x[4]*m.log(5.31147575751424*x[1] + 5.7409*x[4] + 0.00729924451284409*x[7]))
        - 1.6741*(x[7]*m.log(2.25846661774355*x[1] + 3.70876916588753*x[4] + 1.6741*x[7]))
        - 30.9714667605344*(x[0]*m.log(x[0])) - 47.5119875549227*(x[3]*m.log(x[3]))
        - 7.98341398488382*(x[6]*m.log(x[6])) - 30.9714667605344*(x[1]*m.log(x[1]))
        - 47.5119875549227*(x[4]*m.log(x[4])) - 7.98341398488382*(x[7]*m.log(x[7])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
