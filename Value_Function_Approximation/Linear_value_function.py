import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# ==========================================
# 1. 定义特征函数 phi(s)
# ==========================================
def get_feature_vector(state_coord):
    """
    将状态 (x, y) 转换为特征向量 [1, x, y]
    对应图片中的公式: phi(s) = [1, x, y]^T
    """
    x, y = state_coord
    # 返回列向量形式，方便理解矩阵乘法，实际计算中通常用行向量
    return np.array([1, x, y])

# ==========================================
# 2. 定义近似价值函数 v_hat(s, w)
# ==========================================
def approx_value(state_coord, weights):
    """
    计算近似价值
    对应图片中的公式: v_hat = phi(s)^T * w
    """
    phi_s = get_feature_vector(state_coord)
    # 点积运算: [1, x, y] . [w1, w2, w3] = w1 + w2*x + w3*y
    value = np.dot(phi_s, weights)
    return value

# ==========================================
# 3. 模拟演示 (Visualization)
# ==========================================

# 假设我们通过 TD-Learning 算法训练后，得到了以下权重 (举例)
# w1: 基础分, w2: x方向增益, w3: y方向增益
learned_weights = np.array([-2.0, 0.5, 1.0])

# 创建一个 5x5 的网格坐标
grid_size = 5
x_coords = np.arange(grid_size)
y_coords = np.arange(grid_size)
X, Y = np.meshgrid(x_coords, y_coords)

# 计算网格上每个点的近似价值 Z
Z = np.zeros_like(X, dtype=float)
for i in range(grid_size):
    for j in range(grid_size):
        # 调用我们的近似函数
        Z[i, j] = approx_value((X[i, j], Y[i, j]), learned_weights)

# --- 绘图展示 ---
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

# 绘制由 w 定义的平面
surf = ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8, edgecolor='none')

# 标记几个具体的点来验证公式
# 例如点 (0,0): v = -2 + 0.5*0 + 1.0*0 = -2
# 例如点 (4,4): v = -2 + 0.5*4 + 1.0*4 = 6
ax.scatter([0, 4], [0, 4], [-2, 6], color='red', s=100, label='Sample States')

ax.set_title('Linear Value Function Approximation\n(v = w1 + w2*x + w3*y)', fontsize=14)
ax.set_xlabel('X Coordinate')
ax.set_ylabel('Y Coordinate')
ax.set_zlabel('Approximated Value')
ax.legend()

plt.show()

# 打印验证
print(f"权重向量 w: {learned_weights}")
print(f"状态 (0,0) 的近似价值: {approx_value((0,0), learned_weights)}")
print(f"状态 (4,4) 的近似价值: {approx_value((4,4), learned_weights)}")