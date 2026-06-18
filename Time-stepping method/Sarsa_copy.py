import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# --- 1. 根据图片描述定义环境参数 ---
GRID_SIZE = 5  # 假设是一个 5x5 的网格（通常这类任务的默认大小）
START_POS = (0, 0)       # 左上角 (Top-Left)
TARGET_POS = (4, 4)      # 假设目标是右下角
OBSTACLES = [(2, 1), (2, 2), (2, 3)] # 假设中间有一排障碍物 (Forbidden states)

# 奖励设定 (来自图片)
R_TARGET = 0
R_FORBIDDEN = -10
R_OTHER = -1

# --- 2. 开始绘图 ---
fig, ax = plt.subplots(figsize=(6, 6))

# 设置坐标轴范围
ax.set_xlim(0, GRID_SIZE)
ax.set_ylim(0, GRID_SIZE)
ax.set_aspect('equal') # 保证格子是正方形

# 绘制网格线
for i in range(GRID_SIZE + 1):
    ax.axhline(i, color='black', lw=1)
    ax.axvline(i, color='black', lw=1)

# 绘制每个格子的状态和奖励文字
for r in range(GRID_SIZE):
    for c in range(GRID_SIZE):
        # 计算格子中心坐标用于放文字
        # 注意：matplotlib y轴向上，数组索引向下，所以要做转换 y = GRID_SIZE - 1 - r
        center_x = c + 0.5
        center_y = (GRID_SIZE - 1 - r) + 0.5

        current_pos = (r, c)
        text_color = 'black'
        bg_color = 'white'
        reward_text = f"R={R_OTHER}"

        # 判断当前格子是什么类型
        if current_pos == START_POS:
            bg_color = '#87CEEB'  # 浅蓝色代表起点
            label = "Start"
            reward_text = ""
        elif current_pos == TARGET_POS:
            bg_color = '#90EE90'  # 浅绿色代表目标
            label = "Target"
            reward_text = f"R={R_TARGET}"
        elif current_pos in OBSTACLES:
            bg_color = '#FF6347'  # 红色代表障碍/Forbidden
            label = "X"
            reward_text = f"R={R_FORBIDDEN}"
            text_color = 'white'
        else:
            label = ""
            reward_text = f"R={R_OTHER}"

        # 绘制背景色块
        rect = patches.Rectangle((c, GRID_SIZE - 1 - r), 1, 1, linewidth=1, edgecolor='black', facecolor=bg_color)
        ax.add_patch(rect)

        # 添加文字标签 (Start/Target/X)
        if label:
            ax.text(center_x, center_y + 0.15, label, ha='center', va='center', fontsize=10, fontweight='bold')

        # 添加奖励数值
        ax.text(center_x, center_y - 0.15, reward_text, ha='center', va='center', fontsize=8, color=text_color)

# 设置标题和说明
plt.title("Task Visualization based on Description", fontsize=14)
plt.text(0.5, -0.5, "Blue: Start | Green: Target | Red: Forbidden (-10)",
         transform=ax.transAxes, ha='center', fontsize=10)

# 隐藏坐标轴刻度，看起来更像地图
ax.set_xticks([])
ax.set_yticks([])

plt.show()