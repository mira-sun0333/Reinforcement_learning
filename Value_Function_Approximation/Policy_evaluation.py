import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. 环境定义 (Environment Setup)
# ==========================================
GRID_SIZE = 5
GAMMA = 0.9

# 定义特殊格子的坐标 (行, 列)，索引从 0 开始
# 橙色区域 (Forbidden/Boundary): 奖励 -1
forbidden_zones = [(1, 1), (1, 2), (2, 2), (3, 1), (3, 3), (4, 1)]
# 蓝色区域 (Target): 奖励 +1
target_zone = (3, 2)

def get_reward(state):
    """根据当前状态返回即时奖励"""
    r, c = state
    # 检查是否在禁区
    if (r, c) in forbidden_zones:
        return -1
    # 检查是否是目标
    if (r, c) == target_zone:
        return 1
    # 普通格子
    return 0

def is_terminal(state):
    """判断是否结束（这里假设只有到达目标才结束，或者我们可以设定步数限制）"""
    return state == target_zone

# ==========================================
# 2. 策略执行与价值评估 (Policy Evaluation)
# ==========================================
# 策略: pi(a|s) = 0.2 (完全随机游走)
actions = [(-1, 0), (1, 0), (0, -1), (0, 1)] # 上, 下, 左, 右

num_episodes = 50000  # 模拟次数
value_table = np.zeros((GRID_SIZE, GRID_SIZE))
visit_counts = np.zeros((GRID_SIZE, GRID_SIZE))

print("开始模拟随机游走策略...")

for _ in range(num_episodes):
    # 随机选择一个起始点 (除了目标点)
    while True:
        r = np.random.randint(0, GRID_SIZE)
        c = np.random.randint(0, GRID_SIZE)
        if (r, c) != target_zone:
            break

    current_state = (r, c)
    episode_history = []
    G = 0  # 当前回合的累积回报

    # 生成一个回合 (Episode)
    while not is_terminal(current_state):
        episode_history.append(current_state)

        # 随机选择动作 (概率均为 0.25，符合题意)
        action = actions[np.random.choice(4)]
        next_r = max(0, min(GRID_SIZE - 1, current_state[0] + action[0]))
        next_c = max(0, min(GRID_SIZE - 1, current_state[1] + action[1]))
        next_state = (next_r, next_c)

        # 获取奖励
        reward = get_reward(next_state)

        # 简单的蒙特卡洛更新 (First-visit MC 简化版)
        # 注意：为了演示方便，这里我们反向计算回报并累加
        # 实际 RL 中通常存储 (s, r) 序列后回溯
        pass # 逻辑在下面处理

        current_state = next_state

    # --- 回溯计算回报并更新价值表 ---
    # 将目标点的奖励加入历史末尾
    episode_history.append(target_zone)

    G = 0
    # 从后往前遍历，计算每个状态的 Return (G_t)
    for t in range(len(episode_history) - 2, -1, -1):
        state = episode_history[t]
        next_s = episode_history[t+1]
        r_t = get_reward(next_s) # 这里的奖励是基于进入下一个状态获得的

        G = r_t + GAMMA * G

        value_table[state[0], state[1]] += G
        visit_counts[state[0], state[1]] += 1

# 计算平均值
# 避免除以 0
safe_counts = np.where(visit_counts > 0, visit_counts, 1)
avg_value_table = value_table / safe_counts

# ==========================================
# 3. 结果可视化 (Visualization)
# ==========================================
plt.figure(figsize=(8, 6))
plt.imshow(avg_value_table, cmap='RdYlGn', interpolation='nearest')
plt.colorbar(label='State Value v(s)')
plt.title('Estimated State Values under Random Policy\n(Less than 25 params needed?)')

# 在格子上标注数值
for i in range(GRID_SIZE):
    for j in range(GRID_SIZE):
        text_color = 'white' if abs(avg_value_table[i, j]) > 0.3 else 'black'
        plt.text(j, i, f'{avg_value_table[i, j]:.2f}',
                 ha='center', va='center', color=text_color, fontsize=10)

# 标记特殊区域颜色
for (r, c) in forbidden_zones:
    plt.gca().add_patch(plt.Rectangle((c-0.5, r-0.5), 1, 1, fill=False, edgecolor='orange', lw=3))
(r, c) = target_zone
plt.gca().add_patch(plt.Rectangle((c-0.5, r-0.5), 1, 1, fill=False, edgecolor='blue', lw=3))

plt.xticks(range(GRID_SIZE))
plt.yticks(range(GRID_SIZE))
plt.grid(True)
plt.show()

print("\n价值表概览:")
print(np.round(avg_value_table, 2))