# Amendment 3: Big Ring (BR) secondary test. Frozen before any galaxy count in the BR footprint.

The direction declared the BR as a secondary eBOSS-only test with the same rules.

## Footprint
- Source: Lopez+2024 (arXiv:2402.07591v2) Fig. 2 (topcat_visually_identified.png). On-sky RA/Dec axes; 45 blue BR markers, 8 orange inner-filament markers, 3 black 'additional' markers.
- Markers were extracted automatically by colour. The pixel-to-sky mapping was calibrated by least squares on nearest Anand21 absorbers in z = 0.742-0.862. Result: 55 matched; median residual 0.012 deg (c16_BR_digitise.py, c16_BR_members_digitised.json).
- BR members: 43 of 45 blue markers match an Anand21 absorber within 0.1 deg. Catalogue positions are used where matched, figure positions otherwise.
- PRIMARY F_BR: union of discs of radius 47.5 Mpc (0.959 deg at D_C(0.802)) around the 45 BR-ring members.
- SECONDARY F_BRall: the same around BR + inner filament + additional (56 points).

## Test
- Same slice and side bands, same side-band-normalised statistic and R_ref.
- Rotation null: seeds 16018 (F_BR) and 16019 (F_BRall); >= 3 deg clear of the footprint; coverage >= 0.8.
- Tracers: eBOSS LRG primary. DESI LRG/ELG are reported only if GA-style coverage >= 0.8; DR1 has a hole at Dec > 44 near RA 205-225.
- Claim rule for eBOSS-only: 'counterpart detected' if (delta - mean)/sd > 4 and the alternative side band agrees in sign. Otherwise a null with UB95 on delta and on delta_m = UB/2.3.
- Comparison: Lopez+2024 alpha-hull overdensity 0.75 in V = 21.8e6 Mpc3. With their delta_n = delta_m assumption this is a mass excess of 6.0e17 Msun (rho_m = 3.67e10 Msun/Mpc3).
- The prediction for our footprint is b * 6.0e17 / M_mean(footprint).
