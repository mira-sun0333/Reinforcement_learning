import matplotlib.pyplot as plt
import numpy as np

# --- 1. 定义环境参数 (基于图片描述) ---
GRID_SIZE = 5
START_STATE = (0, 0)       # 假设起点在左上角
TARGET_STATE = (4, 4)      # 假设终点在右下角
FORBIDDEN_STATES = [(2, 2), (3, 2)] # 假设中间有两个禁区

# 奖励设置
R_TARGET = 1
R_PUNISHMENT = -1  # 对应 boundary 和 forbidden
R_NORMAL = 0       # 普通格子的奖励（题目未明示，通常设为0）

# 算法参数
GAMMA = 0.9
ALPHA = 0.1

# --- 2. 初始化奖励矩阵 ---
rewards = np.full((GRID_SIZE, GRID_SIZE), R_NORMAL)

# 填充特殊状态的奖励
rewards[TARGET_STATE] = R_TARGET
for state in FORBIDDEN_STATES:
    rewards[state] = R_PUNISHMENT

# --- 3. 可视化环境 ---
fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(0, GRID_SIZE)
ax.set_ylim(0, GRID_SIZE)
ax.set_aspect('equal')
ax.set_title(f"RL Environment\nGamma={GAMMA}, Alpha={ALPHA}", fontsize=14)

# 绘制网格线
for i in range(GRID_SIZE + 1):
    ax.axhline(i, color='black', lw=1)
    ax.axvline(i, color='black', lw=1)

# 绘制每个格子的内容和颜色
for r in range(GRID_SIZE):
    for c in range(GRID_SIZE):
        pos = (r, c)
        reward_val = rewards[r, c]

        # 确定背景颜色
        if pos == START_STATE:
            color = '#AED6F1'  # 浅蓝：起点
            label = "Start"
        elif pos == TARGET_STATE:
            color = '#82E0AA'  # 浅绿：目标
            label = f"Target\n(R={reward_val})"
        elif pos in FORBIDDEN_STATES:
            color = '#F1948A'  # 浅红：禁区
            label = f"Forbidden\n(R={reward_val})"
        else:
            color = 'white'
            label = ""

        # 绘制矩形块
        rect = plt.Rectangle([c, GRID_SIZE - 1 - r], 1, 1, facecolor=color, edgecolor='gray')
        ax.add_patch(rect)

        # 添加文字标注
        ax.text(c + 0.5, GRID_SIZE - 1 - r + 0.5, label,
                ha='center', va='center', fontsize=9, fontweight='bold')

# 隐藏坐标轴刻度
ax.set_xticks([])
ax.set_yticks([])

plt.show()

print("环境参数配置完成：")
print(f"- 目标奖励: {R_TARGET}")
print(f"- 惩罚奖励: {R_PUNISHMENT}")
print(f"- 折扣因子: {GAMMA}")
print(f"- 学习率: {ALPHA}")