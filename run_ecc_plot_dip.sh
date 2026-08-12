#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "${repo_dir}"
mkdir -p figures

OMP_NUM_THREADS=1 pycbc_inference_plot_posterior \
  --input-file \
    "data/tq_gw231123_ecc_dip_01_full_trim.hdf:TianQin" \
    "data/lisa_gw231123_ecc_dip_01_full_trim.hdf:LISA" \
    "data/net_gw231123_ecc_dip_01_full_trim.hdf:TianQin+LISA" \
  --output-file "figures/detectors_ecc_dip_01_full_full.pdf" \
  --plot-contours \
  --plot-marginal \
  --colors-multi-run darkblue darkorange darkgreen \
  --contour-linestyles dashed solid \
  --no-contour-labels \
  --no-marginal-lines \
  --plot-prior "data/net_gw231123_ecc_dip_01_full.ini" \
  --parameters \
    'mchirp-142.01184619213214:$\Delta\mathcal{M}(M_\odot)$' \
    q \
    'eccentricity-0.1:$\Delta e_{0.01\mathrm{Hz}}$' \
    delta_tc \
    coa_phase \
    polarization \
    'distance:$D_L$(Mpc)' \
    inclination \
    ra \
    dec \
    'b*1e8:$b\times10^8$' \
  --expected-parameters \
    mchirp-142.01184619213214:0. \
    q:1.3564356435643565 \
    eccentricity-0.1:0. \
    delta_tc:0. \
    coa_phase:4.7124 \
    polarization:1.5708 \
    distance:2200 \
    inclination:0.5236 \
    ra:2.942710429605359 \
    dec:-0.3431313717932077 \
    'b*1e8:0.' \
  --legend-fontsize 40 \
  --legend-bbox-to-anchor "(0.8, 0.9)"

OMP_NUM_THREADS=1 pycbc_inference_plot_posterior \
  --input-file \
    "data/net_gw231123_ecc_0_full_trim.hdf:Case (I)" \
    "data/net_gw231123_ecc_dip_0_full_trim.hdf:Case (II)" \
    "data/net_gw231123_ecc_dip_0-_trim.hdf:Case (III)" \
  --output-file "figures/net_ecc_0_reduced.pdf" \
  --plot-contours \
  --plot-marginal \
  --colors-multi-run k darkmagenta darkgreen \
  --contour-linestyles dashed solid \
  --no-contour-labels \
  --no-marginal-lines \
  --plot-prior "data/net_gw231123_ecc_dip_0_full.ini" \
  --parameters \
    'mchirp-142.01184619213214:$\Delta\mathcal{M}(M_\odot)$' \
    q \
    'eccentricity:$\Delta e_{0.01\mathrm{Hz}}$' \
    'b*1e8:$b\times10^8$' \
  --expected-parameters \
    mchirp-142.01184619213214:0. \
    q:1.3564356435643565 \
    eccentricity-0.1:0. \
    'b*1e8:0.' \
  --legend-fontsize 20 \
  --legend-bbox-to-anchor "(0.8, 0.9)"

OMP_NUM_THREADS=1 pycbc_inference_plot_posterior \
  --input-file \
    "data/net_gw231123_ecc_01_full_trim.hdf:Case (I)" \
    "data/net_gw231123_ecc_dip_01_full_trim.hdf:Case (II)" \
  --output-file "figures/net_ecc_01_reduced.pdf" \
  --plot-contours \
  --plot-marginal \
  --colors-multi-run k darkmagenta \
  --contour-linestyles dashed solid \
  --no-contour-labels \
  --no-marginal-lines \
  --plot-prior "data/net_gw231123_ecc_dip_01_full.ini" \
  --parameters \
    'mchirp-142.01184619213214:$\Delta\mathcal{M}(M_\odot)$' \
    q \
    'eccentricity-0.1:$\Delta e_{0.01\mathrm{Hz}}$' \
    'b*1e8:$b\times10^8$' \
  --expected-parameters \
    mchirp-142.01184619213214:0. \
    q:1.3564356435643565 \
    eccentricity-0.1:0. \
    'b*1e8:0.' \
  --legend-fontsize 20 \
  --legend-bbox-to-anchor "(0.8, 0.9)"
