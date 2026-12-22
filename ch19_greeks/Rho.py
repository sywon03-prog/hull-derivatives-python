import numpy as np
from scipy.stats import norm
from bs import d1_d2
from inputs import get_inputs

#df/dr
def Rho(S, K, r, sigma, T, q = 0, option_type = "call"):
    d1, d2 = d1_d2(S, K, r, sigma, T, q)
    if (option_type == "call"):
        Rho = K * T * np.exp(- r * T) * norm.cdf(d2)
    else :
        Rho = - K * T * np.exp(- r * T) * norm.cdf(-d2)

    return Rho


if __name__ == "__main__":
    # 기본값은 Hull 19장 예제 (책: 콜 8.91, 0.0891 / 1%p)
    params = get_inputs(S = 49, K = 50, r = 0.05, sigma = 0.20, T = 20 / 52, q = 0)
    print(f"call rho    = {Rho(**params, option_type = "call"):.2f}, "
          f"{Rho(**params, option_type = "call") / 100:.4f} / 1%p")
    print(f"put rho     = {Rho(**params, option_type = "put"):.2f}, "
          f"{Rho(**params, option_type = "put") / 100:.4f} / 1%p")
