"""immun

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  financial immunization
Type:         QP, minimize
Solver size:  21 variables (0 integer), 7 equations, 0 slacks
Model:        21 variables, 7 constraints (7 equalities), 57 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    -2.38418579102e-07, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       immun.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(938765.155199853, lb=0))
    x.append(m.Var(42000, lb=0))
    x += [m.Var(40000, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x.append(m.Var(187217.324724184, ub=187217.324724184))
    x.append(m.Var(956.904106888036, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(45.5987315339227, lb=0))
    x += [m.Var(0, lb=0) for _ in range(4)]
    x.append(m.Var(40.6641597628654, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(66834.2651808549, lb=0))
    x.append(m.Var(33347.8176607291, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(18186.5732712855, lb=0))
    x.append(m.Var(27099.21721716, lb=0))
    m.Equation(-x[0] - x[15] == 0)
    m.Equation(1044.80727456326*x[7] - x[1] + 1079.40354193291*x[8] + 74.5442033113223*x[9] + 36.3324688408125*x[10]
        + 41.3438438533384*x[11] + 43.2231094830356*x[12] + 43.8495313596014*x[13]
        + 59.5100782737447*x[14] + 1.00940093153723*x[15] - x[16] == 0)
    m.Equation(75.57763951196*x[9] - x[2] + 36.8361604344007*x[10] + 41.9170101494904*x[11] + 43.8223287926491*x[12]
        + 44.4574350070353*x[13] + 60.3350903666908*x[14] + 1.0391091639109*x[16] - x[17] == 0)
    m.Equation(75.456505608033*x[9] - x[3] + 36.7771203803858*x[10] + 41.8498266397494*x[11] + 43.7520914870108*x[12]
        + 44.3861797694312*x[13] + 60.2383868299423*x[14] + 1.02284761238063*x[17] - x[18] == 0)
    m.Equation(1167.30216560492*x[9] - x[4] + 74.4548991299823*x[10] + 84.7245403892903*x[11] + 88.5756558615307*x[12]
        + 89.8593610189442*x[13] + 121.951989954281*x[14] + 1.05*x[18] - x[19] == 0)
    m.Equation(1115.8195763046*x[10] - x[5] + 1126.3428356729*x[11] + 134.503508270593*x[12] + 136.452834477414*x[13]
        + 185.185989647919*x[14] + 1.07600174350434*x[19] - x[20] == 0)
    m.Equation(x[6] - 40.9351218608642*x[7] - 43.2018652628815*x[8] - 45.3473311101868*x[9] - 39.805625287987*x[10]
        - 41.3125769494053*x[11] - 41.8781498541141*x[12] - 42.1403213448084*x[13]
        - 46.6038914670337*x[14] == 0)
    m.Minimize((-x[0])**2 + (50000 - x[1])**2 + (42000 - x[2])**2 + (40000 - x[3])**2 + (40000 - x[4])**2
        + (45000 - x[5])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
