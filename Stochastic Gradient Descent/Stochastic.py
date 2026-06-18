import numpy as np
import matplotlib.pyplot as plt

# 1. 定义目标函数 M(θ) = θ^3 - 5，我们想求 M(θ) = 0 的根
def true_function(theta):
    return theta**3 - 5

# 2. 定义带噪声的观测函数 Y = M(θ) + noise
def noisy_observation(theta, noise_std=1.0):
    return true_function(theta) + np.random.normal(0, noise_std)

# 3. Robbins-Monro 算法实现
def robbins_monro(initial_theta, step_size_func, max_iter=1000):
    theta = initial_theta
    history = [theta]
    for n in range(1, max_iter + 1):
        # 获取带噪声的观测值
        y_n = noisy_observation(theta)
        # 更新参数：θ_{n+1} = θ_n - a_n * (Y_n - α)，这里 α=0
        a_n = step_size_func(n)
        theta = theta - a_n * y_n
        history.append(theta)
    return history

# 4. 随机梯度下降 (SGD) 实现（作为对比）
def stochastic_gradient_descent(initial_theta, step_size_func, max_iter=1000):
    theta = initial_theta
    history = [theta]
    for n in range(1, max_iter + 1):
        # 计算真实梯度（在 SGD 中，我们通常用单个样本的梯度近似）
        # 对于 f(θ) = (θ^3 - 5)^2 / 2，梯度是 (θ^3 - 5) * 3θ^2
        # 但在本例中，为了与 RM 对齐，我们直接使用 M(θ) 作为“梯度”信号
        gradient_signal = true_function(theta) + np.random.normal(0, 1.0)  # 模拟带噪声的梯度
        a_n = step_size_func(n)
        theta = theta - a_n * gradient_signal
        history.append(theta)
    return history

# 5. 设置步长函数（满足收敛条件）
def step_size(n):
    return 1.0 / (n + 10)  # a_n = 1/(n+c)，满足 ∑a_n=∞ 且 ∑a_n²<∞

# 6. 运行算法并绘图
initial_theta = 1.0
rm_history = robbins_monro(initial_theta, step_size)
sgd_history = stochastic_gradient_descent(initial_theta, step_size)

plt.figure(figsize=(12, 5))
plt.plot(rm_history, label='Robbins-Monro', linewidth=2)
plt.plot(sgd_history, label='Stochastic Gradient Descent', linestyle='--')
plt.axhline(y=np.real(np.roots([1, 0, 0, -5])[0]), color='r', linestyle=':', label='True Root')
plt.xlabel('Iteration')
plt.ylabel('Parameter Estimate')
plt.title('Convergence of RM vs SGD')
plt.legend()
plt.grid(True)
plt.show()