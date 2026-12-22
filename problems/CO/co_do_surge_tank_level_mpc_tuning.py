# co_do_surge_tank_level_mpc_tuning
#
# Set:          CO, APMonitor course and wiki examples (set N7)
# Application:  surge tank level, predictive control tuning
# Type:         LP, minimize
# Solver size:  2,265 variables (0 integer), 2,250 equations, 0 slacks
# Time points:  76
# Features:     dynamic optimization; differential equations; L1-norm objective; 40 solves in sequence
# Reference:    0.69359869359, local (the published script with its own solver choice, last solve)
# Checked:      solvers agree
# Source:       https://apmonitor.com/do/index.php/Main/ControllerTuning
#
# The rest of the file is the published script, unchanged.
# source: https://apmonitor.com/do/index.php/Main/ControllerTuning
# surge tank level MPC tuning full solution (MPC)
# import required libraries
import math as m
import numpy as np
from scipy.optimize import fsolve
from gekko import GEKKO
from matplotlib import pyplot as plt
from scipy.integrate import odeint
import random

# define the surge tank dimensions

tank_height = 3.0 # m
tank_diameter = 2.0 # m

# Cross-sectional area of cylindrical tank (m²)
tank_area = (m.pi / 4) * (tank_diameter ** 2) 

# define the non-linear model
def model(states, t, Q_W, Q_S, rho_S, Q_P):

    '''
    Computes mass and volume rate changes in a surge tank.
	'''

    # unpack the states
    mass, vol = states # mass in t and vol in m3

    # calculate the level %
    L = 100 * vol / (tank_height * tank_area)

    # Calculate density of material in tank (t/m3 equivalent to kg/L)
    rho_P = mass / vol

    # Density of dilution water
    rho_W = 1.0 # kg/L

    # Mass balance: input from dilution water and slurry minus output from product stream
    dmdt = (Q_W * rho_W + Q_S * rho_S - Q_P * rho_P) # t/min

    # Volume balance: sum of inflows minus outflow
    dvdt = Q_W + Q_S - Q_P # m3/min

    # prevent change in volume if tank is empty or overflowing
    if L <=0 or L >=100:
        dvdt = 0

    return [dmdt, dvdt]


# set the desired steady-state conditions
ss_rho_S = 2.0 # density of feed slurry (kg/L)
ss_rho_P = 1.6 # density of product (kg/L)
ss_Q_S = 1.5 # flow rate of slurry (m3/min)
ss_level = 50 # steady-state level of the tank (%)

# define a function used to solve for the steady-state

def steady_state(unknowns):

    """
    Computes the residuals for the steady-state mass and volume balance of a surge tank system.
    """

    Q_W, Q_P, mass, vol = unknowns # unknowns to solve for

    eqs = [0] * len(unknowns) # list of residuals with placeholder 0s

    derivs = model([mass, vol], 0, Q_W, ss_Q_S, ss_rho_S, Q_P)

    eqs[0] = derivs[0] # Mass derivative (should be zero at steady-state)
    eqs[1] = derivs[1] # Volume derivative (should be zero at steady-state)
    eqs[2] = ss_rho_P - mass / vol # Difference between target and calculated product density
    eqs[3] = ss_level - 100 * vol / (tank_height * tank_area) # Difference between target and calculated tank level

    return eqs

# Initial guess for the steady-state values:
guess = [1, 1, 10, 10]

# Solve the system of equations defined in the steady_state function
ss_sol = fsolve(steady_state, guess)

# Extract the steady-state dilution water flow rate
ss_Q_W = ss_sol[0]

# Extract the steady-state product flow rate
ss_Q_P = ss_sol[1]

# Extract the steady-state mass of the tank contents
ss_mass = ss_sol[2]

# Extract the steady-state volume of the tank contents
ss_vol = ss_sol[3]

##  CONTROLLER DEVELOPMENT ##

# create and configure gekko model
m = GEKKO(remote=False)
m.options.IMODE = 6
m.options.CV_TYPE = 1
# m.open_folder()
m.options.DIAGLEVEL = 0

tmax_gekko = 15
dt_gekko = 0.2
m.time = np.linspace(0,tmax_gekko,int(tmax_gekko / dt_gekko) + 1) # gekko model time span

controller_interval = 1.0 # how often the controller compute new control actions? (min)

m.options.MV_STEP_HOR = int(controller_interval / dt_gekko)

# create density variable
rho_P_gekko = m.CV(name = 'rho_P')
rho_P_gekko.value = ss_rho_P
rho_P_gekko.STATUS = 1
rho_P_gekko.WSPHI = 1
rho_P_gekko.WSPLO = 1
rho_P_gekko.WMEAS = 0
rho_P_gekko.FSTATUS = 1
rho_P_gekko.COST = 0
# rho_P_gekko.SP = ss_rho_P

density_db = 0.05 # density deadband (kg/L)
density_Hi_limit = ss_rho_P + density_db
density_Lo_limit = ss_rho_P - density_db

density_db_buffer = 0.035 # distance between SPs and limits

rho_P_gekko.SPHI = density_Hi_limit - density_db_buffer
rho_P_gekko.SPLO = density_Lo_limit + density_db_buffer

# create level variable
level_gekko = m.CV(name = 'level')
level_gekko.value = ss_level
# level_gekko.SP = 50
level_gekko.SPHI = 80
level_gekko.SPLO = 20
level_gekko.STATUS = 1
level_gekko.WSPHI = 10 # heavy penalties for exceeding level limits
level_gekko.WSPLO = 10
level_gekko.FSTATUS = 1
level_gekko.COST = 0

