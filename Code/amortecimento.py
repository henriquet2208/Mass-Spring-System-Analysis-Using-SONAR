import serial
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal


# Serial port
ser = serial.Serial( 'com6', 9600 )

# Acquire N samples (data)
t_data = []
d_data = []

N = 1000

n = 0
while (n < N):
    if ( ser.inWaiting() > 0 ):
        data = ser.readline()[:-2]
        t_ms, d_mm = data.split()
        #print (t_ms, d_mm)
        t_data.append( float(t_ms) )
        d_data.append( float(d_mm) )
        n += 1 

# SONAR raw data:
dados = np.c_[t_data, d_data]

# Save data to file
outputFilename = 'amortecimento.dat'
np.savetxt( outputFilename, dados, fmt='%d', delimiter=" ")

# ==================================================================

# Load DATA from file
inputFilename = 'amortecimento.dat'
data = np.loadtxt( inputFilename, dtype=np.int, delimiter=" ")

time_ms = data[:,0]
dist_mm = data[:,1]
N = len( time_ms )

# Plot DATA
fig = plt.figure()
fig.add_subplot(1,1,1)
titulo = ('SONAR raw data (N = %d)')%(N)
plt.title(titulo, fontsize=14 )
plt.xlabel('Time, t (ms)', fontsize=14 )
plt.ylabel('Distance, d (mm)', fontsize=14 )
plt.plot(time_ms, dist_mm, marker='.', linestyle='-', label="SONAR data")
plt.axhline(y = np.mean(dist_mm), linewidth=1, linestyle='-' )
plt.axhline(y = 0, color='k', linewidth=1, linestyle='-' )
plt.legend()
plt.grid(True)
#plt.show()

# Save FIG to PNG file
outputFilename = 'peaks.png'
plt.savefig( outputFilename, bbox_inches='tight')

# Save FIG to PDF file
outputFilename = 'amortecimento.pdf'
plt.savefig( outputFilename, bbox_inches='tight')

plt.show()

# -----------------------

def FindPeaks1(X,Y):
    peakidxs = signal.find_peaks_cwt(Y, np.arange(1,70))
    t_data = X[peakidxs]
    d_data = Y[peakidxs]
    return t_data, d_data


