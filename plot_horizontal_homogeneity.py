# scatterplot.py
import numpy as np
# import pylab as P
import matplotlib.pyplot as P
import csv

# in order to obtain the files *.xy, use the following command in openFoam case:
# postProcess -latestTime -func sampleDict 
# Nb : the command is based on file (case directory)/system/sampleDict

# inlet velocity data
f = open("inlet_profile_U.xy", "r")
lines = f.read().split("\n") # "\r\n" if needed

nbpts = len(lines)
nbpts = nbpts - 1
Ux_in = np.zeros(nbpts)
y_axes = np.zeros(nbpts)
i = 0
for line in lines:
    if line != "": # add other needed checks to skip titles
        cols = line.split("\t")
        y_axes[i] = cols[0]
        Ux_in[i] = cols[1]
        i = i + 1

# outlet velocity data
f = open("outlet_profile_U.xy","r")
lines = f.read().split("\n") # "\r\n" if needed

nbpts = len(lines)
nbpts = nbpts - 1
Ux_out = np.zeros(nbpts)
y_outlet_U = np.zeros(nbpts)
i = 0
for line in lines:
    if line != "": # add other needed checks to skip titles
        cols = line.split("\t")
        y_outlet_U[i] = cols[0]
        Ux_out[i] = cols[1]
        i = i + 1


# inlet epsilon data
f = open("inlet_profile_epsilon_k.xy", "r")
lines = f.read().split("\n") # "\r\n" if needed

nbpts = len(lines)
nbpts = nbpts - 1
epsi_in = np.zeros(nbpts)
y_in_epsi = np.zeros(nbpts)
i = 0
for line in lines:
    if line != "": # add other needed checks to skip titles
        cols = line.split("\t")
        y_in_epsi[i] = cols[0]
        epsi_in[i] = cols[1]
        i = i + 1


# outlet epsilon data
f = open("outlet_profile_epsilon_k.xy", "r")
lines = f.read().split("\n") # "\r\n" if needed

nbpts = len(lines)
nbpts = nbpts - 1
epsi_out = np.zeros(nbpts)
y_out_epsi = np.zeros(nbpts)
i = 0
for line in lines:
    if line != "": # add other needed checks to skip titles
        cols = line.split("\t")
        y_out_epsi[i] = cols[0]
        epsi_out[i] = cols[1]
        i = i + 1


# inlet k data
f = open("inlet_profile_epsilon_k.xy", "r")
lines = f.read().split("\n") # "\r\n" if needed

nbpts = len(lines)
nbpts = nbpts - 1
k_in = np.zeros(nbpts)
y_in_k = np.zeros(nbpts)
i = 0
for line in lines:
    if line != "": # add other needed checks to skip titles
        cols = line.split("\t")
        y_in_k[i] = cols[0]
        k_in[i] = cols[2]
        i = i + 1

# outlet k data
f = open("outlet_profile_epsilon_k.xy", "r")
lines = f.read().split("\n") # "\r\n" if needed

nbpts = len(lines)
nbpts = nbpts - 1
k_out = np.zeros(nbpts)
y_out_k = np.zeros(nbpts)
i = 0
for line in lines:
    if line != "": # add other needed checks to skip titles
        cols = line.split("\t")
        y_out_k[i] = cols[0]
        k_out[i] = cols[2]
        i = i + 1

fig, axes = P.subplots(1,3,figsize=(12,4))

# plotting velocity
axes[0].plot(Ux_in,y_axes,Ux_out,y_outlet_U,'--',color='black',linewidth=1)
axes[0].set_ylim(0, 60)
axes[0].set_xlim(0,8)
axes[0].grid()
axes[0].set_title("streamwise velocity")
# axes[0].minorticks_on()
# axes[0].set_xticks([0, 2, 4, 6, 8])
axes[0].set_xlabel('$U[m/s]$',fontsize=10)
axes[0].set_ylabel('$z[m]$',fontsize=10)
axes[0].legend([r'inlet',r'outlet'],frameon=True, loc='upper left')

# plotting k
axes[1].plot(k_in,y_in_k,k_out,y_out_k,'--',color='black',linewidth=1)
axes[1].set_ylim(0, 60)
axes[1].set_xlim(0.29,0.33)
axes[1].grid()
axes[1].set_title("turbulent kinetic energy")
axes[1].set_xticks([0.29, 0.30, 0.31, 0.32, 0.33])
# axes[1].minorticks_on()
axes[1].set_xlabel('$k[m^{2}/s^{2}]$',fontsize=10)
axes[1].set_ylabel('$z[m]$',fontsize=10)
# axes[1].legend([r'inlet',r'outlet'],bbox_to_anchor=(0.2,1),frameon=True, loc='upper left')


# plotting epsilon
axes[2].plot(epsi_in,y_in_epsi,epsi_out,y_out_epsi,'--',color='black', linewidth=1)
axes[2].set_ylim(0, 60)
axes[2].set_xlim(0,0.2)
axes[2].grid()
axes[2].set_title("turbulence dissipation rate")
# axes[2].minorticks_on()
#axes[2].set_xticks([0.00, 1.20])
axes[2].set_xlabel('$\epsilon[m^{2}/s^{3}]$',fontsize=10)
axes[2].set_ylabel('$z[m]$',fontsize=10)
# axes[2].legend([r'inlet',r'outlet'],frameon=True, loc='upper right')

fig.savefig("horizontal_homogeneity.pdf", dpi=600, bbox_inches='tight')
