# Review #15 (no candidate, cycle 16)

- **Reviewer:** Claude (isolated session)
- **Verdict:** minor_issues - the claim stands, but listed caveats or wording must be fixed
- **Requested / submitted:** 2026-12-14T21:27:09+00:00 / 2026-12-14T21:41:36+00:00
- **Reviewer's recommended status:** validated

## Claim reviewed
Null result (population-level, candidate 0). The Giant Arc (Lopez+2022: Mg II absorbers at z=0.802+-0.060, centred on PSZ2 G069.39+68.05 = RA 215.4, Dec 38.4, ~1 Gpc W-E; claimed mass excess 1.8e18 Msun) has no galaxy counterpart in two independent dense spectroscopic tracers. The statistic is the side-band-normalised slice fraction delta = N(0.742-0.862) / [N(0.62-0.70 U 0.90-0.98) x R_ref] - 1, with a null from random sphere rotations of the footprint.

PRIMARY pre-declared band (RA 200-232, Dec 33-44, ~252 deg2):
- DESI DR1 LRG delta = +0.018 vs null 0.011+-0.043 (z=+0.16)
- DESI ELG +0.025 (z=+0.53)
- eBOSS LRG +0.043 (z=+0.75)

SECONDARY tube (half-width 75 Mpc around an arc spine digitised from Lopez Fig. 1, 64 deg2):
- DESI LRG -0.035+-0.083 (z=-0.43)
- ELG z=-0.46
- eBOSS z=+0.09

95% upper bounds: delta_LRG < 0.082 (band) and < 0.100 (tube), i.e. delta_m < 0.041-0.050 for b=2. The excess mass in the tube is < 1.0e17 Msun, 18x below the claimed 1.8e18 Msun. Spreading the claimed excess over the whole band predicts delta_LRG = 0.47, excluded at 10.6 sigma.

Robustness:
- Alternative side bands
- Off-slice windows (no footprint anomaly, |z|<1.25)
- A +-3 deg shifted-tube grid (max-statistic p=0.69)
- Injection recovery
- Absorber-regression control

The pre-registered SLHC reconstruction from Anand+2021 percolated and was replaced, before any galaxy count, by the pre-declared fallback band (amendment 1).

## Summary
The null result survives my attempts to break it. I recomputed everything from the raw DESI DR1 and SDSS eBOSS mirrors with my own selection, my own footprint geometry (RA/Dec box; points within 75 Mpc of the spine polyline), a different null (north-up re-centring instead of SO(3) rotations) and a second normalisation (broad 'rest' bands). The headline numbers reproduce:
- band DESI LRG delta = +0.014 (reported +0.018), null SD 0.041 (reported 0.043);
- tube DESI LRG delta = -0.037 (reported -0.035), SD 0.072 (reported 0.083);
- eBOSS band +0.041, tube +0.012.

The assumption most likely to break the result was the footprint placement. It holds. Lopez+22's text puts the SZ cluster PSZ2 G069.39+68.05 'at the centre of the GA', and I computed its position as RA 215.405, Dec 38.361 from l, b. I cross-correlated Lopez Fig. 1, calibrated from its tick marks, with the Anand21 absorber map in the same tangent plane: r = 0.414 at zero offset, which is the global maximum over ±300 Mpc shifts (median 0.00, SD 0.04). The mirrored map gives r = 0.01. So the tangent-plane origin and the east-to-right orientation are right to within 10 Mpc. The digitised blob centres sit on Fig. 1 density peaks, and the tube follows the W-E chain at y ≈ 0 that Lopez describes.

The predicted signal for the claimed 1.8e18 Msun excess is correctly derived. Lopez assumed delta_n = delta_m with Om = 0.27, which gives delta_m = 0.92 in the tube and a DESI LRG delta of 1.85 in the tube and 0.47 in the band. Both lie far above every null realisation. A 100 Mpc disc centred on the SZ cluster gives DESI LRG delta +0.22 (z = 1.3). If the arc's mass were spread along it, about 20% of the excess would fall in that disc, predicting about 1.8, so the claim fails locally too.

