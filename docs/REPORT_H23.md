# REPORT H23 / E28. Does the Giant Arc have a galaxy counterpart? (cycle 16)

## Claim under test
Lopez, Clowes & Williger (2022, MNRAS 516, 1557; arXiv:2201.06875) report the Giant Arc (GA).
- 44 (+11) Mg II absorbers in z = 0.802 +- 0.060, ~1 Gpc long, "centred on PSZ2 G069.39+68.05" (RA 215.405, Dec 38.361).
- Absorber overdensity 1.3 +- 0.3 (MST) / 0.9 +- 0.6 (CHMS).
- Mass excess 1.8e18 Msun (GA-main).

A real matter structure of that size must contain galaxies. This is the first test with independent dense spectroscopic tracers.

## Data
- DESI DR1 main dark: zcat_primary, zwarn = 0, spectype GALAXY.
  - LRG bit with deltachi2 > 15: 1,587,360 in the NGC (RA 100-270).
  - ELG bit (non-LRG) with deltachi2 > 25: 1,300,309.
- SDSS DR17 eBOSS LRG: specprimary, zwarning = 0, eboss/eboss/LRG; 89,826 in the NGC.
- Absorbers: Anand+2021 SDSS DR16 Mg II catalogue (public MPA FITS, 159,524 rows). Used only for the footprint attempt and the absorber control.

## Pre-registration
- PREREG_H23.md, amendment 1 (footprints) and amendment 2 (absorber control, artifact checks). All were written before any GA-footprint slice count.
- The pre-registered SLHC reconstruction of the GA from Anand21 percolates: an 844-member group spanning 2206 Mpc (c16_ga_reconstruction.json). It was therefore not used.

## Footprints
- F_band (pre-declared fallback, PRIMARY): RA 200-232, Dec 33-44. 252 deg2 covered by DESI LRG, 271 deg2 by eBOSS.
- F_tube (secondary): quadratic spine through 23 GA blob centres digitised from Lopez Fig. 1 (tangent plane), half-width 75 Mpc, 64 deg2.
- The tangent-plane origin is assumed at PSZ2 G069.39+68.05 (c16_footprints.json).

## Statistic
- delta = N_slice / sum_ps(N_side * R_ref,ps) - 1.
- Slice 0.742-0.862. Side bands 0.62-0.70 and 0.90-0.98. R_ref is per photometric system, over the whole NGC.
- This cancels angular completeness.
- Null: random SO(3) rotations of the footprint (blinded, >= 3 deg clear of the GA, coverage >= 0.8): 648 / 641 / 190 (band) and 911 / 894 / 339 (tube) for DESI LRG / ELG / eBOSS.

## Results (single evaluation; c16_GA_evaluation.json, c16_mass_bounds.json)

| footprint / tracer | delta_GA | null mean +- sd | z | 95% UB delta | 95% UB delta_m (b) | claimed-excess prediction b*delta_m |
|---|---|---|---|---|---|---|
| band / DESI LRG | +0.018 | 0.011 +- 0.043 | +0.16 | 0.082 | 0.041 (2.0) | 0.47 |
| band / DESI ELG | +0.025 | 0.006 +- 0.037 | +0.53 | 0.075 | 0.058 (1.3) | 0.30 |
| band / eBOSS LRG | +0.043 | 0.003 +- 0.054 | +0.75 | 0.118 | 0.051 (2.3) | 0.50 |
| tube / DESI LRG | -0.035 | 0.000 +- 0.083 | -0.43 | 0.100 | 0.050 (2.0) | 1.85 |
| tube / DESI ELG | -0.037 | -0.007 +- 0.066 | -0.46 | 0.079 | 0.061 (1.3) | 1.20 |
| tube / eBOSS LRG | +0.030 | 0.020 +- 0.118 | +0.09 | 0.200 | 0.087 (2.3) | 2.12 |

### Mass bounds
- Flat H0 = 70, Om = 0.27; slice depth 338 Mpc.
- Tube: V = 5.3e7 Mpc3, mean mass 1.95e18 Msun.
  - The 95% bound on excess mass is 0.98e17 Msun (DESI LRG), 18x below the claimed 1.8e18.
  - eBOSS alone gives 1.7e17 (10.6x below).
- Band: 3.2e17 Msun (DESI LRG, 5.7x below); eBOSS 4.2e17 (4.3x below).
- If the claimed excess lies anywhere in the band, the DESI LRG prediction (0.47) is excluded at (0.47 - 0.018) / 0.043 = 10.6 sigma.

## Controls
- Alternative side bands (0.66-0.72, 0.88-0.94): all |z| < 0.81.
- Off-slice windows (0.50-0.60, 0.95-1.05) in the same footprints: all |z| < 1.25. There is no z-independent footprint anomaly.
- Placement uncertainty: 25 tubes shifted by up to +-150 Mpc (~3 deg).
  - DESI LRG: max delta 0.075, p_max = 0.69 against the max-over-shifts null.
  - eBOSS: max 0.144, p_max = 0.69 (c16_shift_grid_injection.json).
- Injection: duplicating 30% of tube slice galaxies gives 0.261 against an expected 0.255.
- Absorber control: Anand21 absorber overdensity in the GA tube is 0.18 (z = 0.33 against rotations); in the band 0.064 (z = 0.28).
  - Galaxy-on-absorber regression slopes are 0.05-0.11, so the mundane predictions are ~0.
  - The GA is consistent with them (|z| < 0.9).
- DESI photsys: both GA footprints lie entirely in the photsys N (BASS/MzLS) region.
  - Restricting the null to mostly-N rotations gives the same conclusion: band LRG z = 0.42 (n = 55), tube z = -0.44 (n = 172).

## Figures
- c16_fig_GA_maps.png: Anand21 absorber map and DESI LRG slice overdensity map in Lopez's tangent plane, with the tube and band overlaid.
- c16_fig_null_vs_GA.png: null distributions with the GA value and the claimed-excess predictions.
- lopez_figs/The_GA_MgII_image.png: Lopez Fig. 1, the digitisation source.

## Limitations
- Lopez's member list is not public, so the footprint is a reconstruction. The band is the pre-declared robust version.
- The exact tangent-plane origin is assumed. The +-3 deg shift grid and the 252-271 deg2 band cover this.
- Linear bias is used to convert galaxy bounds to matter bounds. Even with b = 1 the bounds are delta_m < 0.08-0.2, still far below 0.9.

## Scripts
- c16_ga_reconstruction.py
- c16_build_tracers.py
- c16_null_calibration.py
- c16_GA_evaluation.py
- c16_maps_shiftgrid.py
- c16_mass_bounds_fig.py
- c16_lopez_fig_fetch*.py

All are in experiments/runs/cycle_0016/. Seeds: 16016 (band rotations) and 16017 (tube).
