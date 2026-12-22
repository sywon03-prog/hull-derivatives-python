import numpy as np
from scipy.stats import norm
from bs import d1_d2
from inputs import get_inputs

#df/dsigma
def Vega(S, K, r, sigma, T, q = 0) :
    d1,d2 = d1_d2(S, K, r, sigma, T, q)
    Vega = S * np.sqrt(T) * norm.pdf(d1) * np.exp(-q * T)
    return Vega



if __name__ == "__main__":
    # 기본값은 Hull 19장 예제 (책: 12.1, 0.121 / 1%p)
    params = get_inputs(S = 49, K = 50, r = 0.05, sigma = 0.20, T = 20 / 52, q = 0)
    print(f"vega   = {Vega(**params):.1f}, "
          f"{Vega(**params) / 100:.3f} / 1%p")