# create dilution water variable
Q_W_gekko = m.MV(name = 'QW')
Q_W_gekko.value = ss_Q_W
Q_W_gekko.STATUS = 1
Q_W_gekko.DCOST = 0.05
Q_W_gekko.LOWER = 0.0
Q_W_gekko.COST = 0
Q_W_gekko.MV_STEP_HOR = 0 # use global step horizon

# define the 1st-order density model parameters
Kp_model = -0.24 # Steady-state gain in density for a change in water flow ((g/L) / (m3/min))
tau_model = 0.8 # approximated as +- residence time

# define the internal controller equations
m.Equation((tank_area * tank_height) * level_gekko.dt() == 100 * (Q_W_gekko - ss_Q_W))
m.Equation(tau_model * rho_P_gekko.dt() == -(rho_P_gekko - ss_rho_P) + Kp_model*(Q_W_gekko - ss_Q_W))


##  CREATE FIGURE FOR PLOTTING ##

Fig, axs = plt.subplots(4,1, figsize = (1*7, 4*1.8), sharex = True)

# Subplot 0: Tank level
axs[0].axhline(level_gekko.SPHI, color='red', linestyle='--')
axs[0].axhline(level_gekko.SPLO, color='red', linestyle='--')
axs[0].set_ylim(0, 100)
axs[0].set_ylabel('Tank level (%)')

level_line, = axs[0].plot([],[], color = 'blue')
level_line_pred, = axs[0].plot([],[], color = 'blue', linestyle = '--')
now_line0 = axs[0].axvline([0])

# Subplot 1: Product density
axs[1].axhline(density_Hi_limit, color='red', linestyle='--')
axs[1].axhline(density_Lo_limit, color='red', linestyle='--')
axs[1].set_ylim(1.45, 1.75)
axs[1].set_ylabel('Product \ndensity (kg.L$^{-1}$)')

density_line, = axs[1].plot([],[], color = 'blue')
density_line_pred, = axs[1].plot([],[], color = 'blue', linestyle = '--')
now_line1 = axs[1].axvline([0])

# Subplot 2: Dilution water flow rate
axs[2].set_ylim(0.5, 1.6)
axs[2].set_ylabel('Dilution water \nflow rate (m$^3$.min$^{-1}$)')

water_line, = axs[2].plot([],[], color = 'blue')
water_line_pred, = axs[2].plot([],[], color = 'blue', linestyle = '--')

now_line2 = axs[2].axvline([0])

# Subplot 3: Feed slurry density (FIXED)
axs[3].set_ylim(1.75, 2.3)
axs[3].set_ylabel('Feed slurry \n density (kg.L$^{-1}$)')

slurry_density_line, = axs[3].plot([],[], color = 'blue')
now_line3 = axs[3].axvline([0])

# Set common x-axis
axs[-1].set_xlabel('Time (min)')
axs[-1].set_xlim(0,90)

##  SIMULATION ##

# set the simulation time frame
tsim = 90 # min
dt_sim = dt_gekko
nt = int(tsim/dt_sim) + 1
tspan = np.linspace(0, tsim, nt)

# set the random slurry densities at each time step
random.seed(5)
increments = [random.gauss(0, 0.018) for _ in range(nt - 1)]
rho_S = [ss_rho_S] + [ss_rho_S + sum(increments[:i]) for i in range(1, nt)]

# create data storage lists with placeholder 0s
Q_W = [0] * nt

rho_P = [0] * nt
rho_P[0] = ss_rho_P

level = [0] * nt
level[0] = ss_level

# inital states from which to start the simulation
states = [ss_mass, ss_vol]

# initial time of the next controller calculation
next_solve_time = 0 # min

# simulation loop
for i in range(nt-1):

    t = tspan[i]

    if t >= next_solve_time:

        level_gekko.MEAS = level[i]
        rho_P_gekko.MEAS = rho_P[i]

        m.solve(disp = False)
        # input('')
        Q_calc = Q_W_gekko.NEWVAL

        next_solve_time += controller_interval

    # hold constant values for slurry and product flow rates
    Q_S = ss_Q_S
    Q_P = ss_Q_P

    # integrate the non-linear model by one time step to calculate the new states
    states = odeint(model, states, [t, t+dt_sim], args = (Q_calc, Q_S, rho_S[i], Q_P))[-1].tolist()

    mass = states[0]
    volume = states[1]

    # store the data for the time step
    Q_W[i] = Q_calc
    rho_P[i+1] = mass / volume
    level[i+1] = 100 * volume / (tank_height * tank_area)

    # plotting

    level_line.set_data(tspan[:i], level[:i])
    level_line_pred.set_data(np.linspace(next_solve_time, next_solve_time + tmax_gekko, len(level_gekko.PRED)-1), level_gekko.PRED[1:])
    density_line.set_data(tspan[:i], rho_P[:i])
    density_line_pred.set_data(np.linspace(next_solve_time, next_solve_time + tmax_gekko, len(rho_P_gekko.PRED)-1), rho_P_gekko.PRED[1:])
    water_line.set_data(tspan[:i], Q_W[:i])
    water_line_pred.set_data(np.linspace(next_solve_time, next_solve_time + tmax_gekko, len(Q_W_gekko.PRED)-1), Q_W_gekko.PRED[1:])
    slurry_density_line.set_data(tspan[:i], rho_S[:i])

    now_line0.set_xdata([t])
    now_line1.set_xdata([t])
    now_line2.set_xdata([t])
    now_line3.set_xdata([t])

    plt.pause(0.2)
