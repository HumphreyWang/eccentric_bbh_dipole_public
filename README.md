## Associated publication

[Constraining Dipole Radiation with Multiband Gravitational Waves from
Eccentric Binary Black Holes](https://arxiv.org/abs/2604.27734)

Han Wang and Lijing Shao

## Repository contents

- `data/`: posterior results, prior samples, and prior configurations.
- `run_ecc_plot_dip.sh`: PyCBC posterior-plot commands.
- `plot_gw231123.py`: code for the dipole-radiation summary figure.
- `figures/`: PDF figures generated from the included data.

## Requirements

- Python
- NumPy
- Matplotlib
- PyCBC, including `pycbc_inference_plot_posterior`

## Reproducing the figures

Run the following commands from the repository root:

```bash
bash run_ecc_plot_dip.sh
python plot_gw231123.py
```

## Citation

```bibtex
@article{Wang:2026ibx,
    author = "Wang, Han and Shao, Lijing",
    title = "{Constraining dipole radiation with multiband gravitational waves from eccentric binary black holes}",
    eprint = "2604.27734",
    archivePrefix = "arXiv",
    primaryClass = "gr-qc",
    doi = "10.1103/sjgs-2px8",
    journal = "Phys. Rev. D",
    volume = "114",
    number = "2",
    pages = "024089",
    year = "2026"
}
```
