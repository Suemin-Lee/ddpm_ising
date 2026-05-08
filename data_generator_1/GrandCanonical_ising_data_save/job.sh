#!/bin/bash
#SBATCH -t 24:00:00
#SBATCH -N 1
#SBATCH --mem=8G 
#SBATCH --ntasks-per-node=2
#SBATCH --job-name=data_generator
#SBATCH --mail-user=sueminl@umd.edu
#SBATCH --mail-type=END,FAIL

#module load pytorch
source conda activate venv
python 2D_ising_model_data_save.py
