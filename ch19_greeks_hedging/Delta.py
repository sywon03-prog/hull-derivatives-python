import numpy as np
from scipy.stats import norm
from bs import d1_d2
from inputs import get_inputs

#df / dS
def Delta(S, K, r, sigma, T, q = 0, option_type = "call") :
    d1, d2 = d1_d2(S, K, r, sigma, T, q)
    if (option_type == "call") :
        Delta = norm.cdf(d1) * np.exp(- q * T) 
    else : 
        Delta = (norm.cdf(d1) - 1 ) * np.exp(- q * T) 

    return Delta


if __name__ == "__main__":
    # 기본값은 Hull 19장 예제 (책: 콜 0.522)
    params = get_inputs(S = 49, K = 50, r = 0.05, sigma = 0.20, T = 20 / 52, q = 0)
    print(f"call delta  = {Delta(**params, option_type = "call"):.3f}")
    print(f"put delta   = {Delta(**params, option_type = "put"):.3f}")

