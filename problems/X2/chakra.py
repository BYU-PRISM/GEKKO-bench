"""chakra

Set:          X2, MINLPLib
Application:  Financial Optimization
Type:         NLP, minimize
Solver size:  60 variables (0 integer), 41 equations, 0 slacks
Model:        60 variables, 41 constraints (41 equalities), 101 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: powers; fixed variables
Reference:    -179.1335579, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       chakra.nl
Also in:      N5/chakra
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [15, 15.8671283435366, 16.7843841246842, 17.7546651382389, 18.7810366963301, 19.866741312356, 21.0152089447329, 
        22.2300678328211, 23.5151559592598, 24.8745331749237, 26.3124940248049, 27.8335813153413, 29.4426004660523, 
        31.1446346908215, 32.9450610567885, 34.8495674715809, 36.8641706525542, 38.9952351348075, 41.2494933780253, 
        43.6340670356661, 46.156489453693, 2.65787165646338, 2.82088780167558, 2.99388978021114, 3.17748858499683, 
        3.37233255315755, 3.57910964624529, 3.79854986956959, 4.03142783910829, 4.27856550499249, 4.54083504110911, 
        4.81916191094403, 5.11452812040594, 5.42797566902516, 5.76061021161472, 6.11360494321835, 6.48820472094886, 
        6.88573043715017, 7.30758365919495, 7.75525155216026, 8.23031210161431, 4.275, 4.5315, 4.80339, 5.0915934, 
        5.397089004, 5.72091434424, 6.0641692048944, 6.42801935718807, 6.81370051861935, 7.22252254973651, 7.6558739027207, 
        8.11522633688395, 8.60213991709698, 9.1182683121228, 9.66536441085017, 10.2452862755012, 10.8600034520313, 
        11.5116036591531, 12.2022998787023, 12.9344378714245, 13.7105041437099]
    lb = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 
        1, 1, 1, 1, 1, 1, 1, 4.275, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 13.7105041437099]
    ub = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, 4.275, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, 13.7105041437099]
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(62)]
    m.Equation(x[41] - 0.560877056310648*x[0]**0.75 == 0)
    m.Equation(x[42] - 0.569991308475696*x[1]**0.75 == 0)
    m.Equation(x[43] - 0.579253667238426*x[2]**0.75 == 0)
    m.Equation(x[44] - 0.58866653933105*x[3]**0.75 == 0)
    m.Equation(x[45] - 0.59823237059518*x[4]**0.75 == 0)
    m.Equation(x[46] - 0.607953646617352*x[5]**0.75 == 0)
    m.Equation(x[47] - 0.617832893374884*x[6]**0.75 == 0)
    m.Equation(x[48] - 0.627872677892226*x[7]**0.75 == 0)
    m.Equation(x[49] - 0.638075608907974*x[8]**0.75 == 0)
    m.Equation(x[50] - 0.648444337552729*x[9]**0.75 == 0)
    m.Equation(x[51] - 0.658981558037961*x[10]**0.75 == 0)
    m.Equation(x[52] - 0.669690008356078*x[11]**0.75 == 0)
    m.Equation(x[53] - 0.680572470991864*x[12]**0.75 == 0)
    m.Equation(x[54] - 0.691631773645482*x[13]**0.75 == 0)
    m.Equation(x[55] - 0.702870789967221*x[14]**0.75 == 0)
    m.Equation(x[56] - 0.714292440304189*x[15]**0.75 == 0)
    m.Equation(x[57] - 0.725899692459132*x[16]**0.75 == 0)
    m.Equation(x[58] - 0.737695562461593*x[17]**0.75 == 0)
    m.Equation(x[59] - 0.749683115351594*x[18]**0.75 == 0)
    m.Equation(x[60] - 0.761865465976057*x[19]**0.75 == 0)
    m.Equation(x[61] - 0.774245779798168*x[20]**0.75 == 0)
    m.Equation(x[1] - 0.95*x[0] + x[21] - x[41] == 0)
    m.Equation(x[2] - 0.95*x[1] + x[22] - x[42] == 0)
    m.Equation(x[3] - 0.95*x[2] + x[23] - x[43] == 0)
    m.Equation(x[4] - 0.95*x[3] + x[24] - x[44] == 0)
    m.Equation(x[5] - 0.95*x[4] + x[25] - x[45] == 0)
    m.Equation(x[6] - 0.95*x[5] + x[26] - x[46] == 0)
    m.Equation(x[7] - 0.95*x[6] + x[27] - x[47] == 0)
    m.Equation(x[8] - 0.95*x[7] + x[28] - x[48] == 0)
    m.Equation(x[9] - 0.95*x[8] + x[29] - x[49] == 0)
    m.Equation(x[10] - 0.95*x[9] + x[30] - x[50] == 0)
    m.Equation(x[11] - 0.95*x[10] + x[31] - x[51] == 0)
    m.Equation(x[12] - 0.95*x[11] + x[32] - x[52] == 0)
    m.Equation(x[13] - 0.95*x[12] + x[33] - x[53] == 0)
    m.Equation(x[14] - 0.95*x[13] + x[34] - x[54] == 0)
    m.Equation(x[15] - 0.95*x[14] + x[35] - x[55] == 0)
    m.Equation(x[16] - 0.95*x[15] + x[36] - x[56] == 0)
    m.Equation(x[17] - 0.95*x[16] + x[37] - x[57] == 0)
    m.Equation(x[18] - 0.95*x[17] + x[38] - x[58] == 0)
    m.Equation(x[19] - 0.95*x[18] + x[39] - x[59] == 0)
    m.Equation(x[20] - 0.95*x[19] + x[40] - x[60] == 0)
    m.Minimize(-(10*x[21]**0.1) - 9.70873786407767*x[22]**0.1 - 9.42595909133755*x[23]**0.1
        - 9.1514165935316*x[24]**0.1 - 8.88487047915689*x[25]**0.1 - 8.62608784384164*x[26]**0.1
        - 8.37484256683654*x[27]**0.1 - 8.13091511343354*x[28]**0.1 - 7.89409234313936*x[29]**0.1
        - 7.66416732343627*x[30]**0.1 - 7.44093914896725*x[31]**0.1 - 7.22421276598762*x[32]**0.1
        - 7.01379880192973*x[33]**0.1 - 6.80951339993178*x[34]**0.1 - 6.61117805818619*x[35]**0.1
        - 6.41861947396717*x[36]**0.1 - 6.23166939220114*x[37]**0.1 - 6.05016445844771*x[38]**0.1
        - 5.87394607616282*x[39]**0.1 - 5.70286026811925*x[40]**0.1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
