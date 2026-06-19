# Simple Reinforcement Learning

一个从基础到进阶的强化学习算法实现教程，使用 Jupyter Notebook 逐步实现和讲解各类强化学习算法。

## 项目结构

### 1. 无状态问题
多臂老虎机（Multi-Armed Bandit）问题的经典解法：
- 贪婪算法 (ε-greedy)
- 递减的贪婪算法 (Decay ε-greedy)
- 上置信界算法 (UCB)
- 汤普森采样算法 (Thompson Sampling)

### 2. 马尔可夫决策过程
MDP 基础理论：
- 蒙特卡洛法
- 贝尔曼方程矩阵求解

### 3. 动态规划算法
基于模型的规划方法：
- 策略迭代算法 (Policy Iteration)
- 价值迭代算法 (Value Iteration)
- 冰湖问题 (Frozen Lake)

### 4. 时序差分算法
TD 系列经典算法：
- Sarsa 算法
- N 步 Sarsa 算法
- Q-Learning 算法

### 5. Dyna-Q 算法
结合模型学习与无模型学习的 Dyna 架构。

### 6. DQN 算法
深度 Q 网络及其改进：
- 单模型 DQN
- 双模型 DQN（平衡车 CartPole）
- 双模型 DQN（倒立摆 Pendulum）
- Double DQN
- Dueling DQN

### 7. 策略梯度算法
基于策略的强化学习方法：
- Reinforce 算法

### 8. Actor-Critic 算法
结合策略梯度和值函数的 Actor-Critic 方法。

### 10. PPO 算法
近端策略优化算法：
- PPO（平衡车 CartPole）
- PPO（倒立摆 Pendulum）

### 11. DDPG 算法
深度确定性策略梯度算法，适用于连续动作空间。

### 12. SAC 算法
软演员-评论家算法 (Soft Actor-Critic)：
- SAC（倒立摆）
- SAC（平衡车）

### 13. 模仿学习
通过专家示范进行学习：
- 模仿学习（平衡车）
- 模仿学习（倒立摆）

### 14. 离线学习
从离线数据集中进行强化学习训练。

### 15. MPC
模型预测控制 (Model Predictive Control)。

### 16. MBPO
基于模型的策略优化 (Model-Based Policy Optimization)。

### 17. 目标导向的强化学习
面向目标的强化学习算法。

### 18. 多智能体
多智能体强化学习 (Multi-Agent RL)。

### x1. Gym
OpenAI Gym 环境入门教程。

## 环境依赖

- Python 3.6+
- Jupyter Notebook
- NumPy
- PyTorch
- Gym (OpenAI Gym)

## 使用方法

```bash
git clone https://github.com/mira-sun0333/Reinforcement_learning.git
cd Reinforcement_learning
jupyter notebook
```

然后按章节顺序打开对应的 `.ipynb` 文件即可逐章学习。

## 参考

本项目代码参考了 [lansinuote/Simple_Reinforcement_Learning](https://github.com/lansinuote/Simple_Reinforcement_Learning)，感谢原作者的贡献。
