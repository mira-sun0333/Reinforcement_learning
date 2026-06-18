import numpy as np
import matplotlib.pyplot as plt

# --- 1. 模拟数据生成 ---
# 假设真实的状态价值函数是一个复杂的非线性关系（比如正弦波加噪声）
np.random.seed(42)
states_s = np.linspace(0, 10, 50) # 一维状态 s
true_values = np.sin(states_s) * 5 + np.random.normal(0, 0.5, 50) # 真实价值 v(s)

# --- 2. 特征工程 (对应图中的 phi(s)) ---
# 图片展示的是二阶近似：phi(s) = [s^2, s, 1]
# 注意：这里我们把原本的一维输入 s，变成了三维输入 [s^2, s, 1]
X_features = np.column_stack([states_s**2, states_s, np.ones_like(states_s)])

# --- 3. 线性回归求解权重 w (对应图中的 w = [a, b, c]) ---
# 虽然我们在拟合曲线，但在数学上，我们是在解一个线性方程组 Xw = y
# 使用 numpy 的最小二乘法求解
weights_w, _, _, _ = np.linalg.lstsq(X_features, true_values, rcond=None)

a, b, c = weights_w
print(f"学习到的参数: a={a:.4f}, b={b:.4f}, c={c:.4f}")

# --- 4. 可视化验证 ---
plt.figure(figsize=(10, 6))

# 画出原始散点
plt.scatter(states_s, true_values, color='blue', label='True Data Points')

# 画出拟合的二阶曲线
predicted_values = a * states_s**2 + b * states_s + c
plt.plot(states_s, predicted_values, color='red', linewidth=2, label=f'Approximation: {a:.2f}s² + {b:.2f}s + {c:.2f}')

plt.title('Second-order Value Function Approximation')
plt.xlabel('State (s)')
plt.ylabel('Value v(s)')
plt.legend()
plt.grid(True)
plt.show()