import numpy as np
from scipy.stats import norm
from bs import d1_d2
from inputs import get_inputs

#df / dt
def Theta(S, K, r, sigma, T, q = 0, option_type = "call") :
    d1,d2 = d1_d2(S, K, r, sigma, T, q)

    if(option_type == "call") : 
        Theta = (-S * norm.pdf(d1) * sigma * np.exp(- q * T)) / (2 * np.sqrt(T)) + (q * S * norm.cdf(d1) * np.exp(-q * T )) - (r * K * np.exp(-r * T) * norm.cdf(d2))

    else :
        Theta = (-S * norm.pdf(d1) * sigma * np.exp(- q * T)) / (2 * np.sqrt(T)) - (q * S * norm.cdf(-d1) * np.exp(-q * T )) + (r * K * np.exp(-r * T) * norm.cdf(-d2))

    return Theta



if __name__ == "__main__":
    # 기본값은 Hull 19장 예제 (책: 콜 -4.31 / 년, -0.0118 / 일)
    params = get_inputs(S = 49, K = 50, r = 0.05, sigma = 0.20, T = 20 / 52, q = 0)
    print(f"call theta  = {Theta(**params, option_type = "call"):.2f} / 년, "
          f"{Theta(**params, option_type = "call") / 365:.4f} / 일")
    print(f"put theta   = {Theta(**params, option_type = "put"):.2f} / 년, "
          f"{Theta(**params, option_type = "put") / 365:.4f} / 일")
