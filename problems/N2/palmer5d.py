"""palmer5d

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  linear least squares problem arising from chemical kinetics. model: H-N=C=Se TZVP + MP2 fitting
              Y to A0 + A2 X**2 + A4 X**4 + A6 X**6
Type:         QP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; unconstrained
Reference:    87.3393987881, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       palmer5d.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(4)]
    m.Minimize((83.57418 - x[0])**2
        + (81.007654 - x[0] - 2.4674000736160004*x[1] - 6.088063123280245*x[2] - 15.021687398560534*x[3])**2
        + (18.983286 - x[0] - 1.949550365169*x[1] - 3.8007466263305814*x[2] - 7.40974697327763*x[3])**2
        + (8.051067 - x[0] - 1.7134731460089998*x[1] - 2.935990222093979*x[2] - 5.0307404025030324*x[3])**2
        + (2.044762 - x[0] - 1.4926241929*x[1] - 2.227926981230376*x[2] - 3.3254577121991233*x[3])**2
        + (-x[0] - 1.2675044472249999*x[1] - 1.6065675237351524*x[2] - 2.0363314811015614*x[3])**2
        + (1.170451 - x[0] - 1.0966236512040002*x[1] - 1.2025834323799927*x[2] - 1.3187814344939863*x[3])**2
        + (10.479881 - x[0] - 0.7615442022250001*x[1] - 0.5799495719425118*x[2] - 0.44165723409569047*x[3])**2
        + (25.785001 - x[0] - 0.487388289424*x[1] - 0.23754734466765276*x[2] - 0.11577779397478062*x[3])**2
        + (44.126844 - x[0] - 0.27415591280100005*x[1] - 0.07516146452374954*x[2] - 0.020605959913968536*x[3])**2
        + (62.822177 - x[0] - 0.121847072356*x[1] - 0.014846709041728298*x[2] - 0.0018090280308559472*x[3])**2
        + (77.719674 - x[0] - 0.030461768089*x[1] - 0.0009279193151080186*x[2] - 2.8266062982124175e-05*x[3])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
