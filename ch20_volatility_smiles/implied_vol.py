import numpy as np
from bs import black_scholes
from Vega import Vega
from inputs import get_inputs

def implied_vol_newton(price, S, K, r, T, q = 0, option_type = "call", sigma0 =0.3, max_iter = 100) :
    sigma = sigma0
    for _ in range(max_iter) :
        diff = black_scholes(S, K, r, sigma, T, q, option_type = option_type) - price
        # 이론값 - 시장가격 차이가 매우 적어지면 비교적 정확한 IV가 찾아졌다고 판단 후 종료
        if abs(diff) < 1e-8 :
            return sigma
        v = Vega(S, K, r, sigma, T, q)
        if v < 1e-10 :
            return np.nan
        #뉴턴-랩슨법으로 b-l값을 시장가격에 수렴시키며 sigma 업데이트함.
        sigma = sigma - diff / v
        # 음수로 튀면 작은 값으로 되돌림
        if sigma <= 0:           
            sigma = 1e-4
    return np.nan


if __name__ == "__main__":
    # 기본값은 Hull 15장 예제 (S=21, K=20, r=10%, T=0.25, 콜 가격 1.875), 책: 23.5%
    params = get_inputs(price = 1.875, S = 21, K = 20, r = 0.10, T = 0.25, q = 0)
    print(f"콜 내재변동성: {implied_vol_newton(**params, option_type = "call"):.4f}")
    print(f"풋 내재변동성: {implied_vol_newton(**params, option_type = "put"):.4f}")
