"""orthrege

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  orthogonal regression problem, The problem is to fit (orthogonally) an elliptic helix to a set
              of points in 3D space
Type:         NLP, minimize
Solver size:  36 variables (0 integer), 20 equations, 0 slacks
Model:        36 variables, 20 constraints (20 equalities), 40 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric division
Reference:    0.508675499199, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       orthrege.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(1.202289530540075))
    x.append(m.Var(2.0576281634294435))
    x.append(m.Var(4.2285430952720615))
    x.append(m.Var(5.673372268706862))
    x.append(m.Var(5.1691225610527205))
    x.append(m.Var(7.147763387322456))
    x.append(m.Var(10.55396634163662))
    x.append(m.Var(9.707163559929125))
    x.append(m.Var(9.218393538502124))
    x += [m.Var(1) for _ in range(2)]
    x.append(m.Var(0))
    x.append(m.Var(0.25, lb=0.001))
    x.append(m.Var(2.04))
    x.append(m.Var(0))
    x.append(m.Var(1.3158481289749517))
    x.append(m.Var(0.44989158873434404))
    x.append(m.Var(0.43008898645023036))
    x.append(m.Var(0.62290719668541))
    x.append(m.Var(-0.5892382455447966))
    x.append(m.Var(0.8534065167622089))
    x.append(m.Var(-1.5523083447536603))
    x.append(m.Var(0.5307378960995349))
    x.append(m.Var(-1.3985753920069166))
    x.append(m.Var(5.909729205593858e-11))
    x.append(m.Var(-1.303813937390017))
    x.append(m.Var(-0.44577707007309214))
    x.append(m.Var(-0.6302880692347891))
    x.append(m.Var(-0.9128598651915989))
    x.append(m.Var(0.5072520157785263))
    x.append(m.Var(-0.7346640841993881))
    x.append(m.Var(1.1210098714058645))
    x.append(m.Var(-0.3832759276080039))
    x.append(m.Var(1))
    x.append(m.Var(0))
    m.Equation(x[14] - x[34] - x[11]*m.cos((x[0] - x[10])/x[13]) == 0)
    m.Equation(x[15] - x[35] - x[12]*m.cos((x[0] - x[10])/x[13]) == 0)
    m.Equation(x[16] - x[34] - x[11]*m.cos((x[1] - x[10])/x[13]) == 0)
    m.Equation(x[17] - x[35] - x[12]*m.cos((x[1] - x[10])/x[13]) == 0)
    m.Equation(x[18] - x[34] - x[11]*m.cos((x[2] - x[10])/x[13]) == 0)
    m.Equation(x[19] - x[35] - x[12]*m.cos((x[2] - x[10])/x[13]) == 0)
    m.Equation(x[20] - x[34] - x[11]*m.cos((x[3] - x[10])/x[13]) == 0)
    m.Equation(x[21] - x[35] - x[12]*m.cos((x[3] - x[10])/x[13]) == 0)
    m.Equation(x[22] - x[34] - x[11]*m.cos((x[4] - x[10])/x[13]) == 0)
    m.Equation(x[23] - x[35] - x[12]*m.cos((x[4] - x[10])/x[13]) == 0)
    m.Equation(x[24] - x[34] - x[11]*m.cos((x[5] - x[10])/x[13]) == 0)
    m.Equation(x[25] - x[35] - x[12]*m.cos((x[5] - x[10])/x[13]) == 0)
    m.Equation(x[26] - x[34] - x[11]*m.cos((x[6] - x[10])/x[13]) == 0)
    m.Equation(x[27] - x[35] - x[12]*m.cos((x[6] - x[10])/x[13]) == 0)
    m.Equation(x[28] - x[34] - x[11]*m.cos((x[7] - x[10])/x[13]) == 0)
    m.Equation(x[29] - x[35] - x[12]*m.cos((x[7] - x[10])/x[13]) == 0)
    m.Equation(x[30] - x[34] - x[11]*m.cos((x[8] - x[10])/x[13]) == 0)
    m.Equation(x[31] - x[35] - x[12]*m.cos((x[8] - x[10])/x[13]) == 0)
    m.Equation(x[32] - x[34] - x[11]*m.cos((x[9] - x[10])/x[13]) == 0)
    m.Equation(x[33] - x[35] - x[12]*m.cos((x[9] - x[10])/x[13]) == 0)
    m.Minimize((x[14] - 2.04)*(x[14] - 2.04) + x[15]*x[15] + x[0]*x[0]
        + (x[16] - 1.3158481289749502)*(x[16] - 1.3158481289749502)
        + (x[17] - 0.44989158873434343)*(x[17] - 0.44989158873434343)
        + (x[1] - 1.2022895305400736)*(x[1] - 1.2022895305400736)
        + (x[18] - 0.430088986450231)*(x[18] - 0.430088986450231)
        + (x[19] - 0.6229071966854107)*(x[19] - 0.6229071966854107)
        + (x[2] - 2.0576281634294458)*(x[2] - 2.0576281634294458)
        + (x[20] - 0.589238245544798)*(x[20] - 0.589238245544798)
        + (x[21] - 0.8534065167622111)*(x[21] - 0.8534065167622111)
        + (x[3] - 4.228543095272071)*(x[3] - 4.228543095272071)
        + (x[22] - 1.5523083447536554)*(x[22] - 1.5523083447536554)
        + (x[23] - 0.5307378960995334)*(x[23] - 0.5307378960995334)
        + (x[4] - 5.673372268706844)*(x[4] - 5.673372268706844)
        + (x[24] - 1.398575392006912)*(x[24] - 1.398575392006912)
        + (x[25] - 5.909737265645027e-11)*(x[25] - 5.909737265645027e-11)
        + (x[5] - 5.169122561052704)*(x[5] - 5.169122561052704)
        + (x[26] - 1.3038139373900266)*(x[26] - 1.3038139373900266)
        + (x[27] - 0.4457770700730953)*(x[27] - 0.4457770700730953)
        + (x[6] - 7.147763387322507)*(x[6] - 7.147763387322507)
        + (x[28] - 0.6302880692347895)*(x[28] - 0.6302880692347895)
        + (x[29] - 0.9128598651915992)*(x[29] - 0.9128598651915992)
        + (x[7] - 10.553966341636624)*(x[7] - 10.553966341636624)
        + (x[30] - 0.5072520157785213)*(x[30] - 0.5072520157785213)
        + (x[31] - 0.7346640841993812)*(x[31] - 0.7346640841993812)
        + (x[8] - 9.707163559929034)*(x[8] - 9.707163559929034)
        + (x[32] - 1.1210098714058698)*(x[32] - 1.1210098714058698)
        + (x[33] - 0.3832759276080059)*(x[33] - 0.3832759276080059)
        + (x[9] - 9.218393538502168)*(x[9] - 9.218393538502168))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
