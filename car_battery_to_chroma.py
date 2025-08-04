import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import automotive_transient_GPIB

# Load the raw trace
df = pd.read_csv('drops.csv')     #_exponential_less_curved 
t_raw = df['Time_s'].to_numpy()    # seconds
v_raw = df['drop_7V'].to_numpy() # volts #ExpLessCurved

# Define PSU step size
step_time_s = 0.025
t_uniform = np.arange(t_raw[0], t_raw[-1], step_time_s)

# Interpolate onto that grid
v_uniform = np.interp(t_uniform, t_raw, v_raw)

# Round & clamp to PSU’s min/max voltage
psu_min_v, psu_max_v = 0, 20 
voltage_points = np.clip(np.round(v_uniform, decimals=2), psu_min_v, psu_max_v)
# voltage_points[38] = 4

# voltage_points[39] = 4.1

#print(voltage_points)


############### Quick Preview ###############
plt.figure(figsize=(8,4))
plt.step(t_uniform, voltage_points, where='post')
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)')
plt.title('Discretized Crank Transient for PSU')
plt.grid(True)
plt.show()


############# Playing back on Chroma ##############
# automotive_transient_GPIB.simulate_crank_transient(
#     'GPIB0::4::INSTR',
#     voltage_points.tolist(),
#     step_ms= 10,
#     i_limit= 2
# )

