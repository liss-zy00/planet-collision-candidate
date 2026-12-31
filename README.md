# Planet collision candidate

**The star Gaia DR4 2058848102993617920 gained hot dust in 2015 and began to dim irregularly about two years later. Two other stars show this sequence, ASASSN-21qj and Gaia20ehk, and both were explained by colliding planets. This one is a candidate, not a confirmed case: a disk around a young star could also do it.**

![Infrared and visible light curves](figures/light_curves.png)

## The star

| | |
|---|---|
| Names | Gaia DR4 2058848102993617920, WISE J200909.63+353707.2, 2MASS J20090961+3537078 |
| Position (J2000) | 20:09:09.62 +35:37:07.8, in Cygnus |
| Brightness | G = 16.76, BP − RP = 2.06, K = 13.2 |
| Parallax | 0.490 ± 0.034 mas, about 2 kpc |
| Possible cluster | Biurakan 2, about 9 million years old. Membership probability 0.5 ([Cantat-Gaudin et al.](https://doi.org/10.1051/0004-6361/202038192)) |

## What the data show

| When | Infrared (WISE, NEOWISE) | Visible (Gaia, ZTF) |
|---|---|---|
| 2010 to May 2014 | W1 − W2 near 0, no hot dust seen | no data used |
| Nov 2014 to May 2015 | W2 brighter by about 0.25 mag, W1 almost unchanged | steady |
| Nov 2015 | clear rise in both bands | steady |
| Nov 2017 | up by 0.8 mag in W1 and 1.2 mag in W2 | first deep dip, 0.6 mag |
| 2018 | still high, with one lower visit in May | small dips |
| Apr 2019 to early 2020 | high | many dips, up to 0.8 mag |
| 2021 | highest point, in May | dips in spring and autumn |
| 2022 to 2025 | fades slowly, until the last data in 2024 | almost steady |

- **Dust temperature:** about 1,100 K at first, then 1,200 to 1,400 K. It comes from the two infrared bands, treating the added light as a blackbody.
- **Dust area:** at least 0.01 au², for a distance of 2 kpc and no correction for interstellar dust.
- **Colour of the dips:** nearly the same depth in BP, G and RP in the first dip, so the dust that crosses the star is not dominated by small grains.

## What we checked

- **Is it the right star?** The nearest bright neighbour is 4.1″ away. The infrared position stays within 0.5″ of our star before and after the rise, so the neighbour is not the source.
- **Are the infrared data clean?** Only exposures without artefact flags in W1 and W2 are used.
- **Is it common?** We looked at the infrared history of 242 stars that dim or brighten, from our own search of Gaia DR4 and from the [fading stars catalogue](https://github.com/Frostbyrne/gaia-dr4-fading-stars). It is the only one where hot dust appears first, stays for years, and the dips follow. Two others are related:

| Star | Infrared | Visible |
|---|---|---|
| Gaia DR4 2031724044526120704 (Gaia19alg) | jumps by 1.1 mag in W2 by April 2019 and stays high | had already dimmed by December 2018 |
| Gaia DR4 2008859837615438592 (ZTF18accatex) | a short, small rise in December 2017, 0.35 mag in W2 | dims by up to 2.5 mag from late 2019 |

  Both were already listed as fading stars. The second one also has the infrared first, but the rise is weak and short.

- **Is it known?** We found no report of its variability in SIMBAD, VSX, Gaia alerts or a web search.

## What could prove it wrong

- **A young star with a disk.** The possible cluster is very young. New infall of gas and dust close to the star could give both the infrared rise and the dips. A spectrum showing strong hydrogen emission would point this way.
- **Hot dust very close in.** At 1,200 to 1,400 K the dust is hotter than in the other two cases (900 to 1,000 K).

**What is needed:** an optical spectrum (star type, age, Hα), near-infrared photometry and new visible monitoring.

## Find what you need

| You want | Go to |
|---|---|
| Infrared, one row per visit, with dust temperature | [`results/neowise_visits.csv`](results/neowise_visits.csv) |
| Infrared, every exposure | [`results/neowise_single_exposures.tbl`](results/neowise_single_exposures.tbl) |
| Gaia DR4 light curve, change in magnitude | [`results/gaia_epochs.csv`](results/gaia_epochs.csv) |
| ZTF light curve | [`results/ztf.csv`](results/ztf.csv) |
| The message to specialists | [`notice_to_astronomers.md`](notice_to_astronomers.md) |

## Reproduce

```bash
python code/figure.py
```

Python 3, numpy, pandas, matplotlib. It rebuilds the infrared table and the figure from the files in `results/`.

## Limits

- Independent work, not peer reviewed.
- Stellar type, reddening and age were not measured here. The cluster membership is uncertain.
- The blackbody temperature uses only two bands.

## Cite and reuse

See [`CITATION.cff`](CITATION.cff). Code under the [MIT licence](LICENSE). Data from ESA Gaia DR4, NASA/JPL WISE and NEOWISE, and the Zwicky Transient Facility (IRSA).
Comparison cases: [ASASSN-21qj, Kenworthy et al. 2023](https://arxiv.org/abs/2310.08360) and [Gaia20ehk, Tzanidakis et al. 2026](https://arxiv.org/abs/2603.10952).
