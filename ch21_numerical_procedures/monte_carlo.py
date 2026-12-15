import numpy as np
from inputs import get_inputs

def monte_carlo(S, K, r, sigma, T, q = 0, n = 50, M = 100) :
    dt = T / n
    #난수 
    eps = np.random.standard_normal((M, n))            
    next_steps = np.exp((r - q - sigma**2 / 2) * dt + sigma * np.sqrt(dt) * eps)

    result = np.ones((M, n + 1))
    result[:,0] = S
    for i in range(0,n) :
        result[:,i+1] = result[:,i] * next_steps[:,i]
    return result

#유러피언 옵션 가격과 표준오차 계산 
def monte_carlo_price(S, K, r, sigma, T, q = 0, option_type = "call", n = 50, M = 100) :
    result = monte_carlo(S, K, r, sigma, T, q, n, M)
    exp_price = result[:,-1]
    if(option_type == "call"):
        payoff = np.maximum(exp_price - K, 0)
    else :
        payoff = np.maximum(K - exp_price, 0)
    average = np.mean(payoff)
    current_value = average * np.exp(- r * T)
    std_error = np.std(payoff) / np.sqrt(M) * np.exp(- r * T)
    return current_value, std_error


if __name__ == "__main__":
    # 기본값은 README의 입력값
    params = get_inputs(S = 50, K = 50, r = 0.05, sigma = 0.3, T = 0.5, q = 0.01, n = 50, M = 100000)
    price, std_error = monte_carlo_price(**params, option_type = "call")
    print(f"몬테카를로 콜 가격: {price:.4f} (표준오차 {std_error:.4f})")
    price, std_error = monte_carlo_price(**params, option_type = "put")
    print(f"몬테카를로 풋 가격: {price:.4f} (표준오차 {std_error:.4f})")
