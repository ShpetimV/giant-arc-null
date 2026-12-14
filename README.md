# No galaxy counterpart to the Giant Arc

The [Giant Arc](https://en.wikipedia.org/wiki/Giant_Arc) is a claimed structure about 1 Gpc (~3 billion light-years) long at redshift z ≈ 0.8 ([Lopez, Clowes & Williger 2022](https://arxiv.org/abs/2201.06875)). It was found as a chain of 44 Mg II absorbers: gas clouds that show up as absorption lines in the spectra of background quasars. A real structure of that size would be hard to fit into standard cosmology.

If the arc is a real concentration of matter, galaxies should pile up there too. This repository counts them, using two large spectroscopic galaxy surveys:

- **DESI DR1**: luminous red galaxies (LRG) and emission-line galaxies (ELG)
- **SDSS eBOSS**: luminous red galaxies

**Result: there is no excess of galaxies in the Giant Arc region.** The matter excess is at least **7.6–19× smaller** than claimed. The range depends on how strongly the absorbers trace matter. The data favour a chance alignment of sparse tracers, as [Sawala et al. 2025](https://arxiv.org/abs/2502.03515) argued from simulations, over a real Gpc-scale structure.

![Null distributions vs the Giant Arc](results/c16_fig_null_vs_GA.png)

*Grey: galaxy overdensity in the same footprint placed at random positions on the sky. Red: the Giant Arc. Blue dashed: what the claimed mass excess predicts (absorber bias 1). Top row: the pre-declared band. Bottom row: a narrow tube along the arc.*

## Plain-language summary

- We drew the arc's outline on the sky from the published figure.
- In that region and redshift range we counted about 19,000 DESI galaxies, compared with neighbouring redshift ranges.
- We did the same for hundreds of copies of the outline rotated to random places on the sky, which shows how much the count varies by chance.
- The arc region looks completely ordinary: +1.8% ± 4.3%.
- If the arc held as much extra mass as claimed, the excess would be +47% over the band and +74% to +185% in the narrow tube. No random placement came close to that.

## Key numbers

Statistic: δ = (galaxies in the arc's redshift slice ÷ galaxies in side bands), relative to the same ratio over the whole northern sky, minus 1. Side bands are z = 0.62–0.70 and 0.90–0.98. Taking this ratio cancels survey completeness on the sky. Null: random rotations of the footprint on the sphere.

| Footprint | Tracer | δ observed | Null mean ± SD | z | Null placements |
|---|---|---|---|---|---|
| Band (RA 200–232°, Dec 33–44°), pre-declared | DESI LRG | +0.018 | 0.011 ± 0.043 | +0.16 | 648 |
| | DESI ELG | +0.025 | | +0.53 | 641 |
| | eBOSS LRG | +0.043 | | +0.75 | 190 |
| Tube (±75 Mpc around the arc spine) | DESI LRG | −0.035 | 0.000 ± 0.083 | −0.43 | 911 |
| | DESI ELG | −0.037 | | −0.46 | 894 |
| | eBOSS LRG | +0.030 | | +0.09 | 339 |

- **Upper bound:** 95% upper bound on the DESI LRG excess in the tube is 0.097. That means a matter overdensity δ_m < 0.048 for galaxy bias 2, or an excess mass M < 9.5 × 10¹⁶ M☉. The claim is 1.8 × 10¹⁸ M☉.
- **Claim prediction:** the claimed excess predicts δ_LRG(tube) = 1.85 / b_abs, which is 0.74–1.85 for absorber bias 2.5–1. Every value in that range lies beyond all 911 null placements; the largest null value is 0.274.
- **Combined tension:** including the claim's own counting uncertainty, the tension is **4.1–4.3σ** against the claim's MST overdensity (1.3 ± 0.3). It is only **1.5σ** against its CHMS overdensity (0.9 ± 0.6). The galaxy measurement is precise enough that the claim's own uncertainty now sets this limit.
- **Controls:** all null. These were alternative side bands, off-slice redshift windows, a ±3° grid of shifted footprints (max-statistic p = 0.69), recovery of an injected signal (0.261 recovered vs 0.255 injected), and a control on absorber density.
- **Big Ring** (secondary test, eBOSS only, since DESI DR1 does not cover it): δ = +0.080 vs 0.016 ± 0.130 (z = +0.50). Tension with the claim is 1.7–2.9σ, a much weaker result.

![Maps](results/c16_fig_GA_maps.png)

*Left: public Mg II absorbers (Anand et al. 2021) in the arc's redshift slice. Right: DESI LRG overdensity. Red curves: the tube tested. Dotted: the pre-declared band.*

## How confident should you be?

**The galaxy measurement itself is robust.** Two independent reviews rebuilt it from the raw survey catalogues with their own code, footprints and null tests, and both reproduced it (see `docs/reviews/`). The two main steps also re-run to identical output from this repository.

**What is not settled:**

- **Arc position:** Lopez et al. did not publish the arc's member list. The tube is traced from their Fig. 1. A reviewer cross-correlated that figure with the public absorber catalogue and found the best match at zero offset (r = 0.41; the mirrored map gives 0.01). The wider band is a safety margin around it.
- **Absorbers vs matter:** converting absorber counts to matter needs an absorber bias. We propagate 1–2.5 throughout.
- **Strength of the rejection:** it is limited by the original claim's own uncertainty, as above. Against the CHMS overdensity estimate it is weak.
- **Prior work:** our literature search was not exhaustive. We found no earlier test using galaxy redshifts.
- **Review status:** this is not peer reviewed. The analysis was run by an autonomous AI research pipeline (Claude Code), with pre-registration and two independent AI skeptic reviews. A human expert has not checked it yet.

The fair summary is: **no galaxy overdensity at the claimed amplitude**. It is not "the absorbers are not there". The absorbers are real; the question is whether they trace a giant structure.

## Repository layout

```
code/        analysis scripts, in the order they were run (paths.py sets folders)
results/     outputs: JSON results, figures, null samples, galaxy table, cell counts
results/logs stdout of each script run
data/        Anand+21 Mg II absorber catalogue (converted to Parquet)
docs/        pre-registration, amendments, report, addenda, and the two independent reviews
```

The docs keep their original internal file paths (`experiments/runs/cycle_0016/...`). Those files are in `code/` and `results/` here.

## Reproduce

Python 3.14, packages in `requirements.txt`.

```
pip install -r requirements.txt
cd code
python c16_GA_evaluation.py        # main Giant Arc test (~20 s), writes results/c16_GA_evaluation.json
python c16_bias_propagation.py     # bounds and absorber-bias propagation
python c16_BR_evaluation.py        # Big Ring
```

These start from the included galaxy table (`results/c16_tracers_ngc.parquet`, ~3 million galaxies with RA, Dec, z, tracer). To rebuild that table from scratch, download the public catalogues and convert them to Parquet with lower-case column names in `data/`:

- DESI DR1 `zall-pix-iron.fits` (~22 GB): https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/zcatalog/v1/zall-pix-iron.fits, saved as `data/desi_zall.parquet`
- SDSS DR17 `specObj-dr17.fits` (~7 GB): https://data.sdss.org/sas/dr17/sdss/spectro/redux/specObj-dr17.fits, saved as `data/sdss_specobj.parquet`

Then run `c16_build_tracers.py` and `c16_null_calibration.py`. The exact selections are at the top of `c16_build_tracers.py`.

The scripts that trace footprints from Lopez et al.'s figures (`c16_lopez_fig_fetch*.py`, `c16_BR_fig_fetch.py`) download them from arXiv into `data/lopez_figs/`. They are not redistributed here.

## Data and credits

- DESI Collaboration, DR1 (2025). SDSS DR17 / eBOSS. Anand, Nelson & Kauffmann 2021, MNRAS 504, 65 (Mg II catalogue).
- Lopez, Clowes & Williger 2022, MNRAS 516, 1557; Lopez et al. 2024 (Big Ring, arXiv:2402.07591).
- Sawala et al. 2025 (arXiv:2502.03515); Sawala & Teeriaho 2025 (arXiv:2505.11072).

Survey data are redistributed in reduced form with attribution; see each source's terms. Code is MIT licensed.
