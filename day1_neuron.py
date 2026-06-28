# Importing our tools
# numpy = math toolbox, matplotlib = graph drawing toolbox
import numpy as np
import matplotlib.pyplot as plt

# TIME SETUP
# We simulate 1000 milliseconds (1 second)
# Each step is 1 millisecond
dt = 1.0  # one step = 1 millisecond
t = np.arange(0, 1000, dt)  # creates [0,1,2,3...999]

# NEURON SETTINGS
# These are the properties of our neuron
tau = 20.0    # how fast voltage decays (milliseconds)
V_rest = -70.0  # resting voltage (millivolts) - neuron doing nothing
V_threshold = -55.0  # if voltage crosses this, neuron fires
V_reset = -70.0  # after firing, voltage resets back to this

# SETUP
V = V_rest  # neuron starts at resting voltage
voltage_record = []  # empty list to record voltage at each step

# INPUT CURRENT
# We give the neuron a constant signal of 2.0
I = 2.0

# SIMULATION LOOP
# This runs 1000 times (once per millisecond)
for i in range(len(t)):

    # This is the LIF equation - the math of how a neuron works
    # Voltage changes based on current input and natural decay
    dV = (-(V - V_rest) + I * 10) / tau
    V = V + dV * dt

    # Did voltage cross the threshold? Neuron fires!
    if V >= V_threshold:
        V = V_reset  # reset voltage after firing

    # Record voltage at this moment
    voltage_record.append(V)

# DRAWING THE GRAPH
plt.figure(figsize=(12, 4))
plt.plot(t, voltage_record, color='blue')
plt.axhline(y=V_threshold, color='red', linestyle='--', label='Threshold')
plt.xlabel("Time (milliseconds)")
plt.ylabel("Voltage (millivolts)")
plt.title("My First Neuron Simulation - Day 1")
plt.legend()
plt.show()