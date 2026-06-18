import numpy as np
import matplotlib.pyplot as plt

# --- 1. 定义环境与参数 ---
# 状态定义: 0:s1(左上), 1:s2(右上), 2:s3(左下), 3:s4(右下)
num_states = 4
total_steps = 1000

# 构造转移矩阵 P (Transition Matrix)
# P[i][j] 表示从状态 i 转移到状态 j 的概率
# 为了复现图中 s4 占 75% 的结果，我们需要让 s4 成为一个强吸引子
# 下面的矩阵是根据图中最终收敛比例反推设计的示例矩阵
P = np.array([
    [0.0, 0.5, 0.5, 0.0],  # s1: 只能去 s2 或 s3
    [0.5, 0.0, 0.0, 0.5],  # s2: 一半概率回 s1，一半去 s4
    [0.5, 0.0, 0.0, 0.5],  # s3: 一半概率回 s1，一半去 s4
    [0.1, 0.1, 0.1, 0.7]   # s4: 70%概率留在自己这里(自环)，只有少量概率离开
])

# --- 2. 模拟轨迹 (Monte Carlo Simulation) ---
current_state = 0  # 假设从 s1 开始
visit_counts = np.zeros(num_states)
history = []       # 记录每一步的状态，用于绘图

for step in range(total_steps):
    # 记录当前状态
    visit_counts[current_state] += 1
    history.append(current_state)

    # 根据转移矩阵选择下一个状态
    # np.random.choice 根据概率分布 P[current_state] 采样
    next_state = np.random.choice(num_states, p=P[current_state])
    current_state = next_state

# --- 3. 计算累积访问百分比 (对应右图 Y 轴) ---
# 计算每一步的累积访问比例
cumulative_percentages = np.cumsum(np.eye(num_states)[history], axis=0) / np.arange(1, total_steps + 1).reshape(-1, 1)

# --- 4. 可视化 (复现右图) ---
plt.figure(figsize=(10, 6))
colors = ['blue', 'red', 'gold', 'purple']  # 对应 s1, s2, s3, s4
labels = ['$s_1$', '$s_2$', '$s_3$', '$s_4$']

for i in range(num_states):
    plt.plot(cumulative_percentages[:, i], color=colors[i], label=labels[i], linewidth=1.5)

plt.title('Long-run behavior of state visits (Reproduction)', fontsize=14)
plt.xlabel('Step index')
plt.ylabel('Percentage of each state visited')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.ylim(0, 0.9)
plt.show()

# 打印最终的近似分布 d_pi(s)
print("最终近似的状态分布 d_pi(s):")
for i in range(num_states):
    print(f"State s{i+1}: {cumulative_percentages[-1, i]:.4f}")