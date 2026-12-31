# Planet collision candidates

**An independent study of a quiet Sun-like star, Gaia DR4 2008859837615438592, that brightened in the infrared in 2017 and then faded irregularly for five years. [Ludvig Flink published this star first](https://doi.org/10.5281/zenodo.25410197), on 19 December 2026, with a more complete analysis. We found it separately on 30 December and did not know his note. What we add: Pan-STARRS shows the star was steady from 2010 to 2014, and against that level it was 5% to 8% brighter twice, in 2018 and in late 2024. The hot dust was gone by July 2026.**

> **Correction, 31 December 2026.** An earlier version of this page said that we found no earlier report of the infrared rise. That was wrong. Please cite [Flink (2026)](https://doi.org/10.5281/zenodo.25562509) for the discovery.

![Infrared and visible light curves of J2309+5610](figures/J2309_light_curves.png)

## J2309+5610

| | |
|---|---|
| Names | Gaia DR4 2008859837615438592, WISE J230959.34+561034.1, ZTF18accatex |
| Position (J2000) | 23:09:59.33 +56:10:33.6, in Cassiopeia |
| Brightness | G = 16.03, BP − RP = 1.17, K = 14.0 |
| Distance | parallax 0.591 ± 0.023 mas, about 1.6 kpc |
| Star, from Gaia DR4 (GSP-Phot) | 5,990 K, log g 4.36, 1.14 solar radii: close to the Sun |

| When | Infrared (NEOWISE) | Visible (Gaia, ZTF) |
|---|---|---|
| 2014 to 2016 | steady, no hot dust seen | steady to 0.01 mag |
| Dec 2017 | +17% at 3.4 µm (7σ), +40% at 4.6 µm (11σ) | about 0.05 mag brighter, same colour, until mid 2018 |
| Late 2018 | still +21% at 4.6 µm (5σ) | back to the earlier level |
| Apr 2019 | back to normal | first dips |
| Late 2019 to 2023 | below normal, as the star itself is covered | irregular fades, up to 1.8 mag in r and 2.1 mag in g |
| 2024 on | back to normal | back to normal |

- **Dust temperature:** about 960 K (850 to 1,110 K) in December 2017, from the two infrared bands. The published cases have 900 to 1,000 K.
- **Dust area:** about 0.0006 au², for 1.6 kpc and that temperature. It is small, a disc of about 3 solar radii.
- **Colour of the fade:** the star gets redder as it fades. The g dimming is 1.24 times the r dimming, so dust covers the star. Ordinary interstellar dust gives about 1.4, so the grains are probably a little larger.

### Credit

- **Flink (2026)** found the infrared rise, the fade, the 5% visible brightening in 2018 and 2024, and the absence of hot dust in SPHEREx in 2025 and 2026. His note also uses TESS, which shows that the dust moved at 35 km/s or more. [Latest version](https://doi.org/10.5281/zenodo.25562509).
- The visible fade is also in the [fading stars catalogue](https://github.com/Frostbyrne/gaia-dr4-fading-stars).

### What we add

**1. The level before the event, from Pan-STARRS (2010 to 2014).** In 37 band and night pairs, corrected with 14 neighbours, the star stays within about 1%, with a few points at 2% to 4%. Flink's note says that these data could not be reached. They give a normal level that does not depend on Gaia or on the choice of a quiet period in ZTF:

| Period | Change in g (mag) | Change in r (mag) |
|---|---|---|
| May to Jul 2018, with hot dust | −0.059 | −0.060 |
| Oct to Dec 2018 | +0.026 | +0.018 |
| Sep to Dec 2024, after the fade | −0.078 | −0.052 |
| Sep to Oct 2025 | −0.020 | −0.002 |

Negative means brighter. The statistical error is 0.004 mag. Neighbouring stars scatter by 0.008 to 0.013 mag, which is the realistic error. So both bright phases are real, and the second one is slightly bluer. We do not know the cause.

**2. No hot dust in July 2026, measured separately.** In 157 SPHEREx images, compared with 14 stars in the same field, the extra light at 4.6 µm is −4 ± 5%. For dust at 960 K it is below 9% (95% confidence). It was +40% in December 2017.

## Second star: J2009+3537

![Infrared and visible light curves of J2009+3537](figures/J2009_light_curves.png)

| | |
|---|---|
| Names | Gaia DR4 2058848102993617920, WISE J200909.63+353707.2 |
| Position (J2000) | 20:09:09.62 +35:37:07.8, in Cygnus |
| Distance | parallax 0.490 ± 0.034 mas, about 2 kpc |
| Star, from Gaia DR4 (GSP-Phot) | 5,030 K, log g 3.70, 2.4 solar radii: too large for a normal star of this temperature |
| Possible cluster | Biurakan 2, about 9 million years old, membership probability 0.5 ([Cantat-Gaudin et al.](https://doi.org/10.1051/0004-6361/202038192)) |

The infrared rises from late 2015, by 0.8 mag at 3.4 µm and 1.2 mag at 4.6 µm by November 2017, stays high until 2021 and then fades slowly. The dust is at 1,100 to 1,400 K. Irregular visible dips of up to 0.8 mag start in November 2017.

**It is probably a young star.** It is too large for its temperature, Gaia's variability classifier gives 0.60 for a young object, Hα emission is hinted at 2.6σ, and it may belong to a young cluster. New material falling into a young disk could produce all of this. Against a long-lived disk, WISE saw no hot dust in 2010.

It is on the automatic candidate list of the fading stars catalogue. We found no discussion of it.

## What we checked

- **Is it the right star?** The neighbours of J2309 are 3.2″ and 3.9″ away and fainter. If one of them had caused the rise, the infrared position would have moved by about 0.5″ to 1″. It moved by less than 0.2″. For J2009 the nearest bright neighbour is 4.1″ away and the position stays within 0.5″.
- **Are the infrared data clean?** Only exposures without artefact flags in W1 and W2 are used.
- **Is it common?** We looked at the infrared history of 242 stars that dim or brighten. In three of them new hot dust appears close to a dimming: these two and Gaia19alg (2031724044526120704), a T Tauri star according to Gaia, which dimmed before its infrared rise.
- **Could J2309 be an accreting white dwarf?** The fading stars catalogue carries the label "nova-like", marked as doubtful. Those stars flicker by a few percent or more all the time. This star was steady to 1% for three years, and its colours are those of a normal star.
- **Others alike.** Another star, [Gaia DR4 458580156490421248](https://github.com/macrogrants/skydex/pull/5152), was reported in December 2026 with an infrared rise as its dips began.

## What could prove it wrong

- **A young star.** Hα emission or lithium in the spectrum of J2309 would point to a young star with a disk.
- **An unusual binary.** Broad emission lines would point to an accreting companion.
- **A change in the star itself.** The star brightened by 5% to 8% in visible light in 2018 and again in 2024. Flink suggests light reflected by the dust in 2018. Slow changes in star spots are another possibility that we did not test.

**What is needed:** a spectrum of J2309 (type, age, Hα, lithium). At magnitude 16 this needs a medium-size telescope. The star is at normal brightness now.

## Find what you need

| You want | Go to |
|---|---|
| J2309: infrared per visit, with dust temperature | [`results/J2309/neowise_visits.csv`](results/J2309/neowise_visits.csv) |
| J2309: visible light curves | [`gaia_epochs.csv`](results/J2309/gaia_epochs.csv), [`ztf.csv`](results/J2309/ztf.csv) |
| J2309: visible level against 2010 to 2014 | [`level_against_pan_starrs.csv`](results/J2309/level_against_pan_starrs.csv) |
| J2309: SPHEREx fluxes, July 2026 | [`spherex_2026.csv`](results/J2309/spherex_2026.csv) |
| J2009: the same | [`results/J2009/`](results/J2009) |
| Every infrared exposure | `neowise_single_exposures.tbl` in each folder |
| The three stars with new dust, side by side | [`results/related_stars.csv`](results/related_stars.csv) |

## Reproduce

```bash
python code/figure.py
```

Python 3, numpy, pandas, matplotlib. It rebuilds the infrared tables and the figures from the files in `results/`. `code/spherex_photometry.py` measures a star in SPHEREx cutouts (it also needs astropy and scipy).

## Limits

- Independent work, not peer reviewed. For J2309 the priority belongs to Flink (2026).
- No spectra. Star types and sizes come from Gaia's automatic analysis, which can fail for unusual stars.
- The temperature uses only two infrared bands.

## Cite and reuse

See [`CITATION.cff`](CITATION.cff). Code under the [MIT licence](LICENSE). Data from ESA Gaia DR4, NASA/JPL WISE and NEOWISE, SPHEREx, Pan-STARRS1 (MAST), and the Zwicky Transient Facility (IRSA).
Comparison cases: [ASASSN-21qj, Kenworthy et al. 2023](https://arxiv.org/abs/2310.08360) and [Gaia20ehk, Tzanidakis et al. 2026](https://arxiv.org/abs/2603.10952).
