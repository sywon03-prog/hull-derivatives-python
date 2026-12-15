from monte_carlo import monte_carlo
from monte_carlo import monte_carlo_price
import numpy as np
import matplotlib.pyplot as plt
import scienceplots
import os
BASE = os.path.dirname(os.path.abspath(__file__))
params = dict(S = 50, K = 50, r = 0.05, sigma = 0.3, T = 0.5, q = 0.01, n = 50)

result = monte_carlo(**params)
T = params["T"]
n = params["n"]
t = np.linspace(0, T, n + 1)

plt.style.use(['science', 'no-latex'])

plt.figure(figsize = (8, 5))
for i in range(0,result.shape[0]) :
    plt.plot(t, result[i,:], lw = 0.8, alpha = 0.6)
plt.xlabel("Time $t$")
plt.ylabel("Stock price $S$")

#유러피언 콜 가격 계산 
print(f"{'M':>8} {'call price':>12} {'std error':>12}")
for M in [100, 1000, 10000, 100000] :
    current_value, std_error = monte_carlo_price(**params, option_type = "call", M = M)
    print(f"{M:>8} {current_value:>12.4f} {std_error:>12.4f}")

fig_path = os.path.join(BASE, "figures", "monte_carlo.png")
plt.savefig(fig_path, dpi = 200, bbox_inches = "tight")
plt.show()
