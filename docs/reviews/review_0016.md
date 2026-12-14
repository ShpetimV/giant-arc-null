# Review #16 (no candidate, cycle 16)

- **Reviewer:** Claude (isolated session)
- **Verdict:** minor_issues - the claim stands, but listed caveats or wording must be fixed
- **Requested / submitted:** 2026-12-14T21:46:28+00:00 / 2026-12-14T21:57:46+00:00
- **Reviewer's recommended status:** validated

## Claim reviewed
Null result (candidate 0): the Big Ring (Lopez+2024, arXiv:2402.07591; Mg II absorber ring at z=0.802+-0.060, RA 209.7-221.3, Dec 45.6-53.9, claimed alpha-hull absorber overdensity 0.75 in 21.8e6 Mpc3, i.e. 6.0e17 Msun with their delta_n=delta_m convention) shows no galaxy overdensity at the claimed amplitude in SDSS eBOSS LRGs. DESI DR1 has no coverage there.

Footprint: 45 ring members extracted from Lopez+24 Fig. 2 (on-sky RA/Dec) and calibrated against Anand+21 absorbers (43/45 matched within 0.1 deg, median 0.012 deg). F_BR is the union of 47.5 Mpc discs (47.6 deg2).

Statistic: side-band-normalised slice fraction (slice 0.742-0.862, side bands 0.62-0.70 and 0.90-0.98), as in the validated Giant Arc test (review #15).

Results:
- F_BR: delta = +0.080 vs rotation null 0.016+-0.130 (n=441), z=+0.50; alternative side bands z=+1.01.
- 95% UB delta = 0.258 -> delta_m < 0.112 (b=2.3) -> M_excess < 1.6e17 Msun, 3.7x below the claim.
- The claimed-excess prediction delta=0.95 lies beyond every null rotation (max 0.54).
- Ring + inner filament (F_BRall, 59.9 deg2): delta=-0.038, z=-0.54, M_excess < 1.05e17 Msun (5.7x below).

The addendum also records the responses to review #15 (wording and precision fixes for the Giant Arc null).

## Summary
The null measurement holds up. I rebuilt it independently and it survived: galaxy-level counts (not the cell cube), a different null (1500 random translations plus spins of the ring pattern instead of SO(3) rotations), three disc radii, three normalisations, and a 3D absorber-centred test with a generic-absorber control. eBOSS LRGs show no excess in the Big Ring footprint: F_BR δ=+0.087 against a null of 0.018±0.127 (z=+0.54); F_BRall z=−0.41. The digitised members are secure: 41/45 match an Anand21 absorber within 0.03°, where the chance rate is 1.9%. The reconstructed hull (half the 3D MST edge, ≈32 Mpc) lies inside the 47.5 Mpc discs, and the mass arithmetic is correct. DESI DR1 indeed has no coverage of the ring.

The problems are in how strongly the claim is said to be excluded:
(1) The headline "3.7x below" and "beyond every null rotation" assume an absorber bias of 1 and treat Lopez's δ_abs=0.75 as exact. Lopez+24 gives no mass and no δ_n=δ_m statement; the 6.0e17 Msun is the lab's own conversion. Mg II absorbers are biased tracers. With b_abs=2 the prediction is 0.48, inside the null range (max 0.536), and the bound is 1.6–1.8x below. Folding in Lopez's own Poisson error (±0.25 on δ_abs) brings the joint tension to 2.6σ (b_abs=1) or 2.0σ (b_abs=2).
(2) The 95% upper bound uses the wrong tail of the null. The correct one-sided bound is 0.304, not 0.258, giving 1.9e17 Msun and 3.1x; for F_BRall it is 0.161, giving 4.7x.

The statement "no galaxy overdensity at Lopez's central amplitude" stands for every b_abs ≤ 2.5 (empirical p < 1/441). The exclusion factors and wording need the corrections below.

## Issues
### [minor] The strength of the exclusion is stated for one conversion only: absorber bias b_abs=1 and an exact δ_abs=0.75. Neither choice is propagated as an uncertainty, and the conversion is attributed to Lopez+24 ('their convention'), which never makes it.
- **Evidence:** Lopez+24 (arXiv:2402.07591v2, §3.2.2) gives only 'volume of 21.8e6 Mpc3, an overdensity of 0.75 and a significance of 4.0σ … based on Poisson statistics'. The word 'mass' appears only in reference titles; there is no mass and no δ_n=δ_m. From 4.0σ and δ=0.75: N_exp=28.4, N_obs≈50, σ(δ_abs)=0.25. Using the researcher's null for F_BR (mean 0.016, sd 0.130, n=441; observed excess 0.064), the prediction scales as 0.952/b_abs:
- b_abs=1: prediction 0.95, 6.8σ for the point value, 2.6σ with Lopez's Poisson error (MC p=0.0045).
- b_abs=1.5: 0.64, 4.4σ / 2.3σ.
- b_abs=2: 0.48, 3.2σ / 2.0σ (p=0.023).
- b_abs=2.5: 0.38, 2.4σ / 1.7σ.
'Beyond every null rotation (max 0.536)' holds only for b_abs<1.78. Lundgren+09 (arXiv:0902.4003) finds absorber halo masses of log M_h=11.3–12.7 h^-1 Msun, i.e. b_abs is typically above 1. The point claim is still excluded empirically at every b_abs ≤ 2.5 (p<1/441), so the null itself stands. One factor runs the other way: Lopez notes the hull volume is an overestimate, and the implied excess (N_obs/n̄ − V) would then be larger.
- **How to resolve:** Label the 6.0e17 Msun as the lab's conversion (cite Lopez+22 if the convention comes from the GA paper). Report the prediction, exclusion factor and tension for b_abs = 1, 1.5, 2 and 2.5, with and without Lopez's ±0.25. Restate the headline as 'Lopez's central amplitude is excluded; including its Poisson error and plausible absorber bias, the tension is ~2–2.6σ'. Qualify 'beyond every null rotation' as holding only for b_abs<1.8.

### [minor] The 95% upper bound uses the upper tail of the null where the lower tail is required.
- **Evidence:** c16_BR_evaluation.py computes UB95 = obs − m + quantile(v − m, 0.95). The one-sided Neyman bound on the excess is obs − quantile(v, 0.05), because a true signal s is excluded when s + m + q05(noise) > obs. From the researcher's own null (c16_null_BR.parquet: q05=−0.224, q95=0.210, mean 0.016):
- F_BR: UB is 0.304, not 0.258. That gives δ_m < 0.132 (b=2.3), M_excess < 1.92e17 Msun, and 3.1x rather than 3.7x.
- F_BRall: UB is 0.161, not 0.133. That gives δ_m < 0.070, 1.27e17 Msun, and 4.7x rather than 5.7x.
My own null gives the same direction (F_BR: 0.297 vs 0.270). The GA script computes its 'ub' separately; I did not check it.
- **How to resolve:** Recompute the bounds as obs − q05(null) and update the table, the mass bounds and the exclusion factors. Check that c16_GA_evaluation.py's 'ub' uses the lower tail as well.

### [minor] The unobserved part of the ring is not identified, and the prediction is not scaled for it.
- **Evidence:** Per-disc eBOSS counts (all z) against expectation: six discs on the western arc (RA 209.7–210.6, Dec 49.7–52.1) are at 0.09, 0.13, 0.14, 0.27, 0.28 and 0.54. This is the white hole in c16_fig_BR.png at RA 195–210, Dec 45–52. Coverage is 0.89–0.91. The prediction 0.95 assumes the whole hull's excess lies in the covered discs. Scaling by the covered fraction of the ring (~0.9) against 96% of the disc area changes the prediction by about 6%.
- **How to resolve:** State that the western ~10% of the ring is unobserved by eBOSS, and scale the prediction by the hull fraction inside the covered discs (or note the ~6% effect).

### [minor] Figure c16_fig_BR.png (right panel) shows the claimed-excess prediction only for b_abs=1.
- **Evidence:** The dashed lines are at 0.95 (BR) and 0.76 (BRall). For b_abs=2 they would be at 0.48 and 0.38, inside the null histograms (null max 0.536 and 0.515). The figure therefore conveys a more decisive exclusion than the bias-marginalised evidence supports.
- **How to resolve:** Add the b_abs=2 prediction lines, or a shaded range for b_abs=1–2.5, plus the corrected lower-tail upper bound.

## Checks performed
- Read Lopez+24 v2 HTML (own script, r16_lopez_text*.py). The alpha hull is the union of circles of radius half the mean MST edge, times the depth of the members' redshift range. Quoted: V=21.8e6 Mpc3, overdensity 0.75, 4.0σ (Poisson). Table 3 lists BR-only 51 and BR-all 62 members. There is no mass or δ_n=δ_m statement; 'mass' appears only in reference titles.
- Digitisation, verified: Anand21 density in the slice is 6.93/deg2, so P(chance match within 0.03°)=1.9% while 41/45 blue markers match within 0.03° (median 0.014°). Of the 2 unmatched markers, one has an absorber at 0.018° with z=0.740 and the other at 0.004° with z=0.865, i.e. at the slice edges. Overlay against Lopez Fig. 2 is consistent.
- Hull geometry, from the 43 matched members with Anand21 z: 3D MST mean edge 64.3 Mpc, so radius 32 Mpc (<47.5, hull inside F_BR). Reconstructed hull volume 26.3e6 Mpc3 against Lopez's 21.8e6 (43 of ~50 absorbers), consistent within ~20%.
- Mass arithmetic, verified: M_mean = 47.647 deg2 × 2451.8 Mpc2/deg2 × 338.2 Mpc × 3.672e10 = 1.451e18 Msun. Claim 0.75 × 21.8e6 × 3.672e10 = 6.00e17. Prediction 2.3 × 6.0e17 / 1.451e18 = 0.952.
- Galaxy-level recount (direct galaxy–member separations, not cells). F_BR all discs: δ_main +0.092, alt +0.116, wide (0.45–0.70 ∪ 0.90–1.05) +0.006. F_BR covered discs only: +0.087 / +0.122 / −0.002. Researcher: +0.080 / +0.138. F_BRall: −0.035 / +0.039 / −0.077 (researcher −0.038 / +0.054). Global R_ref = 1.0574, matching theirs.
- Independent null (1500 random centre translations × random spin, ≥14° from the BR, coverage ≥0.8). F_BR r=47.5: 0.018±0.127, z=+0.54 (main), +0.93 (alt), −0.21 (wide). F_BRall: z=−0.41 / +0.38 / −0.92. Disc radius 25 Mpc: F_BR z=−0.43. Disc radius 75 Mpc: F_BR z=−0.70. No configuration reaches |z|>1.5.
- Researcher's null parquet: n=441, mean 0.016, sd 0.130, q05 −0.224, q95 0.210, min −0.294, max 0.536. UB with their formula 0.258; lower-tail UB 0.304. F_BRall: 0.133 vs 0.161.
- Sensitivity to absorber bias and claim uncertainty (MC with the empirical null). b_abs=1/1.5/2/2.5 gives predictions 0.95/0.64/0.48/0.38. Point tension 6.8/4.4/3.2/2.4σ. With Lopez's Poisson σ(δ_abs)=0.25: 2.6/2.3/2.0/1.7σ.
- 3D absorber-centred test (my own method; cylinders r⊥=32 Mpc, ±32 Mpc LOS around the 43 matched BR absorbers, expectation from the local all-z count × global n(z)). O=143, E=110, δ=+0.30, z=+2.05 against 800 rotated patterns (null 0.004±0.144).
- Generic-absorber control for the 3D test: 3345 Anand21 absorbers at z=0.742–0.862 outside the BR/GA box give stacked δ=+0.234. Random sets of 43 give 0.237±0.139, P(≥0.30)=0.33. EW medians 1.28 vs 1.23 Å. The BR excess over generic absorbers is +0.06±0.14, against a uniform-hull prediction of 1.72/b_abs.
- eBOSS coverage of the ring: six western-arc discs at 9–54% of expected counts (RA 209.7–210.6, Dec 49.7–52.1). Coverage 0.89 (mine) vs 0.91 (theirs).
- DESI DR1 coverage: 262 DESI LRGs in RA 209–222, Dec 45–54.5 against 2780 eBOSS LRGs. The maximum DESI LRG Dec at RA 212–220 is 45.63. 'No coverage' is confirmed.
- Pre-registration: c16_review15_checks_and_BR_probe.py only fetched the Lopez+24 figure list and captions. It made no galaxy counts in the BR footprint (by script content; file timestamps not checked).
- Code read: c16_BR_evaluation.py (cube/cell assignment, coverage rule, side-band normalisation and per-photsys R_ref are correct for eBOSS's single photsys; UB tail problem found); c16_BR_digitise.py (colour masks, 4-parameter linear calibration, iterative nearest-absorber fit); c16_fig_BR.py.
- NOT DONE: Lopez+22's GA mass convention not verified; eBOSS LRG bias b=2.3 accepted without checking; no eBOSS random catalogue used (only side-band and wide normalisations); per-plate redshift-failure systematics not checked; the GA script's 'ub' tail convention not checked.

## Figures inspected
- experiments\runs\cycle_0016\lopez_figs\BR_topcat_visually_identified.png
- experiments\runs\cycle_0016\c16_fig_BR.png

## Material provided by the researcher
- experiments\runs\cycle_0016\REPORT_H23_addendum.md
- experiments\runs\cycle_0016\PREREG_H23_amendment3_BigRing.md
- experiments\runs\cycle_0016\c16_BR_digitise.py
- experiments\runs\cycle_0016\c16_BR_members_digitised.json
- experiments\runs\cycle_0016\lopez_figs\BR_topcat_visually_identified.png
- experiments\runs\cycle_0016\c16_BR_evaluation.py
- experiments\runs\cycle_0016\c16_BR_evaluation.json
- experiments\runs\cycle_0016\c16_null_BR.parquet
- experiments\runs\cycle_0016\c16_null_BRall.parquet
- experiments\runs\cycle_0016\c16_fig_BR.png
- experiments\runs\cycle_0016\c16_fig_BR.py
- experiments\runs\cycle_0016\REPORT_H23.md
- experiments\runs\cycle_0016\c16_review15_checks.json
- experiments\runs\cycle_0016\c16_tracers_ngc.parquet
- experiments\runs\cycle_0016\c16_cellcounts.npz
- experiments\runs\cycle_0016\c16_null_summary.json

Reviewer's scripts: experiments/runs/cycle_0016/review_0016/ ; transcript: logs/sessions/review_0016.jsonl