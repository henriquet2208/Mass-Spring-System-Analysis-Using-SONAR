# Process_peaks.py

import numpy as np
import matplotlib.pyplot as plt
import peakutils
from scipy.optimize import curve_fit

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

# Find peaks (peakutils)

def FindPeaksUtils(t,y):
    indexes = peakutils.indexes(y, thres = 0.5, min_dist = 10)
    t_maxs = t[indexes]
    y_maxs = y[indexes]
    return t_maxs, y_maxs

# PEAKS (t_maxs, y_maxs)
t_maxs, y_maxs = FindPeaksUtils(time_s, ampl_m)

# Period T_osc
# -----------------------------------------------

diff_t_maxs = np.diff ( t_maxs )
N = len( diff_t_maxs )
factor = 1.0

T_osc_avg = 2*np.mean ( diff_t_maxs ) #média
T_osc_std = 2*np.std ( diff_t_maxs ) #desvio padrão
T_osc_inc = factor * T_osc_std/np.sqrt(N) #incerteza
T_osc_rel = 100*T_osc_inc/T_osc_avg      #incerteza relativa, em %

print ('T_osc (s)= %.3f pm %.3f (%.2f%%)' % (T_osc_avg, T_osc_inc, T_osc_rel) )
print('')
print ('N =', N)
print('')

#Exponential curve fitting (scipy.optimize.curve_fit)
#y_maxs = a*exp(-b*t_maxs)

def func(t, a, b, c):
    return a*np.exp(-b*t) + c

def func1(t, a, b, w, phi0):
    return a*np.exp(-b*t) + c


#curve interpolation based on peaks 
popt, pcov = curve_fit(func, t_maxs, y_maxs, [0.5, 0.1, 0.0])

a = popt[0]
b = popt[1]
c = popt[2]

print(a,b,c)
print('')

t_exp = time_s
y_exp = func(t_exp, *popt)

# coeficiente de amortecimento

gamma = 2*b
print('γ (s⁻¹) =', gamma)
print('')


# Plot da amplitude vs tempo
# -----------------------------------------------

fig = plt.figure()
fig.add_subplot(1,1,1)
titulo = ('T_osc (s) = %.3f ± %.3f s (%.1f%%)\nγ = %.2f s⁻¹')% (T_osc_avg, T_osc_inc, T_osc_rel, gamma) 
plt.title(titulo, fontsize = 14)
plt.xlabel('Time, t (s)', fontsize=11 )
plt.ylabel('Amplitude, x (m)', fontsize=11 )

plt.plot(time_s, ampl_m, marker='', linestyle='-', label="data")
plt.scatter(t_maxs, y_maxs, 20, c='r', marker='o', label="loc max")
plt.plot(t_exp, y_exp, label="exp fit")

plt.axhline(y = 0, color='k', linewidth=1, linestyle='-' )

plt.legend()
plt.grid(True)
plt.show()

outputFilename = "plot_peaks.png"
print ("Writing:", outputFilename)
plt.savefig(outputFilename, bbox_inches='tight')

