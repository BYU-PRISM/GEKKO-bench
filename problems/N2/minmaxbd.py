"""minmaxbd

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The minmax version of the Brown and Dennis problem in 4 variables. This function involves 20
              groups. Each group has 2 nonlinear elements
Type:         NLP, minimize
Solver size:  25 variables (0 integer), 20 equations, 20 slacks
Model:        5 variables, 20 constraints (0 equalities), 21 linear or quadratic nonzeros
Features:     convex; inequality constraints only; quadratic constraints
Reference:    115.706439519, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       minmaxbd.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(25))
    x.append(m.Var(5))
    x.append(m.Var(-5))
    x.append(m.Var(-1))
    x.append(m.Var(0))
    m.Equation((x[0] + 0.2*x[1] - 1.2214027581601699)**2 - x[4]
        + (x[2] + 0.19866933079506122*x[3] - 0.9800665778412416)**2 <= 0)
    m.Equation((x[0] + 0.4*x[1] - 1.4918246976412703)**2 - x[4]
        + (x[2] + 0.3894183423086505*x[3] - 0.9210609940028851)**2 <= 0)
    m.Equation((x[0] + 0.6*x[1] - 1.8221188003905089)**2 - x[4]
        + (x[2] + 0.5646424733950354*x[3] - 0.8253356149096783)**2 <= 0)
    m.Equation((x[0] + 0.8*x[1] - 2.225540928492468)**2 - x[4]
        + (x[2] + 0.7173560908995228*x[3] - 0.6967067093471654)**2 <= 0)
    m.Equation((x[0] + x[1] - 2.718281828459045)**2 - x[4] + (x[2] + 0.8414709848078965*x[3] - 0.5403023058681398)**2 <= 0)
    m.Equation((x[0] + 1.2*x[1] - 3.3201169227365472)**2 - x[4]
        + (x[2] + 0.9320390859672263*x[3] - 0.3623577544766736)**2 <= 0)
    m.Equation((x[0] + 1.4*x[1] - 4.0551999668446745)**2 - x[4]
        + (x[2] + 0.9854497299884601*x[3] - 0.16996714290024104)**2 <= 0)
    m.Equation((x[0] + 1.6*x[1] - 4.953032424395115)**2 - x[4]
        + (x[2] + 0.9995736030415051*x[3] + 0.029199522301288815)**2 <= 0)
    m.Equation((x[0] + 1.8*x[1] - 6.0496474644129465)**2 - x[4]
        + (x[2] + 0.9738476308781951*x[3] + 0.2272020946930871)**2 <= 0)
    m.Equation((x[0] + 2*x[1] - 7.38905609893065)**2 - x[4] + (x[2] + 0.9092974268256817*x[3] + 0.4161468365471424)**2 <= 0)
    m.Equation((x[0] + 2.2*x[1] - 9.025013499434122)**2 - x[4]
        + (x[2] + 0.8084964038195901*x[3] + 0.5885011172553458)**2 <= 0)
    m.Equation((x[0] + 2.4*x[1] - 11.023176380641601)**2 - x[4]
        + (x[2] + 0.675463180551151*x[3] + 0.7373937155412454)**2 <= 0)
    m.Equation((x[0] + 2.6*x[1] - 13.463738035001692)**2 - x[4]
        + (x[2] + 0.5155013718214642*x[3] + 0.8568887533689473)**2 <= 0)
    m.Equation((x[0] + 2.8*x[1] - 16.444646771097048)**2 - x[4]
        + (x[2] + 0.3349881501559051*x[3] + 0.9422223406686581)**2 <= 0)
    m.Equation((x[0] + 3*x[1] - 20.085536923187668)**2 - x[4]
        + (x[2] + 0.1411200080598672*x[3] + 0.9899924966004454)**2 <= 0)
    m.Equation((x[0] + 3.2*x[1] - 24.532530197109352)**2 - x[4]
        + (x[2] - 0.058374143427580086*x[3] + 0.9982947757947531)**2 <= 0)
    m.Equation((x[0] + 3.4*x[1] - 29.96410004739701)**2 - x[4]
        + (x[2] - 0.2555411020268312*x[3] + 0.9667981925794611)**2 <= 0)
    m.Equation((x[0] + 3.6*x[1] - 36.59823444367799)**2 - x[4]
        + (x[2] - 0.44252044329485246*x[3] + 0.896758416334147)**2 <= 0)
    m.Equation((x[0] + 3.8*x[1] - 44.701184493300815)**2 - x[4]
        + (x[2] - 0.6118578909427189*x[3] + 0.7909677119144168)**2 <= 0)
    m.Equation((x[0] + 4*x[1] - 54.598150033144236)**2 - x[4]
        + (x[2] - 0.7568024953079282*x[3] + 0.6536436208636119)**2 <= 0)
    m.Minimize(x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
