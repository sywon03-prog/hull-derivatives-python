import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from implied_vol import implied_vol_newton
import scienceplots
import os
BASE = os.path.dirname(os.path.abspath(__file__))

data = pd.read_csv(os.path.join(BASE, "qqq_chain.csv"))
S = data["S"].iloc[0]
picked = list(data["expiry"].unique())

#무위험 수익률
r = 0.04

# 풋-콜 패리티로 만기별 q 역산 (정제 전, 등가격에 가장 가까운 콜, 풋 한 쌍으로 구함. hull에서 나온 방법)
calls = data[data["type"] == "call"][["expiry", "T", "strike", "mid"]]
puts = data[data["type"] == "put"][["expiry", "T", "strike", "mid"]]
pairs = calls.merge(puts, on=["expiry", "T", "strike"], suffixes=("_c", "_p"))

q_by_expiry = {}
for exp in picked :
    sub = pairs[pairs["expiry"] == exp]
    row = sub.iloc[(sub["strike"] - S).abs().argmin()]
    T = row["T"]
    S_eqT = row["mid_c"] - row["mid_p"] + row["strike"] * np.exp(-r * T)
    q_by_expiry[exp] = -np.log(S_eqT / S) / T

data["q"] = data["expiry"].map(q_by_expiry)
print(q_by_expiry)

# 데이터 정제
otm = ((data["type"] == "call") & (data["strike"] > S)) | ((data["type"] == "put") & (data["strike"] < S))
data = data[otm]

data = data[(data["bid"] > 0) & (data["openInterest"] > 0)]

data = data[(data["strike"] >= 0.85 * S) & (data["strike"] <= 1.15 * S)]

data = data.sort_values(["expiry", "strike"]).reset_index(drop=True)

data["iv"] = data.apply(
    lambda row: implied_vol_newton(row["mid"], row["S"], row["strike"], r, row["T"], row["q"], row["type"]),
    axis=1,
)

print(data["iv"])

plt.style.use(['science', 'no-latex'])

fig, ax = plt.subplots(figsize=(8, 5))
for exp, g in data.groupby("expiry"):
    ax.plot(g["strike"] / g["S"], g["iv"], label=f"{exp} (T={g['T'].iloc[0]:.2f})")
ax.axvline(1.0, color="gray", ls="--", lw=0.8)
ax.set_xlabel("Moneyness $K/S_0$")
ax.set_ylabel("Implied volatility")
ax.legend()

fig.tight_layout()
fig_path = os.path.join(BASE, "figures", "volatility_smiles.png")
fig.savefig(fig_path, dpi=300, bbox_inches="tight")
plt.show()