import numpy as np
import matplotlib.pyplot as plt

# 设置真实分布 p0: P(X=+1)=0.5, P(X=-1)=0.5
true_expectation = 0.0  # 理论值

# 模拟不同样本量下的估计值
sample_sizes = [10, 50, 100, 500, 1000, 5000]
estimates = []

for n in sample_sizes:
    # 从分布 p0 中采样 n 个样本
    samples = np.random.choice([+1, -1], size=n, p=[0.5, 0.5])
    # 计算样本均值作为期望估计
    estimate = np.mean(samples)
    estimates.append(estimate)

# 可视化结果
plt.figure(figsize=(10, 6))
plt.plot(sample_sizes, estimates, 'bo-', label='Sample Mean Estimate')
plt.axhline(y=true_expectation, color='r', linestyle='--', label=f'True Expectation = {true_expectation}')
plt.xlabel('Number of Samples (N)')
plt.ylabel('Estimated E[X]')
plt.title('Monte Carlo Estimation of E[X] using Sample Mean')
plt.legend()
plt.grid(True)
plt.show()

# 打印结果
print("样本量\t估计值")
for n, est in zip(sample_sizes, estimates):
    print(f"{n}\t{est:.4f}")