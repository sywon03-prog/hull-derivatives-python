import yfinance as yf
import pandas as pd
import os
BASE = os.path.dirname(os.path.abspath(__file__))

tk = yf.Ticker("QQQ")

S = tk.history(period = "1d")["Close"].iloc[-1]
today = pd.Timestamp.today().normalize()

# 만기일 계산
exps = pd.Series(pd.to_datetime(tk.options))
days = (exps - today).dt.days

#1달,3달,6달과 가장 가까운 만기일 선택
targets = [30, 90, 180]
picked = [exps[(days - d).abs().idxmin()].strftime("%Y-%m-%d") for d in targets]

rows = []
for exp in picked :
    ch = tk.option_chain(exp)
    T = (pd.Timestamp(exp) - today).days / 365
    for typ, df in [("call", ch.calls), ("put", ch.puts)] :
        rows.append(df.assign(expiry=exp, T=T, type=typ))

#만기별 풋,콜을 담은 rows 세로로 붙이고, 두 열 추가(QQQ가격 S, 중앙 호가 mid)
data = pd.concat(rows, ignore_index=True)
data["S"] = S
data["mid"] = (data["bid"] + data["ask"]) / 2
data.to_csv(os.path.join(BASE, "qqq_chain.csv"), index=False)
print(data)
print(picked, f"S = {S:.2f}")
