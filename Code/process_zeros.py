# Process_zeros.py

import numpy as np
import matplotlib.pyplot as plt

# Leitura dos dados

inputFilename = 'amortecimento.dat'
print('')
print('Reading:', inputFilename)
print('')

dados = np.loadtxt(inputFilename, dtype=float, delimiter=' ', skiprows=0)

time_ms = dados[:,0]
dist_mm = dados[:,1]

time_s = 0.001*time_ms
dist_m = 0.001*dist_mm

d0 = np.mean(dist_m)
ampl_m = d0 - dist_m

# Find Zero crossings
# -----------------------------------------------
zero_crossings = np.where( np.diff ( np.sign(ampl_m) ) )[0] #indices

# Previous points
tc1 = time_s[zero_crossings]
yc1 = ampl_m[zero_crossings]

# Next points
tc2 = time_s[zero_crossings+1]
yc2 = ampl_m[zero_crossings+1]

# Cálculo dos zeros
t_cross = tc1 + yc1*(tc2 - tc1)/(yc1 - yc2)
y_cross = 0.0*np.ones ( len(t_cross) )

print(t_cross)
print('')

# Period T_osc
# -----------------------------------------------

diff_t_cross = np.diff ( t_cross )
N = len( diff_t_cross )
factor = 1.0

T_osc_avg = 2*np.mean ( diff_t_cross ) #média
T_osc_std = 2*np.std ( diff_t_cross ) #desvio padrão
T_osc_inc = factor * T_osc_std/np.sqrt(N) #incerteza
T_osc_rel = 100*T_osc_inc/T_osc_avg      #incerteza relativa, em %

print ('T_osc (s)= %.3f ± %.3f (%.1f%%)' % (T_osc_avg, T_osc_inc, T_osc_rel) )
print('')
print ('N =', N)
print('')

# Plot da amplitude vs tempo
# -----------------------------------------------
fig = plt.figure()
fig.add_subplot(1,1,1)
titulo = ('T_cross (s) = %.3f ± %.3f s (%.1f%%)')% (T_osc_avg, T_osc_inc, T_osc_rel) 
plt.title(titulo, fontsize = 14)
plt.xlabel('Time, t (s)', fontsize=14 )
plt.ylabel('Amplitude, x (m)', fontsize=14 )
plt.plot(time_s, ampl_m, marker='', linestyle='-', label="data")
plt.scatter(tc1, yc1, 20, c='r', marker= 'o', label="prev")
plt.scatter(t_cross, y_cross, 20, c='k', marker= 'x', label="cross")
plt.scatter(tc2, yc2, 20, c='b', marker= 'o', label="next")
plt.axis([0, 30, -0.15, 0.15])
plt.axhline(y = 0, color='k', linewidth=1, linestyle='-' )

plt.legend()
plt.grid(True)
plt.show()

outputFilename = "plot_zeros.png"
print ("Writing:", outputFilename)
plt.savefig(outputFilename, bbox_inches='tight')
