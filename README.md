# DDPM Ising

This project uses a denoising diffusion model to generate 2D Ising lattice
configurations conditioned on temperature.

## Files

- `ddpm_ising_model.ipynb`: main Colab notebook for training, sampling, and
  plotting results.
- `ddpm_revised.ipynb`: revised notebook version.
- `Unet2.py`: modified U-Net model used by the notebooks.
- `data/`: precomputed Ising training data.
- `data_generator_1/`: scripts for generating Ising datasets.

## Setup

Install the main dependencies:

```bash
pip install numpy matplotlib seaborn torch einops tqdm denoising-diffusion-pytorch
```

## Run in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1iZejrddafOX0qcb72gqCr0QWZGaTST92?authuser=2#scrollTo=rNHGGAWjOMU5)

Open the notebook in Google Colab using the link above. Mount Google Drive and
update the working directory cell to point to this project folder:

```python
%cd /content/drive/MyDrive/path/to/ddpm_ising
```

Then run the notebook cells in order.
