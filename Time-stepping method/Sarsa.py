import numpy as np
import random

class PathFindingEnv:
    def __init__(self, grid_size=(5, 5)):
        """
        初始化环境
        :param grid_size: 网格大小 (行, 列)
        """
        self.rows, self.cols = grid_size
        # 假设起点是左上角 (0,0)，终点是右下角 (4,4)
        # 假设中间有个障碍物 (2,2) 作为 forbidden state
        self.start_state = (0, 0)
        self.target_state = (self.rows - 1, self.cols - 1)
        self.forbidden_states = [(2, 2)]

        # 动作定义：上、下、左、右
        self.actions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # 设置参数 (来自图片)
        self.alpha = 0.1      # 学习率
        self.epsilon = 0.1    # 探索率
        self.gamma = 0.9      # 折扣因子 (虽然图片没提，但通常默认为0.9或1，这里设为0.9)

        # 初始化 Q 表 (状态-动作价值)
        self.q_table = np.zeros((self.rows, self.cols, len(self.actions)))

    def get_reward(self, state):
        """
        根据图片中的规则计算奖励
        """
        if state == self.target_state:
            return 0  # r_target = 0
        elif state in self.forbidden_states:
            return -10 # r_forbidden = -10
        # 检查是否越界 (Boundary)
        elif (state[0] < 0 or state[0] >= self.rows or
              state[1] < 0 or state[1] >= self.cols):
            return -10 # r_boundary = -10
        else:
            return -1  # r_other = -1

    def step(self, state, action_idx):
        """
        执行动作，返回下一个状态和奖励
        """
        move = self.actions[action_idx]
        next_state = (state[0] + move[0], state[1] + move[1])

        # 获取奖励
        reward = self.get_reward(next_state)

        # 如果越界，实际上停留在原地或者视为撞墙，这里简单处理为撞墙惩罚
        is_done = False
        if reward == -10 and (next_state[0] < 0 or next_state[0] >= self.rows or next_state[1] < 0 or next_state[1] >= self.cols):
             # 撞墙逻辑：如果不允许穿墙，通常回退到原状态，或者保持惩罚
             # 这里为了演示简单，假设撞墙后位置不变，但受到惩罚
             next_state = state
             is_done = False # 撞墙不结束，只是受罚
        elif state == self.target_state or next_state == self.target_state:
            is_done = True

        return next_state, reward, is_done

    def choose_action(self, state):
        """
        Epsilon-Greedy 策略选择动作
        """
        if random.uniform(0, 1) < self.epsilon:
            # 探索：随机选一个动作
            return random.randint(0, len(self.actions) - 1)
        else:
            # 利用：选 Q 值最大的动作
            return np.argmax(self.q_table[state[0], state[1]])

# --- 模拟运行 ---
env = PathFindingEnv()

print("=== 任务参数检查 ===")
print(f"起点: {env.start_state}")
print(f"终点: {env.target_state}")
print(f"学习率 alpha: {env.alpha}")
print(f"探索率 epsilon: {env.epsilon}")

print("\n=== 奖励规则验证 ===")
print(f"普通格子奖励: {env.get_reward((1,1))}")  # 应为 -1
print(f"终点奖励: {env.get_reward(env.target_state)}") # 应为 0
print(f"障碍物奖励: {env.get_reward((2,2))}") # 应为 -10
print(f"越界奖励(模拟): {env.get_reward((-1,0))}") # 应为 -10

print("\n=== 开始一次简单的 Episode (回合) ===")
current_state = env.start_state
path = [current_state]
total_reward = 0

# 限制最大步数防止死循环
for _ in range(20):
    action = env.choose_action(current_state)
    next_state, reward, done = env.step(current_state, action)

    print(f"状态 {current_state} -> 动作 {['上','下','左','右'][action]} -> 新状态 {next_state}, 奖励: {reward}")

    total_reward += reward
    path.append(next_state)
    current_state = next_state

    if done:
        print("到达终点！回合结束。")
        break

print(f"\n最终路径: {path}")
print(f"总奖励: {total_reward}")