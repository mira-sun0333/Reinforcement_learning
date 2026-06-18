import numpy as np
import matplotlib.pyplot as plt

# --- 1. 设置参数 (Setup) ---
# 正方形边长
side_length = 20 # 定义正方形的边长为 20 个单位
# 采样数量
num_samples = 100 # 定义我们要从正方形中随机抽取 100 个点

# 计算正方形的边界
# 中心在原点(0,0)，边长20，所以范围是 -10 到 +10
lower_bound = -side_length / 2 # 定义正方形的左边界为 -10
# 定义正方形的右边界为 +10
upper_bound = side_length / 2 # 定义正方形的上边界为 +10
# 定义正方形的下边界为 -10

# 这是一个 f-string （格式化字符串），将变量的值嵌入到字符串中输出，方便我们确认参数设置是否正确
print(f"设置参数: 边长={side_length}, 范围=[{lower_bound}, {upper_bound}], 样本数={num_samples}")

# --- 2. 生成数据 (Sampling) ---
# 从均匀分布 U(-10, 10) 中生成 100 个二维点
# np.random.uniform(low, high, size=(num_samples, 2)) 生成 num_samples 个二维点，每个点的坐标在 [lower_bound, upper_bound] 区间内
samples = np.random.uniform(lower_bound, upper_bound, size=(num_samples, 2)) # 从均匀分布中生成随机数，每个数的坐标在 [lower_bound, upper_bound] 区间内

# --- 3. 验证理论均值 (Theoretical Mean) ---
# 理论上，均匀分布 U(a, b) 的均值是 (a+b)/2
theoretical_mean_x = (lower_bound + upper_bound) / 2
theoretical_mean_y = (lower_bound + upper_bound) / 2
print(f"理论真值均值 E[X]: ({theoretical_mean_x}, {theoretical_mean_y})")

# --- 4. 计算样本均值 (Sample Mean Estimation) ---
# 计算这100个点的平均值
sample_mean = np.mean(samples, axis=0)
print(f"基于100个样本的估计均值: ({sample_mean[0]:.4f}, {sample_mean[1]:.4f})")

# --- 5. 可视化 (Visualization) ---
plt.figure(figsize=(8, 8))

# 绘制正方形边界
square = plt.Rectangle((lower_bound, lower_bound), side_length, side_length,
                       fill=False, edgecolor='blue', linewidth=2, label='Distribution Area')
plt.gca().add_patch(square)

# 绘制生成的随机点
plt.scatter(samples[:, 0], samples[:, 1], c='red', alpha=0.6, label='Samples ($x_i$)')

# 绘制理论均值 (原点)
plt.plot(0, 0, 'b*', markersize=15, label='True Mean (0,0)')

# 绘制样本均值
plt.plot(sample_mean[0], sample_mean[1], 'g+', markersize=15, markeredgewidth=3, label=f'Estimated Mean')

# 添加标签和图例
plt.title('Illustrative Example: Uniform Distribution on Square')
plt.xlabel('X coordinate')
plt.ylabel('Y coordinate')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.axis('equal') # 保证正方形看起来是正方形
plt.show()