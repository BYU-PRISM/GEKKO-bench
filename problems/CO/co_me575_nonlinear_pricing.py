# co_me575_nonlinear_pricing
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  nonlinear pricing
# Type:         NLP, minimize
# Solver size:  2 variables (0 integer), 1 equation, 0 slacks
# Features:     steady-state optimization; nonlinear equations
# Reference:    -9343.9463093, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/me575/index.php/Main/NonlinearPricing
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/me575/index.php/Main/NonlinearPricing
# maximize profit with demand curve (NLP)
from gekko import GEKKO
m = GEKKO()

p = m.Var(lb=50)  # price
d = m.Var(lb=100) # demand
m.Equation(d == 3.777178e6*p**(-2.154))
m.Maximize((p-50)*d)

m.solve()
print('Solution')
price = p.value[0]
obj = -m.options.objfcnval
print(f'Price: ${price:0.2f}')
print(f'Profit: ${obj:0.2f}')
