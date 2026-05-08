import numpy as np
import matplotlib.pyplot as plt
import time
from tqdm import tqdm
import matplotlib.animation as animation

import sys
import os

if not os.path.exists('data/'):
    os.mkdir('data')

def initialize_spin_lattice(Nx, Ny):
    return np.random.choice([-1, 1], size=(Nx, Ny))

def get_energy(spin, eps, mu):
    # Compute the energy of the spin configuration.
    # J is the coupling constant, H is the external magnetic field.
    Nx, Ny = spin.shape
    energy = 0
    for i in range(Nx):
        for j in range(Ny):
            energy += -(eps/4) * spin[i, j] * (spin[(i+1)%Nx, j] + spin[i, (j+1)%Ny])
            energy += -(mu+8) * spin[i, j]
    return energy

def metropolis(spin, eps, mu, temperature):
    # Perform a single Metropolis update on the spin lattice.
    for _ in range(np.prod(spin.shape)):
        i = np.random.randint(Nx)
        j = np.random.randint(Ny)
        
        # Calculate the change in energy if the spin at (i, j) is flipped.
        delta_energy = 2 * (eps/4) * spin[i, j] * (spin[(i-1)%Nx, j] + spin[(i+1)%Nx, j] + spin[i, (j-1)%Ny] + spin[i, (j+1)%Ny]) + 2 * (mu+8) * spin[i, j]
        
        # Metropolis acceptance criterion.
        if delta_energy <= 0 or np.random.rand() < np.exp(-delta_energy / temperature):
            spin[i, j] *= -1

    return spin

def calculate_magnetization(spin):
    return np.mean(spin)

def calculate_num_particles(spin):
    lattice =  [[(x + 1) / 2 for x in row] for row in spin]
    return np.mean(lattice)

def simulate_ising_model(Nx, Ny, eps, mu, temperature, num_steps, equilibration_steps):
    spin = initialize_spin_lattice(Nx, Ny)

    # Equilibration steps to reach thermal equilibrium.
    for _ in range(equilibration_steps):
        spin = metropolis(spin, eps, mu, temperature)

    num_particles = []
    energy = []
#     for _ in tqdm(range(num_steps)):
    for _ in range(num_steps):
        spin = metropolis(spin, eps, mu, temperature)
        num_particles.append(calculate_num_particles(spin))
        energy.append(get_energy(spin, eps, mu))

        return spin, np.array(num_particles),  np.array(energy)


# Example usage:
lattice_size = 20
Nx,Ny = lattice_size,lattice_size
# Nx = 20  # Number of spins along the x-axis
# Ny = 20  # Number of spins along the y-axis
eps = 4.0  # Coupling constant
temperature = 5.0  # Temperature (controls the thermal fluctuations)
num_steps = 2500  # Number of Monte Carlo steps
equilibration_steps = 500  # Equilibration steps before measurements

save_low_lattice=[]
save_high_lattice=[]

n_samples = 2501

for ns in tqdm(range(n_samples)):
    # temperature_range = np.linspace(1,9,5)
    external_fields = np.linspace(-12, -4, 2)
    temperature = 5
    # num_steps, equilibration_steps = 100000,50000
    density = []
    frames = []

    for mu in external_fields:
        spin, num_particles, energy = simulate_ising_model(Nx, Ny, eps, mu, temperature, num_steps, equilibration_steps)
        density.append(num_particles.mean())  # Taking the absolute value of the mean magnetization
        frames.append(np.copy(spin)) 

        if mu==external_fields[0]: save_low_lattice.append(spin)
        if mu==external_fields[1]: save_high_lattice.append(spin)            

    if (ns+1)%500==0:
        for mu in external_fields: 
            lattice_name =  f'L_size_{lattice_size}_mu_{mu:1.0f}_T_{temperature:.1f}_N_{ns+1}'
            np.save(f'data/{lattice_name}.npy', save_low_lattice if mu == external_fields[0] else save_high_lattice)         
       

