# Amendment 1 to PREREG_H23. Written before any galaxy count in or near the GA footprint.

## What happened
The pre-registered Anand+2021 SLHC reconstruction (42% EW retention, 95 Mpc) percolates. The group containing absorbers within 5 deg of PSZ2 G069.39+68.05 has 844 members and spans 2206 Mpc (RA 163-227, Dec 36-60). At 85 Mpc no group of >= 30 exists near the GA. Retention 35% gives a 410-member group at RA 204-227, Dec 42-56 (the Big Ring region, not the GA). Retention 50% percolates. Mean-neighbour arithmetic puts 42% retention just above the continuum-percolation threshold. The reconstruction is unstable and is NOT used as the GA footprint (c16_ga_reconstruction.json).

## Footprints used (frozen here)
- F_band (PRIMARY, pre-declared fallback, labelled approximate): RA 200-232, Dec 33-44. It is realised as a union of 0.75-deg discs on a 1-deg grid.
- F_tube (SECONDARY, amendment): an arc spine digitised from Lopez+2022 Fig. 1 (ar5iv asset The_GA_MgII_image.png; tangent plane, east to the right, north up). The 23 blob centres of the GA chain in tangent-plane Mpc are:
  (-461,103) (-514,39) (-472,18) (-414,39) (-371,50) (-350,18) (-297,18) (-255,2) (-202,-3) (-106,2) (-64,-19) (-117,-61) (-27,50) (32,2) (69,60) (106,23) (159,60) (217,39) (228,119) (275,108) (312,76) (355,124) (376,166).
  - Spine: least-squares quadratic y(x), with x in [-530, +390] Mpc.
  - Tube half-width 75 Mpc. It is realised as discs of radius 75 Mpc every 25 Mpc along the spine.
  - Tangent-plane centre assumed at PSZ2 G069.39+68.05 (RA 215.405, Dec 38.361). Mpc are converted to radians with D_C(0.802), flat H0=70, Om=0.27. Inverse gnomonic projection, xi toward east (increasing RA).
  - Known uncertainty: the true field centre may differ by ~1-2 deg. The 75 Mpc (~1.5 deg) half-width partly absorbs this.
- Claim rules are unchanged. F_band is the primary test. F_tube is reported as a secondary test with its own rotation null. Multiplicity: 2 footprints x 3 tracers, with the DESI LRG on F_band as the headline.

## Predicted signal
- If delta_LRG(tube) = 1.2 (claimed delta_m ~0.6, b = 2), the band (area ratio ~0.2) would show ~0.25.
- A structure 4x weaker (tube 0.3) is detectable only in the tube.
