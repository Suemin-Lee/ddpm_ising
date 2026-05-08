#!/usr/bin/env python
# coding: utf-8
import numpy as np
import matplotlib.pyplot as plt
import random
import sys
import os
if not os.path.exists('data/'):
    os.mkdir('data')


def initial_energy(lattice):
    energy = 0
    J=1
    n= len(lattice)
    for i in range(n-1):
        for j in range(n-1):

            si_0,si_2= i-1,i+1
            sj_0,sj_2= j-1,j+1

            if i==0: si_0 = n-1
            elif i==n-1: si_2 = 0 
            elif j==0: sj_0 = n-1
            elif j==n-1: sj_2 = 0

            left_n = lattice[si_0,j]
            right_n = lattice[si_2,j]
            bottom_n = lattice[i,sj_0]
            top_n = lattice[i,sj_2]

            energy = energy -J*lattice[i,j]*(left_n + right_n + bottom_n + top_n)
    return energy


def ising(lattice_size, iterations ,T):
    
    lattice = np.random.choice([1, -1], size=(lattice_size, lattice_size))
    n = len(lattice)
    energy = initial_energy(lattice)/2
    energy_saved = []
    
    magnitization_saved = []
    magnitization = np.sum(lattice)  
    
    for x in range(iterations):
                    
        i, j = np.random.randint(0, n, size=2)

        # Periodic Boundary Condition
        spin_neighbors = lattice[(i - 1) % n, j] + lattice[(i + 1) % n, j] \
                       + lattice[i, (j - 1) % n] + lattice[i, (j + 1) % n]

        delE = 2*lattice[i, j]*spin_neighbors

        if delE < 0 or np.random.random() < np.exp(-delE/T):
            lattice[i, j] = -lattice[i, j]

            energy += delE
            magnitization += 2*lattice[i, j]
        else: energy += 0

        energy_saved.append(energy)    
        magnitization_saved.append(magnitization)
    
    return lattice, energy_saved, magnitization_saved


n_sample = 500
lattice_list_low = []
lattice_list_high = []

for ns in range(n_sample):
    Temperature =[1.8, 3.0]
#     iterations = 5000000
#     iterations = 10000000
    iterations = 5000000
    equilibration = int(iterations*0.5)

    plt.figure(figsize=(14,4))

    T_onsagar = 2.268
    binder_cumulant_list = []

    # for lattice_size in lattice_n:
    lattice_size = 16
    avg_magnitization = []
    avg_energy = []
    avg_energy2=[]
    heat_capcity_list = []

    for i, T in enumerate(Temperature):
        print('Currently.... T = ' ,T)
        lattice, energy, magnitization = ising(lattice_size, iterations, T)

        magnitization = np.array(magnitization)[equilibration:]/lattice_size**2 #take the converged results
        energy = np.array(energy)[equilibration:]/lattice_size**2
        energy_2 = [e**2 for e in energy]

        avg_mag = np.sum(np.abs(magnitization)) / (iterations-equilibration)#/lattice_size**2
        avg_magnitization.append(avg_mag)

        ave_e = np.sum(energy) / (iterations-equilibration)#/lattice_size**2
        avg_energy.append(ave_e)

        ave_e2 = np.sum(energy_2)/ (iterations-equilibration)#/lattice_size**4
        avg_energy2.append(ave_e2)

        heat_capcity = (ave_e2-ave_e**2)/T**2
        heat_capcity_list.append(heat_capcity)

        T_lattice = np.array([[T] * lattice_size for _ in range(lattice_size)])
        
        
        if T==Temperature[0]:  
            lattice_low = np.array([lattice,T_lattice])
            lattice_list_low.append(lattice_low)
            
        elif T==Temperature[1]:  
            lattice_high = np.array([lattice,T_lattice])
            lattice_list_high.append(lattice_high)
        
        
    if (ns+1)%100==0:
        for T in Temperature: 
            lattice_name =  f'L_size_{lattice_size}_T_{T:.1f}_N_{ns+1}'
            np.save(f'data/{lattice_name}.npy', lattice_list_low if T == Temperature[0] else lattice_list_high)         
