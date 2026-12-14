# PREREG H23 — Giant Arc galaxy counterpart (cycle 16)

Frozen before any galaxy count inside the Giant Arc (GA) footprint.

## Footprint (absorbers only, blind to galaxies)
- Catalogue: Anand+2021 SDSS DR16 Mg II catalogue (159,524 absorbers; MPA public FITS).
- Slice: 0.742 <= Z_ABS <= 0.862 (Lopez+2022: 0.802 +- 0.060).
- Z&M-like density: keep absorbers above an EW(2796) threshold. The threshold is the EW quantile that retains 42% of field absorbers, from the Lopez+2024 ratio of 359 Z&M to 852 Anand21 in the BR field. The field is the slice within 25 deg of (RA 215.4, Dec 38.4). Robustness retentions: 35% and 50%.
- Cosmology for clustering: flat, H0=70, Om=0.27, as in Lopez's concordance model. 3D comoving Cartesian coordinates.
- SLHC (friends-of-friends) linking length 95 Mpc. Robustness: 85 and 105 Mpc.
- The GA group is the largest group with >= 30 members that has at least one member within 5 deg of PSZ2 G069.39+68.05 (RA 215.405, Dec 38.361). It must span >= 600 Mpc. Otherwise use the pre-declared geometric band RA 200-232, Dec 33-44, labelled approximate.
- Footprint: union of discs of radius r = 47.5 Mpc (half the linking length) around member sky positions, converted at D_C(z=0.802). Secondary radius: 95 Mpc.

## Galaxy tracers (independent of absorbers)
- T1 DESI DR1 (local zall): zcat_primary, survey=main, program=dark, zwarn=0, spectype=GALAXY, desi_target LRG bit (1). LRG quality: deltachi2 > 15.
- T2 DESI DR1 ELG bit (2), deltachi2 > 25 (secondary).
- T3 SDSS eBOSS LRG (local specobj): specprimary=1, class=GALAXY, zwarning=0, survey=eboss, programname=eboss, sourcetype=LRG.

## Statistic
- delta = sum_fp N_slice / sum_ps [N_side,fp(ps) * R_ref(ps)] - 1.
- Slice z in [0.742, 0.862]. Side bands z in [0.62, 0.70] U [0.90, 0.98].
- R_ref(ps) = N_slice/N_side over all galaxies of that tracer and photometric system (DESI photsys N/S; eBOSS single) in the NGC, RA 100-270.
- This cancels angular completeness, so no randoms are needed.

## Null and controls (pilot, before the GA count)
- Rotation null: >= 500 random SO(3) rotations of the footprint disc centres. Keep a rotation only if (a) every rotated centre lies >= 5 deg from every GA member (blindness) and (b) >= 80% of discs are covered. Coverage means N_all(0.4<z<1.1) in the disc >= 30% of median disc expectation. The same coverage rule applies to the GA footprint.
- sigma_null = SD of null delta. Bias = mean of null delta.
- Shifted-slice null: the same footprint at slices centred z = 0.55-0.65 and 0.95 where side bands exist (secondary).
- Absorber-group control: SLHC groups with >= 30 members in other slices or fields (same rules). The distribution of their delta gives the generic absorber-structure expectation.

## Stop rule
- Stop if no GA group (then use the band), if DESI sigma_null > 0.15, or if |null mean| > 0.5 sigma_null. Report the sensitivity limit.

## Claim rules (single evaluation on the frozen footprint)
- 'Counterpart detected' requires all of the following:
  - DESI LRG (delta - null mean)/sigma_null > 4;
  - eBOSS LRG >= 2.5 sigma, same sign;
  - photsys N/S split and side-band choice (alternative side bands 0.66-0.72 and 0.88-0.94) do not change the sign;
  - delta_GA exceeds the 95th percentile of absorber-group controls.
- Otherwise null. Report 95% upper bounds (null-calibrated) on delta_LRG and on delta_m = delta/b, with b = 2.0 (DESI LRG) and 2.3 (eBOSS LRG). Compare with the claimed delta_m ~0.6 (from 1.8e18 Msun) and with absorber delta = 1.3.

## Interpretation guardrails
- The footprint is an Anand21-based reconstruction, not Lopez's private member list. State this.
- A null on this footprint refutes a matter counterpart of the claimed amplitude in the reconstructed GA region. Wider bands are a robustness check, not a claim.