All remaining issues are wording or precision:
- 'no galaxy counterpart' should be stated as an upper limit;
- '10.6 sigma' is a Gaussian extrapolation;
- 6 of the 25 northward DESI shift positions are uncovered by DR1;
- DESI and eBOSS share the same large-scale structure, so they are independent only in instrument systematics.

Recommended status 'validated' applies to the null result. Equivalently, a galaxy or matter counterpart at the claimed amplitude is rejected in these data.

## Issues
### [minor] The wording 'has no galaxy counterpart' says more than the evidence shows. The analysis sets an upper limit on the integrated overdensity (95% UB delta_m < 0.04-0.05 for b=2). It does not show that no galaxy excess exists. A modest, non-significant LRG excess sits at the arc centre, where Lopez+22 also report a photometric 'cluster of clusters'.
- **Evidence:** My DESI LRG side-band delta in 100 Mpc (2.02 deg) discs, against 5999 random NGC discs (null SD 0.163):
- centred on the SZ cluster (0,0): +0.215, z=1.31, p=0.10;
- arc midpoint (-70,10): +0.12, z=0.72;
- a-posteriori map peak at (75,-50) Mpc: +0.415, z=2.54, single-trial p=0.016, about 0.3 after look-elsewhere over ~23 independent discs in the band.
None of these is significant, and all are far below the ~1.8 that the claimed excess predicts locally.
- **How to resolve:** State the result as 'no galaxy overdensity at the claimed amplitude', quoting the 95% bounds (tube delta_m < 0.05, excess mass < 1.0e17 Msun). Optionally report the central-disc values as a descriptive check.

### [minor] 'Excluded at 10.6 sigma' is a Gaussian extrapolation. It rests on 648 overlapping rotations, of which only a few tens of band placements are effectively independent, so the null cannot calibrate tail probabilities at that level.
- **Evidence:** Arithmetic: (0.47-0.018)/0.043 = 10.5. The largest null value is about 0.12 in the reported histogram (c16_fig_null_vs_GA.png); my independent band null has max 0.103 (n=301). The prediction is about 4x beyond the largest null value. The conclusion is unaffected; only the precision of the quoted significance is.
- **How to resolve:** Write e.g. 'the prediction exceeds every null realisation by about 4x (Gaussian-equivalent ~10 sigma)'.

### [minor] The DESI part of the ±3 deg shifted-tube grid is incomplete, which the report does not state. All the uncovered positions are northward shifts that fall in a DESI DR1 hole.
- **Evidence:** In c16_shift_grid_injection.json, 6 of 25 DESI LRG grid values are NaN (indices 3, 4, 8, 9, 14, 19, 24 with the +75/+150 Mpc shifts). c16_fig_GA_maps.png shows no DESI coverage at y ≈ +60 to +300 Mpc, x ≈ -450 to +150 inside the band. My point-sampled coverage is 0.81 for the band and 0.90 for the tube, against the reported 0.85 and 1.0. eBOSS covers all 25 positions (max 0.144, p=0.69). My registration cross-correlation shows the origin is correct to ≤10 Mpc, so this does not affect the conclusion.
- **How to resolve:** State that 19 of 25 DESI shift positions were evaluable and that eBOSS covers the rest. Optionally cite the registration check.

### [minor] 'Two independent dense spectroscopic tracers' overstates independence. DESI LRG, DESI ELG and eBOSS LRG sample the same cosmic-variance field, and that field dominates the null SDs. Their agreement is a check against instrument systematics, not independent statistical confirmation.
- **Evidence:** Null SD is set by large-scale structure, not shot noise: Poisson SD ~0.01 against null SD 0.043 for the band (amendment 2). DESI and eBOSS LRGs cover the same volume.
- **How to resolve:** Rephrase as 'two independent surveys (instruments and selections)' and do not combine their significances as if they were independent.

