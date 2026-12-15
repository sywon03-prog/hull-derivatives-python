import numpy as np
from scipy.stats import norm
from inputs import get_inputs



def black_scholes(S, K, r, sigma, T, q = 0, option_type = "call") :
    d2 = -(np.log(K) - (np.log(S) + (r - q - (sigma**2 / 2))*T)) / (sigma * np.sqrt(T))
    d1 = d2 + sigma*np.sqrt(T)

    if(option_type == "call"):
        c = S*np.exp(-q * T) * norm.cdf(d1) - K*np.exp(-r * T) * norm.cdf(d2)
        return c
    else :
        p = K*np.exp(-r * T) * norm.cdf(-d2) - S*np.exp(-q * T) * norm.cdf(-d1)
        return p


def put_call_parity(S, K, r, sigma, T, q = 0) :
    p = black_scholes(S, K, r, sigma, T, q, option_type = "put")
    c = black_scholes(S, K, r, sigma, T, q, option_type = "call")

    return np.isclose(c - p, S*np.exp(-q * T) - K * np.exp(-r * T))

if __name__ == "__main__":
    # 기본값은 Hull 15장 예제 입력 (S=42, K=40, r=10%, sigma=20%, T=0.5), 책: c = 4.76, p = 0.81
    params = get_inputs(S = 42, K = 40, r = 0.10, sigma = 0.20, T = 0.5, q = 0)
    price = black_scholes(**params, option_type = "call")
    print(f"블랙-숄즈 콜 가격: {price:.4f}")
    price = black_scholes(**params, option_type = "put")
    print(f"블랙-숄즈 풋 가격: {price:.4f}")
    print(f"풋-콜 패리티 검증 : {put_call_parity(**params)}")
