

#calibration.py

#1. leitura dos dados do ficheiro calibration.dat
#2. linear regression
#3. cálculo de incertezas
#4. v_som
#5. scatter plot dos dados
#6. plot da regressão linear

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

inputFilename = 'calibration.dat'
outputFilename = 'calibration.png'


#leitura dos dados
#--------------------------------------------------------------------
N = 12

print('Reading:', inputFilename)
print('')
dados = np.loadtxt(inputFilename, dtype = float)
dist_mm = dados[:, 0]
time_ms = dados[:, 1]
#print(dados)



#Linear regression
#--------------------------------------------------------------------
# a =  ALPHA; b = BETA


res = stats.linregress (dist_mm, time_ms)
a = res.slope     # mm/ms
b = res.intercept  # mm
rr = res.rvalue**2    # squared cooef
u_a = res.stderr  # mm/ms
u_b = res.intercept_stderr # mm
u_rel_a = u_a/a * 100
u_rel_b = u_b/b * 100

mystr = 'a (mm/ms) = %0.1f ± %0.1f (%0.1f %%)' %(a, u_a, u_rel_a)
print (mystr)
print('')
print('α = ', a, u_a, u_rel_a)
print('β = ', b, u_b, u_rel_b)
print('R² = ', rr)
print('')

#Speed of sound
#--------------------------------------------------------------------

v_som = 2*a
u_som = 2*u_a
u_rel_som = 2*u_rel_a
print('v_som = (m/s)', v_som)
print('u_som = (m/s)', u_som)
print('u_rel_som(%) = ', u_rel_som)
print('')

#Figure Output


x = range(0, 3)
y = [a*xi + b for xi in x]

x_text = 0.3
y_text = 400

fig = plt.figure()
plt.text(x_text, y_text, f"y = {a}x + {b}", fontsize=12)
legendas = ['experimental', 'linear fit']
titulo = ('V_som = %0.1f ± %0.1f (m/s) \n(%0.1f %%, R² = %f)' %(v_som, u_som, u_rel_som, rr))
plt.title(titulo, fontsize=14)
plt.xlabel ('Echo time, $t_(eco)$ (ms)', fontsize = 14)
plt.ylabel('Distance, $d$ (mm)', fontsize = 14)
plt.plot(dist_mm, time_ms, c='b' , linestyle = '-', label=legendas[1])
plt.plot(dist_mm, time_ms, c='r' ,marker='.', linestyle = '', label=legendas[0])
plt.axis([0, 3, 0, 550])
plt.legend()
plt.grid(True)


outputFilename = "plot_calibration.png"
print ("Writing:", outputFilename)
plt.savefig(outputFilename, bbox_inches='tight')
