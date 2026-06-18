import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# ==========================================
# 1. 定义特征提取函数 (Feature Extraction)
# ==========================================

def get_quadratic_features(x, y):
    """
    对应图片中的第一个公式：
    phi(s) = [1, x, y, x^2, y^2, xy]
    维度: R^6
    """
    return np.array([1, x, y, x**2, y**2, x*y])

def get_cubic_features(x, y):
    """
    对应图片中的第二个公式（部分展示）：
    phi(s) = [1, x, y, x^2, y^2, xy, x^3, y^3, x^2y, xy^2]
    维度: R^10
    """
    return np.array([1, x, y, x**2, y**2, x*y, x**3, y**3, (x**2)*y, x*(y**2)])

# ==========================================
# 2. 可视化演示
# ==========================================

# 创建一个 5x5 的网格坐标 (模拟 Grid-world)
grid_size = 5
x_coords = np.arange(1, grid_size + 1)
y_coords = np.arange(1, grid_size + 1)
X, Y = np.meshgrid(x_coords, y_coords)

# 假设我们随机初始化了一些权重 w (实际训练中是通过算法学出来的)
# 这里只是为了演示曲面的形状
np.random.seed(42)
w_quad = np.random.randn(6) # 6个参数对应二次曲面
w_cubic = np.random.randn(10) # 10个参数对应三次曲面

# 计算每个点的预测值 v_hat
Z_quad = np.zeros_like(X)
Z_cubic = np.zeros_like(X)

for i in range(grid_size):
    for j in range(grid_size):
        x_val = X[i, j]
        y_val = Y[i, j]

        # 计算二次曲面的值: v = phi(s)^T * w
        feat_q = get_quadratic_features(x_val, y_val)
        Z_quad[i, j] = np.dot(feat_q, w_quad)

        # 计算三次曲面的值
        feat_c = get_cubic_features(x_val, y_val)
        Z_cubic[i, j] = np.dot(feat_c, w_cubic)

# 绘图
fig = plt.figure(figsize=(14, 6))

# 图1：二次曲面 (Quadratic Surface)
ax1 = fig.add_subplot(121, projection='3d')
ax1.plot_surface(X, Y, Z_quad, cmap='viridis', alpha=0.8)
ax1.set_title("Quadratic Surface ($R^6$)\nIncludes $x^2, y^2, xy$", fontsize=12)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('Value v(s)')

# 图2：三次曲面 (Cubic Surface)
ax2 = fig.add_subplot(122, projection='3d')
ax2.plot_surface(X, Y, Z_cubic, cmap='plasma', alpha=0.8)
ax2.set_title("Cubic Surface ($R^{10}$)\nIncludes $x^3, x^2y...$", fontsize=12)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('Value v(s)')

plt.tight_layout()
plt.show()