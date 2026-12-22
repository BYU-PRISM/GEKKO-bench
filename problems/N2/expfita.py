"""expfita

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  One sided rational approximation to the exponential function, as described by Powell
Type:         NLP, minimize
Solver size:  26 variables (0 integer), 21 equations, 21 slacks
Model:        5 variables, 21 constraints (0 equalities), 71 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; functions: division
Reference:    0.00113650136367, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       expfita.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(2)]
    x.append(m.Var(6))
    x += [m.Var(0) for _ in range(2)]
    m.Equation(x[0] + 5*x[3] - 25*x[4] >= 1)
    m.Equation(x[0] + 0.5*x[1] + 0.25*x[2] + 7.419245718150577*x[3] - 33.3866057316776*x[4] >= 1.6487212707001282)
    m.Equation(x[0] + x[1] + x[2] + 10.87312731383618*x[3] - 43.49250925534472*x[4] >= 2.718281828459045)
    m.Equation(x[0] + 1.5*x[1] + 2.25*x[2] + 15.685911746183226*x[3] - 54.900691111641294*x[4] >= 4.4816890703380645)
    m.Equation(x[0] + 2*x[1] + 4*x[2] + 22.16716829679195*x[3] - 66.50150489037586*x[4] >= 7.38905609893065)
    m.Equation(x[0] + 2.5*x[1] + 6.25*x[2] + 30.456234901758684*x[3] - 76.1405872543967*x[4] >= 12.182493960703473)
    m.Equation(x[0] + 3*x[1] + 9*x[2] + 40.171073846375336*x[3] - 80.34214769275067*x[4] >= 20.085536923187668)
    m.Equation(x[0] + 3.5*x[1] + 12.25*x[2] + 49.673177938038464*x[3] - 74.5097669070577*x[4] >= 33.11545195869231)
    m.Equation(x[0] + 4*x[1] + 16*x[2] + 54.598150033144236*x[3] - 54.598150033144236*x[4] >= 54.598150033144236)
    m.Equation(x[0] + 4.5*x[1] + 20.25*x[2] + 45.008565650260905*x[3] - 22.504282825130453*x[4] >= 90.01713130052181)
    m.Equation(x[0] + 5*x[1] + 25*x[2] >= 148.4131591025766)
    m.Equation(25*x[4] - 5*x[3] >= -0.99999)
    m.Equation(20.25*x[4] - 4.5*x[3] >= -0.99999)
    m.Equation(16*x[4] - 4*x[3] >= -0.99999)
    m.Equation(12.25*x[4] - 3.5*x[3] >= -0.99999)
    m.Equation(9*x[4] - 3*x[3] >= -0.99999)
    m.Equation(6.25*x[4] - 2.5*x[3] >= -0.99999)
    m.Equation(4*x[4] - 2*x[3] >= -0.99999)
    m.Equation(2.25*x[4] - 1.5*x[3] >= -0.99999)
    m.Equation(x[4] - x[3] >= -0.99999)
    m.Equation(0.25*x[4] - 0.5*x[3] >= -0.99999)
    m.Minimize((x[0]/(25*x[4] - 5*x[3] + 1) - 1)**2
        + ((x[0] + 0.5*x[1] + 0.25*x[2])/(1.6487212707001282*(20.25*x[4] - 4.5*x[3] + 1)) - 1)**2
        + ((x[0] + x[1] + x[2])/(2.718281828459045*(16*x[4] - 4*x[3] + 1)) - 1)**2
        + ((x[0] + 1.5*x[1] + 2.25*x[2])/(4.4816890703380645*(12.25*x[4] - 3.5*x[3] + 1)) - 1)**2
        + ((x[0] + 2*x[1] + 4*x[2])/(7.38905609893065*(9*x[4] - 3*x[3] + 1)) - 1)**2
        + ((x[0] + 2.5*x[1] + 6.25*x[2])/(12.182493960703473*(6.25*x[4] - 2.5*x[3] + 1)) - 1)**2
        + ((x[0] + 3*x[1] + 9*x[2])/(20.085536923187668*(4*x[4] - 2*x[3] + 1)) - 1)**2
        + ((x[0] + 3.5*x[1] + 12.25*x[2])/(33.11545195869231*(2.25*x[4] - 1.5*x[3] + 1)) - 1)**2
        + ((x[0] + 4*x[1] + 16*x[2])/(54.598150033144236*(x[4] - x[3] + 1)) - 1)**2
        + ((x[0] + 4.5*x[1] + 20.25*x[2])/(90.01713130052181*(0.25*x[4] - 0.5*x[3] + 1)) - 1)**2
        + ((x[0] + 5*x[1] + 25*x[2])/148.4131591025766 - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
