# Addendum 2: responses to review #16 (verdict minor_issues; BR null recommended 'validated')

All numbers: c16_bias_propagation.py, c16_bias_propagated_tension.json, figure c16_fig_bias_propagated.png.

## Issue 1. The exclusion strength assumed b_abs = 1 and an exact claim amplitude
- **Attribution.** The 6.0e17 Msun for the BR is our conversion (absorber delta = 0.75 x rho_m x alpha-hull V). Lopez+2024 gives no mass. The delta_n = delta_m convention is Lopez+2022's, used for the GA mass excess of 1.8e18 Msun.
- **Bias propagation.** Predictions are now given for absorber bias b_abs = 1, 1.5, 2 and 2.5, and with the claims' own Poisson errors. The GA uses delta_abs = 1.3 +- 0.3 (MST), with V_hull = 3.8e7 Mpc3 implied by the mass excess; and 0.9 +- 0.6 (CHMS), with V_hull = 5.4e7. The BR uses 0.75 +- 0.25 with V = 2.18e7.

| test | prediction b_g*delta_abs/b_abs*V_hull/V_F (b_abs 1 -> 2.5) | beyond every null realisation? | joint tension incl. claim Poisson error |
|---|---|---|---|
| GA tube, DESI LRG (null max 0.274) | 1.85 -> 0.74 | yes, all b_abs <= 2.5 | 4.1-4.3 sigma (MST), 1.5 sigma (CHMS) |
| GA band, DESI LRG (null max 0.122) | 0.47 -> 0.19 | yes, all b_abs <= 2.5 | 3.0-4.0 (MST), 1.4-1.5 (CHMS) |
| GA tube, eBOSS LRG (null max 0.364) | 2.12 -> 0.85 | yes | 3.7-4.2 (MST), 1.5 (CHMS) |
| BR ring, eBOSS (null max 0.536) | 0.95 -> 0.38 | only for b_abs <= 1.5 | 1.7-2.6 |
| BR ring + filament, eBOSS (null max 0.515) | 0.76 -> 0.30 | only for b_abs <= 1.5 | 2.3-2.9 |

**Restated conclusions**
- **GA.** For any absorber bias up to 2.5, the matter overdensity that the GA absorber excess would imply predicts a galaxy excess larger than every one of 911 (tube) and 648 (band) null placements. The DESI LRG mass bound in the tube is 7.6-19x below the implied excess.
  - The galaxy measurement is far more precise than the absorber claim. The question therefore reduces to whether the absorber excess is a fluctuation.
  - With delta_m ~ 0, the claimed absorber excess is a 4.1-4.3 sigma (MST) or 1.5 sigma (CHMS) Poisson fluctuation of a sparse tracer, selected a posteriori as the most prominent structure in a large field.
- **BR.** Lopez's central amplitude is excluded for b_abs <= 1.5 (beyond every null rotation). For b_abs = 2 the point prediction is 3.2 sigma away. Including the claim's own Poisson error, the tension is only ~1.7-2.9 sigma. The BR result is a weaker, eBOSS-only null.

## Issue 2. Upper-bound tail
The one-sided 95% bound on the excess is now obs - q05(null) everywhere (GA and BR):

| test | corrected (old) bound | delta_m bound |
|---|---|---|
| GA tube, DESI LRG | 0.097 (0.100) | < 0.048 |
| GA band, DESI LRG | 0.075 (0.082) | < 0.038 |
| GA tube, eBOSS | 0.210 (0.200) | |
| GA band, eBOSS | 0.135 (0.118) | |
| BR ring | 0.305 (0.258) | |
| BR ring + filament | 0.161 (0.133) | |

Mass bounds are updated accordingly: GA tube M_excess < 9.5e16 Msun (DESI LRG); BR ring < 1.9e17 Msun.

## Issue 3. Uncovered western arc of the BR
- About 10% of the ring, the western arc at RA 209.7-210.6, Dec 49.7-52.1, lies in an eBOSS coverage gap. Six discs there are at 9-54% of expected counts.
- The prediction assumes the hull excess lies in the covered discs. This changes the prediction by ~6%, which does not change any conclusion.

## Issue 4. Figure
c16_fig_bias_propagated.png shows each null with the prediction band for b_abs 1-2.5 (shaded) and the corrected 95% bound. For the BR, the lower end of the band overlaps the null tail, as stated above.

## Reviewer's extra check, recorded
- 3D absorber-centred cylinders (r = 32 Mpc) around the 43 BR absorbers show delta = +0.30 (z = 2.05) in eBOSS.
- Random sets of 43 generic Anand21 absorbers show the same: 0.237 +- 0.139, P(>= 0.30) = 0.33.
- Mg II absorbers sit in galaxy-rich environments on ~30 Mpc scales, as expected. The BR absorbers are not special: excess over generic absorbers +0.06 +- 0.14.
