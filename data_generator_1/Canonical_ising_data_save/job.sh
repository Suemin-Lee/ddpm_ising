#!/bin/bash
#SBATCH -t 40:00:00
#SBATCH -N 1
#SBATCH -A tiwary-prj-paid
#SBATCH --mem=8G 
#SBATCH --ntasks-per-node=2
#SBATCH --job-name=data_generator
#SBATCH --mail-user=sueminl@umd.edu
#SBATCH --mail-type=END,FAIL

#module load pytorch
source conda activate venv
python 2D_ising_model_data_save.py 
