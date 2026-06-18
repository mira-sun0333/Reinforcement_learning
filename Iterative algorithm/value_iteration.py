import numpy as np

# ================= 定义一个简单的网格世界环境 =================
class GridWorld:
    def __init__(self):
        self.n_states = 9  # 3x3网格
        self.n_actions = 4  # 上、下、左、右
        self.size = 3
    
    def get_reward(self, s, a):
        # 到达终点(状态8)奖励+1，其他情况奖励-0.1（鼓励尽快到达）
        if s == 8:
            return 1
        return -0.1
    
    def get_transition_probs(self, s, a):
        # 返回从状态s执行动作a后转移到各状态的概率
        probs = np.zeros(self.n_states)
        if s == 8:  # 终点状态，停留
            probs[s] = 1
            return probs
        
        row, col = s // self.size, s % self.size
        
        # 动作：0=上, 1=下, 2=左, 3=右
        if a == 0: row = max(0, row - 1)  # 上
        elif a == 1: row = min(2, row + 1)  # 下
        elif a == 2: col = max(0, col - 1)  # 左
        elif a == 3: col = min(2, col + 1)  # 右
        
        next_s = row * self.size + col
        probs[next_s] = 1
        return probs

# ================= 值迭代算法 =================
def value_iteration(env, gamma=0.9, theta=1e-6):
    V = np.zeros(env.n_states)
    policy = np.zeros(env.n_states, dtype=int)

    while True:
        delta = 0
        for s in range(env.n_states):
            v_old = V[s]
            q_values = []
            for a in range(env.n_actions):
                q_val = env.get_reward(s, a)
                next_probs = env.get_transition_probs(s, a)
                for s_next, prob in enumerate(next_probs):
                    if prob > 0:
                        q_val += gamma * prob * V[s_next]
                q_values.append(q_val)
            V[s] = max(q_values)
            delta = max(delta, abs(v_old - V[s]))
        
        if delta < theta:
            break
    
    # 提取最优策略
    for s in range(env.n_states):
        q_values = []
        for a in range(env.n_actions):
            q_val = env.get_reward(s, a)
            next_probs = env.get_transition_probs(s, a)
            for s_next, prob in enumerate(next_probs):
                if prob > 0:
                    q_val += gamma * prob * V[s_next]
            q_values.append(q_val)
        policy[s] = np.argmax(q_values)
    
    return V, policy

# ================= 运行并打印结果 =================
if __name__ == "__main__":
    env = GridWorld()
    V, policy = value_iteration(env, gamma=0.9)
    
    print("=== 最优价值函数 V* ===")
    print(V.reshape(3, 3))  # 这里改成 3x3
    
    print("\n=== 最优策略 π* ===")
    action_names = ['↑', '↓', '←', '→']
    policy_grid = np.array([action_names[a] for a in policy]).reshape(3, 3)  # 这里也改成 3x3
    print(policy_grid)