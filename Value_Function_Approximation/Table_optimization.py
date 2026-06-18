import numpy as np
import matplotlib.pyplot as plt

# --- 1. 模拟环境设定 (对应图中文字) ---
# 假设状态空间非常大 (|S| is very large)
num_states = 500

# 生成一维状态 s_1 ... s_|S| (横轴)
# 这里我们假设状态是均匀分布在 0 到 10 之间的实数
states = np.linspace(0, 10, num_states)

# 生成真实的策略价值 v_pi(s) (纵轴上的散点)
# 真实情况通常带有噪声，不完全是一条完美的线
true_values = 2 * states + 3 + np.random.normal(0, 1.5, num_states)

# --- 2. 进行函数近似 (对应图中直线) ---
# 我们希望用一个简单的曲线 (这里是直线 y = ax + b) 来近似这些点
# 使用最小二乘法 (Least Squares) 找到最佳的 a 和 b
coefficients = np.polyfit(states, true_values, deg=1) # deg=1 表示一次多项式（直线）
a, b = coefficients[0], coefficients[1]

# 计算近似后的预测值
approximated_values = a * states + b

# --- 3. 绘图展示 (复刻原图) ---
plt.figure(figsize=(10, 6))

# 绘制原始的真实价值点 (图中的小圆圈)
plt.scatter(states, true_values, color='blue', alpha=0.3, label='True Values $v_\pi(s)$')

# 绘制近似函数 (图中的直线 v(s) = as + b)
plt.plot(states, approximated_values, color='red', linewidth=2, label=f'Approximation: $v(s) \\approx {a:.2f}s + {b:.2f}$')

# 添加标签和标题
plt.title('Illustration of Value Function Approximation', fontsize=14)
plt.xlabel('State ($s$)', fontsize=12)
plt.ylabel('Value ($v(s)$)', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)

# 添加文本说明
plt.text(6, 18, f'Storage Saved!\nOriginal: {num_states} values\nApprox: 2 params (a, b)',
         fontsize=12, bbox=dict(facecolor='yellow', alpha=0.5))

plt.show()

# --- 4. 打印对比结果 ---
print(f"原始数据量: {num_states} 个浮点数")
print(f"近似后参数量: 2 个 (斜率 a={a:.2f}, 截距 b={b:.2f})")
print(f"压缩比: {num_states / 2} 倍")