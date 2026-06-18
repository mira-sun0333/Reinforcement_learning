import random

# 行数和列数必须是整数
rows = 5
cols = 5
discount = 0.9 # 折扣因子
GOAL = (4,3) # 目标状态
TRAP = [(2,2), (2,3), (3,3), (4,2), (4,4), (5,2)] # 障碍物状态

states = [(x, y) for x in range(1, rows+1) for y in range(1, cols+1)] # 九宫格世界

actions = {'a1': (-1,0), 'a2': (0, 1), 'a3': (1,0), 'a4': (0,-1), 'a5': (0,0)}

def next_state(state, action): # 输入当前状态和动作，输出下一个状态
    x, y = state
    dx, dy = actions[action]
    nx, ny = x+dx, y+dy
    # 处理越界：将越界状态映射回自身（也可以保留，按你的奖励逻辑已经通过 reward 给了 -1）
    if nx<1 or ny<1 or nx>rows or ny>cols: return state
    # 但计算未来价值时，越界后下一个状态实际不存在，这里强制留在原地
    return (nx, ny)

def reward(state, action): # 设定奖励区，以及惩罚区，出界惩罚
    if state == GOAL: return 0 # 吸收状态无奖励
    x, y = state
    dx, dy = actions[action]
    nx, ny = x+dx, y+dy
    if (nx, ny) == GOAL: return 10 # 目标状态奖励
    if (nx, ny) in TRAP: return -10 # 障碍物状态奖励
    if nx<1 or ny<1 or nx>rows or ny>cols: return -10 # 出界状态奖励
    return 0 # 其他状态奖励

def random_max_key(d): # 输入q表，输出最大的statevalue对应的action（优化策略）
    max_val = max(d.values())
    max_keys = [k for k, v in d.items() if v == max_val]
    return random.choice(max_keys)

policy = {}
for state in states:
    policy[state] = 'a5'
    
V = {}
for state in states:
    V[state] = 0
        
for _ in range(1000):
    # ----- 1. 策略评估：用当前 policy 更新 V -----
    for _ in range(100):  # 内层迭代足够次数让 V 收敛
        for state in states:
            nxt = next_state(state, policy[state])
            V[state] = reward(state, policy[state]) + discount * V[nxt]

    # ----- 2. 策略改进：根据当前 V 选最优动作 -----
    
    for state in states:
        # 计算当前状态下所有动作的 Q 值
        q_for_state = {}
        for action in actions:
            nxt = next_state(state, action)
            q_for_state[action] = reward(state, action) + discount * V[nxt]
        # 选 Q 值最大的动作
        if state == GOAL:
            best_action = 'a5'  # 目标格固定为停留
        else:
            best_action = random_max_key(q_for_state)
        policy[state] = best_action

# ----- 4. 输出结果 -----
action_arrow = {'a1': '↑', 'a2': '→', 'a3': '↓', 'a4': '←', 'a5': '·'}

print("\n=== 最终状态价值 V(s) ===")
# 循环打印每个状态的最佳V值
for x in range(1, rows+1):
    row = "" # 重置行字符串
    for y in range(1, cols+1):
        row += f"({x},{y}): {V[(x,y)]:6.4f}  "
    print(row)

print("\n=== 最优策略 ===")
# 循环打印每个状态的最佳动作
for x in range(1, rows+1):
    row = "" # 重置行字符串
    for y in range(1, cols+1):
        a = policy[(x, y)]
        row += f"({x},{y}): {action_arrow[a]}   "
    print(row)