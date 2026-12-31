"""Infrared (NEOWISE) and visible (Gaia, ZTF) light curves of Gaia DR4 2058848102993617920, with dust temperature. Reads and writes ../results."""
import csv, os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); R = os.path.join(H, "results")
# NEOWISE: median of each six-monthly visit, clean single exposures only
L = [l for l in open(os.path.join(R, "neowise_single_exposures.tbl")) if l.strip()]
h = [c.strip() for c in next(l for l in L if l[0] == "|").strip().strip("|").split("|")]
D = pd.DataFrame([l.split() for l in L if l[0] not in "\\|"], columns=h).replace("null", np.nan)
D = D[(D.cc_flags.str[:2] == "00") & (D.qual_frame != "0")]
for c in ("mjd", "w1mpro", "w2mpro"): D[c] = D[c].astype(float)
D["visit"] = ((D.mjd - 56650) / 182.6).round()
se = lambda m: max(.01, 1.2533 * m.std() / np.sqrt(m.count()))
V = D.groupby("visit").agg(mjd=("mjd", "mean"), n=("mjd", "size"), W1=("w1mpro", "median"), e_W1=("w1mpro", se), W2=("w2mpro", "median"), e_W2=("w2mpro", se))
V = V[V.n >= 4].reset_index(drop=True)
# excess over the 2010 AllWISE catalogue values (W1 12.718, W2 12.746), blackbody colour temperature of the added light
f = lambda m, z: z * 1e3 * 10 ** (-.4 * m)
x1, x2 = f(V.W1, 309.54), f(V.W2, 171.79); x1, x2 = x1 - f(12.718, 309.54), x2 - f(12.746, 171.79)
T = np.arange(300, 3001, 5); B = lambda l: 1 / (np.exp(14387.77 / (l * T)) - 1) / l**3; ratio = B(4.6) / B(3.35)
V["excess_W1_mJy"], V["excess_W2_mJy"] = x1.round(2), x2.round(2)
V["dust_T_K"] = [int(T[np.argmin(abs(ratio - b / a))]) if a > .5 else None for a, b in zip(x1, x2)]
V.round(3).to_csv(os.path.join(R, "neowise_visits.csv"), index=False); print(V.round(2).to_string())
G = pd.read_csv(os.path.join(R, "gaia_epochs.csv"))
Z = pd.read_csv(os.path.join(R, "ztf.csv"))
fig, ax = plt.subplots(2, 1, figsize=(10, 6.6), sharex=True, dpi=150); yr = lambda m: 2000 + (np.asarray(m) - 51544.5) / 365.25
ax[0].errorbar(yr(V.mjd), V.W1, V.e_W1, fmt="o-", color="#2a78d6", lw=1.5, ms=6); ax[0].errorbar(yr(V.mjd), V.W2, V.e_W2, fmt="s-", color="#eb6834", lw=1.5, ms=6)
ax[0].text(yr(V.mjd.iloc[-1]) + .15, V.W1.iloc[-1], "W1, 3.4 µm", va="center"); ax[0].text(yr(V.mjd.iloc[-1]) + .15, V.W2.iloc[-1], "W2, 4.6 µm", va="center")
ax[0].invert_yaxis(); ax[0].set_ylabel("Infrared (mag)"); ax[0].set_title("The infrared rises in 2015. The first deep visible dip comes in late 2017.", loc="left", fontsize=12)
ax[1].plot(yr(G.mjd), G.dG, "o", color="#4a3aa7", ms=4, label="Gaia G"); r = Z[Z["filter"] == "zr"]; ax[1].plot(yr(r.mjd), r.dmag, ".", color="#1baf7a", ms=2.5, label="ZTF r")
ax[1].invert_yaxis(); ax[1].set_ylabel("Visible, change (mag)"); ax[1].set_xlabel("Year"); ax[1].legend(frameon=False, loc="lower left", markerscale=1.5); ax[1].set_xlim(2013.8, 2027)
for a in ax: a.grid(alpha=.25, lw=.6); [a.spines[s].set_visible(False) for s in ("top", "right")]
fig.tight_layout(); fig.savefig(os.path.join(H, "figures", "light_curves.png"))
