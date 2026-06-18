# 创建 3x3 地图的仿真环境 并利用可视化的效果展示出来

import numpy as np # 这里用它创建数组(网格)和计算平均值.
import matplotlib.pyplot as plt # 导入matplotlib的绘图模块,用于把网格画成图片显示出来,plt时别名

# 超参数
GRID_SIZE = 3 # 定义网格边长的大小
ACTIONS = ['up', 'down', 'left', 'right', 'stay'] # 定义动作空间
TARGET_SIZE = (GRID_SIZE - 1, GRID_SIZE - 1) # 目标状态 为右下角
"""
0,0 0,1 0,2
1,0 1,1 1,2
2,0 2,1 2,2
"""
FORBIDDEN_AREAS = [(1,2),(2,0)] # 禁止进入的区域
FORBIDDEN_REWARD = -10 # 进入禁止区域的奖励(也算是惩罚,这里说奖励联系命名名称)

class GridWorld:
    def __init__(self, size=3):
        self.size = size
        self.state = (0,0) # 初始状态

    def render(self): # 可视化当前状态;渲染方法:把当前网格状态画成图片显示出来
        grid = np.zeros((self.size, self.size)) # 创建一个全零的网格
        x, y = self.state
        grid[x, y] = 1 # 将当前状态的位置标记为 1(白色),其余位置是0(黑色),这样画出来就能看到一个白点
        plt.imshow(grid, cmap='gray') # 显示网格,使用灰度图显示
        plt.title(f'State: {self.state}') # 给图片添加标题,显示当前坐标
        plt.axis('off') # 关闭坐标轴,使图片更简洁
        plt.show() # 显示图片

    # 将 ACTION 映射为 数字
    def action_to_index(self, action): # 动作名->索引:输入'up'返回0,输入'down'返回1,输入'left'返回2,输入'right'返回3,输入'stay'返回4.
        return ACTIONS.index(action)
    
    # 将 数字 映射为 ACTION
    def index_to_action(self, index):
        return ACTIONS[index]

    def reset(self): # 重置环境:将当前状态重置为初始状态
        self.state = (0,0) # x, y 坐标为 (0,0)
        return self.state
    
    def step(self, action): # 执行动作:根据当前状态和动作,更新状态并返回奖励和是否结束
        x, y = self.state # 获取当前状态的坐标x, y
        if action == 0: # 上
            x = max(x - 1, 0) # 确保不超出网格边界
        elif action == 1: # 下
            x = min(x + 1, self.size - 1)
        elif action == 2: # 左
            y = max(y - 1, 0)
        elif action == 3: # 右
            y = min(y + 1, self.size - 1)
        elif action == 4: # 停留
            pass
        self.state = (x, y)
        reward = -1 # 每一步的奖励为 -1
        done = (self.state == TARGET_SIZE) # 到达目标状态时结束
        if self.state in FORBIDDEN_AREAS: # 如果进入禁止区域
            reward += FORBIDDEN_REWARD # 给予更大的负奖励
            done = False # 不结束，允许继续探索
        return self.state, reward, done
    
    # 评估当前策略的效果
    def evaluate(self):
        grid = np.zeros((self.size, self.size)) # 创建一个全零的网格
        x, y = self.state
        grid[x, y] = 1 # 将当前状态的位置标记为 1
        plt.imshow(grid, cmap='gray') # 显示网格
        plt.title(f'Evaluation - State: {self.state}')
        plt.axis('off')
        plt.show()