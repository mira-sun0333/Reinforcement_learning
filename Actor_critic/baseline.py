import numpy as np
import matplotlib.pyplot as plt

# 1. 定义环境与真实分布 (对应图片内容)
def sample_X():
    """从 p0 分布中采样: P(+1)=0.5, P(-1)=0.5"""
    return np.random.choice([1, -1], p=[0.5, 0.5])

TRUE_EXPECTATION = 0.0

# 2. 初始化 Critic (Actor-Critic 中的评论家)
class SimpleCritic:
    def __init__(self, learning_rate=0.01):
        self.V = 0.0          # 初始估计值 (可以是任意值，比如 0)
        self.alpha = learning_rate # 学习率 alpha
        self.history = []     # 记录估计过程用于绘图

    def update(self, x_sample):
        """
        TD Update 步骤:
        这是 Actor-Critic 算法的核心更新逻辑
        """
        # 1. 计算 TD Error (δ)
        # δ = R - V(s)  (这里没有下一状态，所以直接是 x - V)
        td_error = x_sample - self.V
        
        # 2. 更新 Critic 的值函数估计
        # V <- V + α * δ
        self.V += self.alpha * td_error
        
        # 记录历史
        self.history.append(self.V)
        return td_error

# 3. 运行模拟
critic = SimpleCritic(learning_rate=0.05)
num_steps = 1000

print(f"{'Step':<6} | {'Sample (x)':<10} | {'Current V':<10} | {'TD Error':<10}")
print("-" * 45)

for t in range(num_steps):
    # Actor (或者环境) 产生一个样本
    x_t = sample_X()
    
    # Critic 根据样本更新估计
    error = critic.update(x_t)
    
    if t < 10 or t % 100 == 0:
        print(f"{t:<6} | {x_t:<10} | {critic.V:<10.4f} | {error:<10.4f}")

# 4. 可视化收敛过程
plt.figure(figsize=(10, 6))
plt.plot(critic.history, label='Critic Estimate V', color='blue')
plt.axhline(y=TRUE_EXPECTATION, color='red', linestyle='--', label='True Expectation E[X]=0')
plt.title('Actor-Critic Estimation of E[X]')
plt.xlabel('Sampling Steps')
plt.ylabel('Estimated Value')
plt.legend()
plt.grid(True)
plt.show()