# Amendment 2. Written after the null calibration and before any GA-footprint slice count.

## Pilot result (c16_null_summary.json)
- Rotation null, coverage >= 0.8:
  - Band: DESI LRG sigma 0.0426 (mean +0.011, 0.26 sigma); DESI ELG 0.037; eBOSS LRG 0.054.
  - Tube: DESI LRG 0.083; ELG 0.066; eBOSS 0.118.
  - Poisson-only SD is ~0.01 (DESI band), so cosmic variance dominates.
- The stop rule passes: DESI sigma_null <= 0.15 and |bias| < 0.5 sigma.
- GA coverage fractions: band 0.85 (DESI LRG), 0.86 (ELG), 0.92 (eBOSS); tube 1.0 for all.

## Absorber control (replaces the SLHC-group control, which cannot be built because SLHC percolates)
- For every null rotation, compute the Anand21 absorber side-band-normalised overdensity delta_abs, using the same slice, side bands and cells.
- Regress galaxy delta on delta_abs across null rotations (coverage >= 0.8): delta_gal = a + beta * delta_abs.
- The 'mundane' (ordinary biased tracer) prediction for the GA footprint is a + beta * delta_abs(GA), with the residual SD as its uncertainty.
- The claim rule's 'exceeds absorber controls' test becomes: delta_gal(GA) exceeds the mundane prediction by > 2 residual SD.

## Artifact controls (descriptive)
- (i) DESI photsys N and S separately.
- (ii) Alternative side bands 0.66-0.72 and 0.88-0.94, with their own null SD from the same rotations.
- (iii) Shifted slices for the GA footprint: z = 0.53-0.62 and 0.98-1.06 are 'off-slice' windows. Each is normalised by its own complementary bands, so the GA footprint can be checked for any z-independent anomaly.

## Bounds
- 95% one-sided upper bound: UB = delta_obs - mean_null + q95(null - mean_null).
- delta_m bound = UB / b, with b = 2.0 (DESI LRG), 1.3 (DESI ELG) and 2.3 (eBOSS LRG).
