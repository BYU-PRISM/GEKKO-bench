"""smbank

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The small Bank Balancing problem (Thai model). The problem is also named "MB64" in some
              references
Type:         NLP, minimize
Solver size:  117 variables (0 integer), 64 equations, 0 slacks
Model:        117 variables, 64 constraints (64 equalities), 234 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log
Reference:    -7129292.0, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       smbank.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1, lb=0.1) for _ in range(3)]
    x += [m.Var(0.7, lb=0.1) for _ in range(2)]
    x += [m.Var(0.1, lb=0.1) for _ in range(6)]
    x.append(m.Var(0.7, lb=0.1))
    x += [m.Var(0.1, lb=0.1) for _ in range(4)]
    x.append(m.Var(0.9, lb=0.1))
    x += [m.Var(0.1, lb=0.1) for _ in range(3)]
    x.append(m.Var(0.6, lb=0.1))
    x.append(m.Var(0.9, lb=0.1))
    x += [m.Var(0.1, lb=0.1) for _ in range(5)]
    x.append(m.Var(0.4, lb=0.1))
    x.append(m.Var(0.1, lb=0.1))
    x += [m.Var(0.4, lb=0.1) for _ in range(2)]
    x.append(m.Var(0.1, lb=0.1))
    x.append(m.Var(1, lb=0.1))
    x += [m.Var(0.5, lb=0.1) for _ in range(3)]
    x.append(m.Var(1.1, lb=0.1))
    x += [m.Var(0.1, lb=0.1) for _ in range(4)]
    x.append(m.Var(0.3, lb=0.1))
    x += [m.Var(0.1, lb=0.1) for _ in range(4)]
    x.append(m.Var(0.2, lb=0.1))
    x += [m.Var(0.1, lb=0.1) for _ in range(13)]
    x.append(m.Var(0.7, lb=0.1))
    x.append(m.Var(0.1, lb=0.1))
    x.append(m.Var(0.2, lb=0.1))
    x.append(m.Var(0.3, lb=0.1))
    x.append(m.Var(0.2, lb=0.1))
    x.append(m.Var(0.1, lb=0.1))
    x += [m.Var(0.2, lb=0.1) for _ in range(2)]
    x += [m.Var(0.1, lb=0.1) for _ in range(12)]
    x.append(m.Var(0.2, lb=0.1))
    x += [m.Var(0.1, lb=0.1) for _ in range(4)]
    x += [m.Var(0.1) for _ in range(3)]
    x.append(m.Var(0.7))
    x.append(m.Var(0.9))
    x.append(m.Var(1))
    x.append(m.Var(0.3))
    x.append(m.Var(1.3))
    x.append(m.Var(0.6))
    x.append(m.Var(0.9))
    x.append(m.Var(0.4))
    x += [m.Var(0.5) for _ in range(2)]
    x.append(m.Var(0.4))
    x.append(m.Var(1.1))
    x += [m.Var(0.5) for _ in range(3)]
    x.append(m.Var(1.1))
    x.append(m.Var(0.7))
    x.append(m.Var(0.8))
    x.append(m.Var(0.7))
    x.append(m.Var(1.2))
    x.append(m.Var(0.2))
    x.append(m.Var(0.3))
    x.append(m.Var(0.2))
    x.append(m.Var(0.1))
    x += [m.Var(0.2) for _ in range(2)]
    x.append(m.Var(0.1))
    x.append(m.Var(0.9))
    x.append(m.Var(0.7))
    m.Equation(x[85] - x[0] == 0)
    m.Equation(x[86] - x[1] == 0)
    m.Equation(x[87] - x[2] == 0)
    m.Equation(x[88] - x[3] == 0)
    m.Equation(x[84] - x[4] - x[5] - x[6] - x[7] + x[89] == 0)
    m.Equation(x[90] - x[8] - x[9] - x[10] - x[11] == 0)
    m.Equation(x[91] - x[12] - x[13] - x[14] == 0)
    m.Equation(x[92] - x[15] - x[16] - x[17] - x[18] - x[19] == 0)
    m.Equation(x[93] - x[20] == 0)
    m.Equation(x[94] - x[21] == 0)
    m.Equation(x[95] - x[22] - x[23] - x[24] - x[25] == 0)
    m.Equation(x[96] - x[26] - x[27] == 0)
    m.Equation(x[97] - x[28] - x[29] == 0)
    m.Equation(x[98] - x[30] == 0)
    m.Equation(x[99] - x[31] - x[32] == 0)
    m.Equation(x[100] - x[33] == 0)
    m.Equation(x[101] - x[34] == 0)
    m.Equation(x[102] - x[35] == 0)
    m.Equation(x[103] - x[36] == 0)
    m.Equation(x[104] - x[37] - x[38] - x[39] - x[40] - x[41] == 0)
    m.Equation(x[105] - x[42] - x[43] - x[44] - x[45] - x[46] - x[47] - x[48] == 0)
    m.Equation(x[106] - x[49] - x[50] - x[51] - x[52] - x[53] - x[54] - x[55] == 0)
    m.Equation(x[107] - x[56] - x[57] - x[58] - x[59] - x[60] - x[61] == 0)
    m.Equation(x[108] - x[62] == 0)
    m.Equation(x[109] - x[63] == 0)
    m.Equation(x[110] - x[64] == 0)
    m.Equation(x[111] - x[65] == 0)
    m.Equation(x[112] - x[66] == 0)
    m.Equation(x[113] - x[67] == 0)
    m.Equation(x[114] - x[68] == 0)
    m.Equation(x[115] - x[69] - x[70] - x[71] - x[72] - x[73] - x[74] - x[75] - x[76] - x[77] == 0)
    m.Equation(x[116] - x[78] - x[79] - x[80] - x[81] - x[82] - x[83] == 0)
    m.Equation(x[7] - x[85] == 0)
    m.Equation(x[6] - x[86] == 0)
    m.Equation(x[5] - x[87] == 0)
    m.Equation(x[4] - x[88] == 0)
    m.Equation(x[11] + x[14] + x[19] - x[89] == 0)
    m.Equation(x[13] + x[18] + x[20] + x[25] + x[83] - x[90] == 0)
    m.Equation(x[10] + x[17] + x[24] - x[91] == 0)
    m.Equation(x[9] + x[12] + x[21] + x[23] + x[82] - x[92] == 0)
    m.Equation(x[41] + x[48] + x[55] + x[61] - x[93] == 0)
    m.Equation(x[47] + x[54] + x[60] - x[94] == 0)
    m.Equation(x[40] + x[46] + x[53] - x[95] == 0)
    m.Equation(x[0] + x[39] + x[45] + x[52] + x[59] - x[96] == 0)
    m.Equation(x[1] + x[38] + x[44] + x[51] + x[58] - x[97] == 0)
    m.Equation(x[2] + x[43] + x[50] + x[57] - x[98] == 0)
    m.Equation(x[3] + x[37] + x[42] + x[49] + x[56] - x[99] == 0)
    m.Equation(x[27] + x[77] - x[100] == 0)
    m.Equation(x[29] + x[76] - x[101] == 0)
    m.Equation(x[30] + x[75] - x[102] == 0)
    m.Equation(x[32] + x[74] - x[103] == 0)
    m.Equation(x[33] + x[62] - x[104] == 0)
    m.Equation(x[34] + x[63] - x[105] == 0)
    m.Equation(x[35] + x[64] - x[106] == 0)
    m.Equation(x[36] + x[65] - x[107] == 0)
    m.Equation(x[73] + x[81] - x[108] == 0)
    m.Equation(x[72] + x[80] - x[109] == 0)
    m.Equation(x[71] + x[79] - x[110] == 0)
    m.Equation(x[78] - x[111] == 0)
    m.Equation(x[26] + x[70] - x[112] == 0)
    m.Equation(x[28] + x[69] - x[113] == 0)
    m.Equation(x[31] - x[114] == 0)
    m.Equation(x[16] - x[115] == 0)
    m.Equation(x[8] + x[15] + x[22] + x[66] + x[67] + x[68] - x[84] - x[116] == 0)
    t0 = m.Intermediate(x[0]*(m.log(x[0]/175726) - 1) + x[1]*(m.log(x[1]/140841) - 1) + x[2]*(m.log(x[2]/12891) - 1)
        + x[3]*(m.log(x[3]/273191) - 1) + x[4]*(m.log(x[4]/273191) - 1) + x[5]*(m.log(x[5]/12891) - 1)
        + x[6]*(m.log(x[6]/140841) - 1) + x[7]*(m.log(x[7]/175726) - 1) + x[8]*(m.log(x[8]/4759) - 1)
        + x[9]*(m.log(x[9]/380) - 1) + x[10]*(m.log(x[10]/3859) - 1) + x[11]*(m.log(x[11]/520758) - 1)
        + x[12]*(m.log(x[12]/9940) - 1) + x[13]*(m.log(x[13]/6164) - 1) + x[14]*(m.log(x[14]/63118) - 1)
        + x[15]*(m.log(x[15]/2738) - 1) + x[16]*(m.log(x[16]/71083) - 1) + x[17]*(m.log(x[17]/10153) - 1)
        + x[18]*(m.log(x[18]/9294) - 1) + x[19]*(m.log(x[19]/4367) - 1) + x[20]*(m.log(x[20]/442511) - 1)
        + x[21]*(m.log(x[21]/84668) - 1) + x[22]*(m.log(x[22]/48524) - 1) + x[23]*(m.log(x[23]/2645) - 1)
        + x[24]*(m.log(x[24]/65210) - 1) + x[25]*(m.log(x[25]/71528) - 1) + x[26]*(m.log(x[26]/74346) - 1)
        + x[27]*(m.log(x[27]/226846) - 1) + x[28]*(m.log(x[28]/58725) - 1)
        + x[29]*(m.log(x[29]/410017) - 1) + x[30]*(m.log(x[30]/52774) - 1)
        + x[31]*(m.log(x[31]/31847) - 1) + x[32]*(m.log(x[32]/416672) - 1)
        + x[33]*(m.log(x[33]/228906) - 1) + x[34]*(m.log(x[34]/437902) - 1)
        + x[35]*(m.log(x[35]/53520) - 1) + x[36]*(m.log(x[36]/434014) - 1)
        + x[37]*(m.log(x[37]/11928) - 1) + x[38]*(m.log(x[38]/46747) - 1) + x[39]*(m.log(x[39]/22284) - 1)
        + x[40]*(m.log(x[40]/19093) - 1) + x[41]*(m.log(x[41]/131949) - 1)
        + x[42]*(m.log(x[42]/29947) - 1) + x[43]*(m.log(x[43]/982) - 1) + x[44]*(m.log(x[44]/175800) - 1)
        + x[45]*(m.log(x[45]/30274) - 1) + x[46]*(m.log(x[46]/161094) - 1) + x[47]*(m.log(x[47]/7203) - 1)
        + x[48]*(m.log(x[48]/173359) - 1) + x[49]*(m.log(x[49]/18971) - 1)
        + x[50]*(m.log(x[50]/32905) - 1) + x[51]*(m.log(x[51]/21978) - 1) + x[52]*(m.log(x[52]/9613) - 1)
        + x[53]*(m.log(x[53]/7720) - 1) + x[54]*(m.log(x[54]/2846) - 1) + x[55]*(m.log(x[55]/19522) - 1)
        + x[56]*(m.log(x[56]/114482) - 1) + x[57]*(m.log(x[57]/5996) - 1) + x[58]*(m.log(x[58]/83376) - 1)
        + x[59]*(m.log(x[59]/63295) - 1) + x[60]*(m.log(x[60]/74619) - 1)
        + x[61]*(m.log(x[61]/117681) - 1) + x[62]*(m.log(x[62]/3095) - 1)
        + x[63]*(m.log(x[63]/140757) - 1) + x[64]*(m.log(x[64]/60035) - 1)
        + x[65]*(m.log(x[65]/25435) - 1) + x[66]*(m.log(x[66]/77587) - 1) + x[67]*(m.log(x[67]/58884) - 1)
        + x[68]*(m.log(x[68]/31847) - 1) + x[69]*(m.log(x[69]/159) - 1) + x[70]*(m.log(x[70]/3241) - 1)
        + x[71]*(m.log(x[71]/2138) - 1) + x[72]*(m.log(x[72]/16583) - 1) + x[73]*(m.log(x[73]/929) - 1)
        + x[74]*(m.log(x[74]/17342) - 1) + x[75]*(m.log(x[75]/746) - 1) + x[76]*(m.log(x[76]/27885) - 1)
        + x[77]*(m.log(x[77]/2060) - 1) + x[78]*(m.log(x[78]/25435) - 1) + x[79]*(m.log(x[79]/57897) - 1))
    t1 = m.Intermediate(x[80]*(m.log(x[80]/124174) - 1) + x[81]*(m.log(x[81]/2166) - 1) + x[82]*(m.log(x[82]/2) - 1)
        + x[83]*(m.log(x[83]/259) - 1) + x[84]*(m.log(x[84]/14406) - 1))
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
