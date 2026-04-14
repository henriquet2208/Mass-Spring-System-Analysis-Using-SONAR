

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

inputFilename = 'hooke.dat'
outputFilename = 'hooke.png'


#leitura dos dados
#--------------------------------------------------------------------
N = 11

print('Reading:', inputFilename)
print('')
dados = np.loadtxt(inputFilename, dtype = float)
mass_g = dados[:, 0]
elongation_mm = dados[:, 1]
#print(dados)



#Linear regression
#--------------------------------------------------------------------
# a =  ALPHA; b = BETA


res = stats.linregress (mass_g, elongation_mm)
a = res.slope     # mm/ms
b = res.intercept  # mm
rr = res.rvalue**2    # squared cooef
u_a = res.stderr  # mm/ms
u_b = res.intercept_stderr # mm
u_rel_a = u_a/a * 100
u_rel_b = u_b/b * 100

k = a*9.81

mystr = 'K(N/m) = %0.1f ± %0.1f (%0.1f %%)' %(k, u_a, u_rel_a)
print (mystr)
print('')
print('alpha = ', a, u_a, u_rel_a)
print('beta = ', b, u_b, u_rel_b)
print('r2 = ', rr)
print('')

#Speed of sound
#--------------------------------------------------------------------

k=9.81*a

desv_pad_k = np.std(k)

#u_k = desv_pad_k / np.sqrt((k))


print('k = (N/m)', k)
#print('u_k = (N/m)', u_k)
print('')

#Figure Output


x = range(0, 3)
y = [a*xi + b for xi in x]

x_text = 40
y_text = 10



fig = plt.figure()

plt.text(x_text, y_text, f"y = {a}x + {b}", fontsize=12)

legendas = ['experimental', 'linear fit']
titulo = ('k = %0.1f ± %0.1f (N/m)\n(%0.1f %%, R² = %f)')%(k, u_a, u_rel_a, rr)
plt.title(titulo, fontsize=14)
plt.xlabel ('Elongation, $x$ (mm)', fontsize = 14)
plt.ylabel('Mass, ($g$)', fontsize = 14)
plt.plot(mass_g, elongation_mm, c='b' , linestyle = '-', label=legendas[1])
plt.plot(mass_g, elongation_mm, c='r' ,marker='.', linestyle = '', label=legendas[0])
plt.axis([0, 300, 0, 120])
plt.legend()
plt.grid(True)

outputFilename = "plot_hooke.png"
print ("Writing:", outputFilename)
plt.savefig(outputFilename, bbox_inches='tight')
