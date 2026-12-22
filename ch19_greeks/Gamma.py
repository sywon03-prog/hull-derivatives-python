import numpy as np
from scipy.stats import norm
from bs import d1_d2
from inputs import get_inputs

#d2f / dS2
def Gamma(S, K, r, sigma, T, q = 0):
    d1, d2 = d1_d2(S, K, r, sigma, T, q)
    gamma = (norm.pdf(d1) * np.exp(-q * T)) / (S * sigma * np.sqrt(T))
    return gamma


if __name__ == "__main__":
    # 기본값은 Hull 19장 예제 (책: 0.066)
    params = get_inputs(S = 49, K = 50, r = 0.05, sigma = 0.20, T = 20 / 52, q = 0)
    print(f"gamma  = {Gamma(**params):.3f}")