### [minor] The band area and volume behind the band mass bound come from the disc-union coverage (252 deg2). A direct point-sampled coverage of the RA/Dec box gives about 223 deg2.
- **Evidence:** My coverage fraction for the box is 0.81 for DESI LRG; the box area is 275 deg2. This changes the band M_excess UB (3.2e17) and the 0.47 prediction by about 10%. It is immaterial to the conclusion.
- **How to resolve:** Note the coverage definition, or quote a ~10% systematic on the band mass numbers.

## Checks performed
- Independent recomputation from the raw mirrors (desi_zall.parquet, sdss_specobj.parquet), not the researcher's parquet or cells.
- Own cuts: added coadd_fiberstatus==0; LRG bit 1 with deltachi2>15; ELG bit 2, non-LRG, deltachi2>25; eBOSS sourcetype LRG.
- Direct footprints: RA/Dec box; galaxies within 75 Mpc of the spine polyline in the gnomonic plane.
- Samples: N = 1,605,342 / 1,310,774 / 89,826.
- Results (reported value in brackets): band LRG +0.0135 (+0.018), ELG +0.024 (+0.025), eBOSS +0.041 (+0.043); tube LRG -0.037 (-0.035), ELG -0.039 (-0.037), eBOSS +0.012 (+0.030).
- R_ref(N) = 1.028 for LRGs.
- Independent null by north-up re-centring of the footprints to random NGC positions (≥28/24 deg from the GA), with coverage from 0.3 deg point sampling ≥ 0.8.
- Band: LRG SD 0.041 (n=301; reported 0.043), ELG 0.028, eBOSS 0.051 (n=91).
- Tube: LRG SD 0.072 (n=339; reported 0.083), ELG 0.053, eBOSS 0.108.
- GA z-scores: band LRG +0.10, tube LRG -0.57, all |z| < 0.8.
- 95% upper bounds: band LRG 0.075, tube LRG 0.079 (reported 0.082 and 0.100).
- Alternative normalisation with broad complementary bands (0.45-0.742 and 0.862-1.05): band LRG +0.016 (z=0.37), tube LRG -0.059 (z=-1.09), tube eBOSS -0.007. There is no sign of the side bands absorbing a signal.
- Footprint registration test. Lopez Fig. 1 axes were calibrated from tick marks (0.9466 px/Mpc; x=0 at col 966.5, y=0 at row 709). The image was cross-correlated with the Anand21 absorber map (N=3635, z 0.742-0.862, 11 Mpc smoothing), projected about PSZ2 G069.39+68.05. The cluster position (RA 215.405, Dec 38.361) was computed from l,b.
- r = 0.414 at zero offset, the global maximum over ±300 Mpc shifts (median 0.002, SD 0.040).
- Mirrored map: r = 0.009.
- Top-42% EW subset: r = 0.179, also peaking at (0,0).
- Origin and orientation are therefore confirmed.
- Spine digitisation check. The 23 digitised blob centres have median Fig. 1 darkness 0.625, against 0.049 at random positions; only 2.6% of random positions are darker. The overlay (r15_lopez_tube_overlay.png) shows the tube following the W-E chain at y≈0 that Lopez describes.
- Literature check of Lopez+22 (ar5iv text):
- The SZ cluster B18 = PSZ2 G069.39+68.05 (z=0.763) 'is at the centre of the GA'.
- The mass excess 1.8e18 Msun (GA-main) assumes delta_n = delta_m with Om=0.27. With delta=1.3 this implies a volume of about 3.8e7 Mpc3, smaller than the 5.3e7 Mpc3 tube, so the report's delta_m=0.92 tube prediction is consistent.
- Lopez's own DESI comparison used only photometric clusters (Zou+21). Sawala & Teeriaho 2025 (arXiv:2505.11072) is simulation-based.
- A quick search found no prior spectroscopic galaxy test. The search was not exhaustive.
- Arithmetic re-derived:
- rho_m = 3.67e10 Msun/Mpc3; V_tube = 64 deg2 x 2452 Mpc2/deg2 x 338 Mpc = 5.3e7 Mpc3, giving 1.95e18 Msun.
- 1.8e18 / 9.79e16 = 18.4x.
- (0.47-0.018)/0.043 = 10.5.
- Band prediction: 2 x 1.8e18 / 7.69e18 = 0.47.
- Local check at the arc centre. DESI LRG delta in 100 Mpc discs (null n=5999, SD 0.163):
- SZ cluster: +0.215 (z=1.31);
- arc midpoint: +0.12 (z=0.72);
- a-posteriori peak at (75,-50): +0.415 (z=2.54, p=0.016 single trial, about 0.3 after look-elsewhere).
All lie far below the ~1.85 predicted if about 20% of the claimed excess sat in such a disc.
- Code read: c16_build_tracers.py, c16_null_calibration.py and c16_GA_evaluation.py.
- Target bits, photsys handling, chord radius 2 sin(r/2), R_ref per photsys over the NGC, gnomonic inverse and the UB formula all match the stated design.
- No indexing, unit or sign bugs found.
- Robustness against the claim's possible systematics:
- Fibre-assignment and angular incompleteness cancel in the slice/side-band ratio, and eBOSS (different fibre assignment) agrees.
- The GA band and tube are 100% photsys N. The tube null restricted to N gives SD 0.075, against 0.072 for all placements.
- Shift-grid JSON inspected: 6 of 25 DESI LRG positions are NaN (all northward shifts, in the DR1 hole); eBOSS has all 25; p_max = 0.69 for both.
- NOT DONE: verifying that the pre-registration preceded the galaxy counts (timestamps or git order not checked; accepted from the documents); mock-based injection of a realistic arc-shaped overdensity (only the researcher's duplication injection exists, read, not re-run); an exhaustive literature search; ELG-specific redshift-systematics checks.

## Figures inspected
- experiments\runs\cycle_0016\lopez_figs\The_GA_MgII_image.png
- experiments\runs\cycle_0016\c16_fig_GA_maps.png
- experiments\runs\cycle_0016\c16_fig_null_vs_GA.png
- experiments\runs\cycle_0016\review_0015\r15_lopez_tube_overlay.png

## Material provided by the researcher
- experiments\runs\cycle_0016\REPORT_H23.md
- experiments\runs\cycle_0016\PREREG_H23.md
- experiments\runs\cycle_0016\PREREG_H23_amendment1.md
- experiments\runs\cycle_0016\PREREG_H23_amendment2.md
- experiments\runs\cycle_0016\c16_ga_reconstruction.py
- experiments\runs\cycle_0016\c16_ga_reconstruction.json
- experiments\runs\cycle_0016\c16_build_tracers.py
- experiments\runs\cycle_0016\c16_null_calibration.py
- experiments\runs\cycle_0016\c16_null_summary.json
- experiments\runs\cycle_0016\c16_GA_evaluation.py
- experiments\runs\cycle_0016\c16_GA_evaluation.json
- experiments\runs\cycle_0016\c16_maps_shiftgrid.py
- experiments\runs\cycle_0016\c16_shift_grid_injection.json
- experiments\runs\cycle_0016\c16_mass_bounds_fig.py
- experiments\runs\cycle_0016\c16_mass_bounds.json
- experiments\runs\cycle_0016\c16_footprints.json
- experiments\runs\cycle_0016\c16_fig_GA_maps.png
- experiments\runs\cycle_0016\c16_fig_null_vs_GA.png
- experiments\runs\cycle_0016\lopez_figs\The_GA_MgII_image.png
- experiments\runs\cycle_0016\c16_tracers_ngc.parquet
- experiments\runs\cycle_0016\c16_cellcounts.npz

Reviewer's scripts: experiments/runs/cycle_0016/review_0015/ ; transcript: logs/sessions/review_0015.jsonl