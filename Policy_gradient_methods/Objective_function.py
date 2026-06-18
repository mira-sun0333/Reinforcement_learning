import numpy as np

def simulate_episode(theta, gamma=0.9):
    """
    模拟一次完整的交互过程 (Episode)
    对应公式中的内部求和部分: Sum(gamma^t * R_t)
    """
    # 假设 theta 控制向右走的概率
    # theta = 0.8 表示 80% 概率向右，20% 概率向左
    prob_right = theta
    position = 0
    total_discounted_reward = 0
    t = 0

    print(f"--- 开始新回合 (Theta={theta}) ---")

    while True:
        # 1. 动作选择 (基于 theta)
        action = "Right" if np.random.rand() < prob_right else "Left"

        # 2. 环境反馈 (计算即时奖励 R_{t+1})
        reward = 0
        done = False

        if action == "Right":
            position += 1
            if position == 3:  # 到达宝藏
                reward = 10
                done = True
            else:
                reward = -1  # 走路消耗体力
        else:
            position -= 1
            if position == -3: # 掉进陷阱
                reward = -10
                done = True
            else:
                reward = -1

        # 3. 计算折扣奖励 (gamma^t * R)
        discounted_r = (gamma ** t) * reward
        total_discounted_reward += discounted_r

        print(f"Step {t}: Action={action}, Reward={reward}, Discounted={discounted_r:.2f}")

        t += 1
        if done:
            break

    return total_discounted_reward

# ==========================================
# 主程序：计算 J(theta)
# ==========================================

# 设定参数
theta = 0.8      # 策略参数：倾向于向右走
gamma = 0.9      # 折扣因子：未来的奖励打9折
num_episodes = 5 # 模拟次数 (用于计算期望 E)

returns = []

print(f"模拟 {num_episodes} 次以估算期望值 E[...]")

for i in range(num_episodes):
    episode_return = simulate_episode(theta, gamma)
    returns.append(episode_return)

# 计算期望 (平均值)
J_theta = np.mean(returns)

print("\n===============================")
print(f"各次回合的总回报: {returns}")
print(f"J(theta) [平均期望回报]: {J_theta:.4f}")
print("===============================")