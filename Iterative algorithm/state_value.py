# ============================================================
# 价值迭代 (Value Iteration) — 3×3 网格世界
# 
# Q(s,a)  = R(s,a) + γ·V(s')
# V(s)    = maxₐ Q(s,a)
# ============================================================

import random

# ----- 1. 环境定义 -----
states = [(1,1),(1,2),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3)] # 九宫格世界

state_types = {(1,1):'s1',(1,2):'s2',(1,3):'s3',
               (2,1):'s4',(2,2):'s5',(2,3):'s6',
               (3,1):'s7',(3,2):'s8',(3,3):'s9'}

actions = {'a1':(0,-1), 'a2':(0,1), 'a3':(-1,0), 'a4':(1,0), 'a5':(0,0)} # 动作

discount = 0.9 # 折扣因子

def next_state(state, action): # 输入当前状态和动作，输出下一个状态
    x, y = state
    dx, dy = actions[action]
    return (x+dx, y+dy)

def reward(state, action): # 设定奖励区，以及惩罚区，出界惩罚
    x, y = next_state(state, action)
    if x==3 and y==3: return 1 # 目标状态奖励
    if x==2 and y==3: return -3 # 障碍物状态奖励
    if x<1 or y<1 or x>3 or y>3: return -1 # 出界状态奖励
    return 0 # 其他状态奖励

def random_max_key(d): # 输入q表，输出最大的statevalue对应的action（优化策略）
    max_val = max(d.values())
    max_keys = [k for k, v in d.items() if v == max_val]
    return random.choice(max_keys)

# ----- 2. 初始化 -----
# Q 表：存储动作价值 Q(s,a)，初始为 0
Q = {}
for state in states:
    for action in actions:
        Q[(state, action)] = 0.0

# V 表：状态价值 V(s)，初始为 0
V = {}
for state in states:
    V[state] = 0.0

# 策略表：存储每个状态的最佳动作
policy = {}

# ----- 3. 价值迭代 -----
for _ in range(100):
    # 每一轮先根据当前的 V 更新所有 Q 值
    for state in states:
        for action in actions:
            nxt = next_state(state, action)
            # 处理越界：将越界状态映射回自身（也可以保留，按你的奖励逻辑已经通过 reward 给了 -1）
            # 但计算未来价值时，越界后下一个状态实际不存在，这里强制留在原地
            if nxt not in states:
                nxt = state
            # 核心公式：Q(s,a) = R(s,a) + γ·V(s')
            Q[(state, action)] = reward(state, action) + discount * V[nxt]
    
    # 更新 V(s) 和策略
    for state in states:
        # 创建一个字典，键为动作，值为当前状态下该动作的 Q 值
        q_for_actions = {a: Q[(state, a)] for a in actions}
        # 选择当前状态下 Q 值最大的动作作为最佳动作（如果有多个，随机选择一个）
        best_action = random_max_key(q_for_actions)
        # 更新策略表：将当前状态的最佳动作记录下来
        policy[state] = best_action
        # 更新state_value
        V[state] = Q[(state, best_action)]

# ----- 4. 输出结果 -----
action_arrow = {'a1': '←', 'a2': '→', 'a3': '↑', 'a4': '↓', 'a5': '·'}

print("\n=== 最终状态价值 V(s) ===")
# 循环打印每个状态的最佳V值
for x in range(1, 4):
    row = "" # 重置行字符串
    for y in range(1, 4):
        row += f"({x},{y}): {V[(x,y)]:6.4f}  "
    print(row)

print("\n=== 最优策略 ===")
# 循环打印每个状态的最佳动作
for x in range(1, 4):
    row = "" # 重置行字符串
    for y in range(1, 4):
        a = policy[(x, y)]
        row += f"({x},{y}): {action_arrow[a]}   "
    print(row)