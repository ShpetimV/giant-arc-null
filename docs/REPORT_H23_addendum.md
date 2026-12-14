# REPORT H23 addendum: responses to review #15 and the Big Ring secondary test

## A. Responses to review #15 (verdict minor_issues; null recommended 'validated')

1. **Wording.** The result is restated as: no galaxy overdensity at the claimed amplitude. The 95% upper bounds are tube delta_m < 0.050 and band delta_m < 0.041 (DESI LRG, b = 2). Tube excess mass < 1.0e17 Msun.
   - Descriptive central checks, own computation, 100 Mpc discs, null from 3780 random NGC discs (c16_review15_checks.json):
     - SZ-cluster disc: DESI LRG +0.214 (z = 1.19); eBOSS +0.089 (z = 0.30).
     - Arc midpoint: DESI +0.117 (z = 0.64); eBOSS +0.355 (z = 1.29).
   - A modest, non-significant excess near the arc centre is allowed by the data. It is ~10x below the local claimed-excess prediction (~1.8).

2. **Significance wording.** The claimed-excess prediction exceeds every null realisation by about 4x. The band DESI LRG prediction is 0.47 against a null maximum of ~0.12. The Gaussian-equivalent is ~10 sigma and is quoted only as an extrapolation.

3. **Shift grid.**
   - DESI LRG: 18 of 25 positions evaluable. The 7 uncovered positions are northward shifts falling in the DESI DR1 hole.
   - eBOSS covers all 25. Max-statistic p = 0.69 for both.
   - The reviewer's independent registration of Lopez Fig. 1 against Anand21 (r = 0.414 at zero offset, the global maximum) fixes the origin to <= 10 Mpc.

4. **Independence.** DESI LRG, DESI ELG and eBOSS LRG sample the same cosmic-variance field, which dominates the null SDs. Their agreement checks instrument and selection systematics, not statistical replication. No combined significance is quoted.

5. **Band area.** Point-sampled covered area of the RA/Dec box is 227.5 deg2 (DESI LRG) and 245.2 deg2 (eBOSS), against 252.5 and 270.9 deg2 for the disc-union. Band mass numbers carry a ~10% systematic. Revised band bound: M_excess < ~2.9-3.2e17 Msun, a ~5.7-6.3x exclusion.

## B. Big Ring (pre-registered secondary, PREREG_H23_amendment3_BigRing.md)

### Footprint
- 45 BR-ring markers and 8 inner-filament markers were extracted from Lopez+2024 Fig. 2 (on-sky RA/Dec).
- Calibrated against Anand21 absorbers: 43/45 ring and 8/8 filament markers match within 0.1 deg; median residual 0.012 deg.
- Ring: RA 209.7-221.3, Dec 45.6-53.9, centroid (216.0, 50.0).
- F_BR is the union of 47.5 Mpc discs (0.959 deg), area 47.6 deg2. F_BRall adds the filament and 3 matched additional points, area 59.9 deg2.

### Coverage
DESI DR1 has zero coverage (coverage fraction 0.0), so the test is eBOSS LRG only, as pre-declared.

### Results (c16_BR_evaluation.json, c16_fig_BR.png)

| footprint | delta_obs | null mean +- sd (n) | z | altside z | 95% UB delta | UB delta_m (b=2.3) | UB M_excess | claimed-excess prediction | null max |
|---|---|---|---|---|---|---|---|---|---|
| F_BR | +0.080 | 0.016 +- 0.130 (441) | +0.50 | +1.01 | 0.258 | 0.112 | 1.6e17 Msun | 0.95 | 0.54 |
| F_BRall | -0.038 | 0.030 +- 0.125 (449) | -0.54 | +0.37 | 0.133 | 0.058 | 1.05e17 Msun | 0.76 | 0.51 |

- Claimed BR excess (Lopez+24 alpha hull): absorber overdensity 0.75 in 21.8e6 Mpc3. With their delta_n = delta_m convention this is 6.0e17 Msun.
- Our 95% bounds are 3.7x (ring) and 5.7x (ring + filament) below it.
- The predictions lie beyond every null rotation.

### Map
- The eBOSS slice overdensity map shows no overdense ring. Members sit on mixed, mostly near-zero contrast, and the ring interior is underdense.
- Unrelated patches elsewhere in the field reach +0.5 at 1.5 deg smoothing, as expected for large-scale structure.

## C. Not done
- Huge-LQG (Clowes+2013): the e-print has no member table (members appear only in EPS sky plots). Not tested this cycle.
- Giant Ring (Lopez+2026, arXiv:2604.17534): no coordinates. It encompasses the GA and BR, which are both null here.
