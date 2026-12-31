"""Infrared (NEOWISE) and visible (Gaia, ZTF) light curves of the two stars, with dust temperature. Reads and writes ../results."""
import os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); R = os.path.join(H, "results")
STARS = {  # folder: title, magnitudes of the star alone in W1 and W2 (None: median of the first six visits), file name
    "J2309": ("J2309+5610. The infrared rises in 2017. The visible light fades from 2019 to 2024.", None, "J2309_light_curves.png"),
    "J2009": ("J2009+3537. The infrared rises in 2015. The first deep visible dip comes in late 2017.", (12.718, 12.746), "J2009_light_curves.png")}
T = np.arange(300, 3501, 5); B = lambda l: 1 / (np.exp(14387.77 / (l * T)) - 1) / l**3; ratio = B(4.6) / B(3.35)
flux = lambda m, z: z * 1e3 * 10 ** (-.4 * m); yr = lambda m: 2000 + (np.asarray(m) - 51544.5) / 365.25


def visits(star, base):
    """Median of each six-monthly visit (clean exposures only), excess over the star alone, blackbody temperature with bootstrap errors."""
    L = [l for l in open(os.path.join(R, star, "neowise_single_exposures.tbl")) if l.strip()]
    h = [c.strip() for c in next(l for l in L if l[0] == "|").strip().strip("|").split("|")]
    D = pd.DataFrame([l.split() for l in L if l[0] not in "\\|"], columns=h).replace("null", np.nan)
    D = D[(D.cc_flags.str[:2] == "00") & (D.qual_frame != "0")]
    for c in ("mjd", "w1mpro", "w2mpro"): D[c] = D[c].astype(float)
    D["visit"] = ((D.mjd - 56650) / 182.6).round(); rng = np.random.default_rng(1); rows = []
    for _, g in D.groupby("visit"):
        if len(g) < 4: continue
        x = [flux(g[c].dropna().values, z) for c, z in (("w1mpro", 309.54), ("w2mpro", 171.79))]
        rows.append((g.mjd.mean(), len(g), [np.median(rng.choice(q, (2000, len(q))), 1) for q in x], [np.median(q) for q in x]))
    if base: b = [flux(base[0], 309.54), flux(base[1], 171.79)]
    else: b = [np.mean([r[2][j] for r in rows[:6]], 0) for j in (0, 1)]
    out = []
    for m, n, f, q in rows:
        e = [f[j] - b[j] for j in (0, 1)]; t = np.nan
        if all(x.mean() > 2.5 * x.std() for x in e): t = np.array([T[np.argmin(abs(ratio - v / u))] if u > 0 else np.nan for u, v in zip(*e)])
        mag = [-2.5 * np.log10(q[j] / 1e3 / z) for j, z in ((0, 309.54), (1, 171.79))]; em = [1.0857 * f[j].std() / f[j].mean() for j in (0, 1)]
        lo, md, hi = np.nanpercentile(t, [16, 50, 84]) if np.ndim(t) else (np.nan,) * 3
        out.append(dict(mjd=round(m, 3), n=n, W1=mag[0], e_W1=em[0], W2=mag[1], e_W2=em[1], excess_W1_mJy=e[0].mean(), e_excess_W1=e[0].std(), excess_W2_mJy=e[1].mean(), e_excess_W2=e[1].std(), dust_T_K=md, T_low=lo, T_high=hi))
    V = pd.DataFrame(out).round(3); V.to_csv(os.path.join(R, star, "neowise_visits.csv"), index=False); return V


for star, (title, base, name) in STARS.items():
    V = visits(star, base); print(star); print(V.round(2).to_string())
    G = pd.read_csv(os.path.join(R, star, "gaia_epochs.csv")); Z = pd.read_csv(os.path.join(R, star, "ztf.csv")); r = Z[Z["filter"] == "zr"]
    fig, ax = plt.subplots(2, 1, figsize=(10, 6.6), sharex=True, dpi=150)
    for b, c, k, lab in (("W1", "#2a78d6", "o-", "W1, 3.4 µm"), ("W2", "#eb6834", "s-", "W2, 4.6 µm")):
        ax[0].errorbar(yr(V.mjd), V[b], V["e_" + b], fmt=k, color=c, lw=1.5, ms=6, label=lab)
    ax[0].legend(frameon=False, loc="best"); ax[0].invert_yaxis(); ax[0].set_ylabel("Infrared (mag)"); ax[0].set_title(title, loc="left", fontsize=12)
    ax[1].plot(yr(G.mjd), G.dG, "o", color="#4a3aa7", ms=4, label="Gaia G"); ax[1].plot(yr(r.mjd), r.dmag, ".", color="#1baf7a", ms=2.5, label="ZTF r")
    ax[1].invert_yaxis(); ax[1].set_ylabel("Visible, change (mag)"); ax[1].set_xlabel("Year"); ax[1].legend(frameon=False, loc="lower left", markerscale=1.5); ax[1].set_xlim(2013.8, 2026.5)
    for a in ax: a.grid(alpha=.25, lw=.6); [a.spines[s].set_visible(False) for s in ("top", "right")]
    fig.tight_layout(); fig.savefig(os.path.join(H, "figures", name)); plt.close(fig)
