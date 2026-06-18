# 第十课:Actor-Critic Methods
>Actor-Critic Methods 是强化学习中一种融合了策略优化与价值评估的算法框架，其核心思想是将决策过程拆分为两个独立但协同工作的模块：演员（Actor）负责选择动作，评论家（Critic）负责评估当前状态或动作的价值。这种架构结合了基于策略方法和基于价值方法的优点，既能处理连续动作空间，又能通过实时反馈降低训练方差、加速收敛。
## 1.Part1-最简单的Action-Critic(QAC)
>这是 Actor-Critic 家族的鼻祖。在这里，"Critic"的具体形式是 Q 函数（Action-Value Function）
### 回顾policy gradient的方法->![alt text](../Image/image-246.png),![alt text](../Image/image-247.png)
### 伪代码:![alt text](../Image/image-248.png)
### ![alt text](../Image/image-249.png)
>stochastic:随机
## 2.Part2-Adcantage Actor-Critic(A2C)
>这是对 Part 1 的重要改进，引入了 "优势函数"（Advantage Function） 的概念
### 之前推导的梯度:![alt text](../Image/image-250.png),问题:![alt text](../Image/image-251.png)
### 第一个问题回答:![alt text](../Image/image-252.png)
### 第二个问题回答:![alt text](../Image/image-253.png)
### 由问题引出目标:![alt text](../Image/image-254.png)
### 最好的baseline:![alt text](../Image/image-255.png)
### 如何把baseline引入到actor-critic算法中:![alt text](../Image/image-256.png),![alt text](../Image/image-257.png),![alt text](../Image/image-258.png)
### 伪代码:![alt text](../Image/image-259.png)
## 3.Part3-重要性采样和Off-Policy Actor-Critic
>标准的 Actor-Critic 通常是 On-Policy（同策略）的，意味着智能体必须用最新的策略去收集数据，用完就扔。这非常浪费数据。我们希望能重用旧的数据（Off-Policy）
### ![alt text](../Image/image-260.png)
### 例子:![alt text](../Image/image-261.png)
>可以参考代码:baseline.py或Monte_carlo.py
### Case1:![alt text](../Image/image-262.png)
### Case2:![alt text](../Image/image-263.png)
### Importance sampling:![alt text](../Image/image-264.png),![alt text](../Image/image-265.png)
### ![alt text](../Image/image-266.png),![alt text](../Image/image-267.png),![alt text](../Image/image-268.png)
### 伪代码:![alt text](../Image/image-269.png)
### 常见方法:![alt text](../Image/image-270.png)
### 算法:![alt text](../Image/image-271.png),伪代码:![alt text](../Image/image-272.png)
## 4.Part4-Deterministic Actor-Critic(DPG)
>Deterministic Policy Gradient (确定性策略梯度)：Actor 不再输出一个概率分布（比如向左 30%，向右 70%），而是直接输出一个确定的动作值a=μ(s),Critic 依然评估Q(s,a) ，但因为动作是确定的，梯度的计算变得非常简单且高效
### 定义:![alt text](../Image/image-273.png)
### 梯度怎么计算
### ![alt text](../Image/image-274.png),![alt text](../Image/image-275.png)
### 梯度优化:![alt text](../Image/image-276.png),![alt text](../Image/image-277.png)
### 补充说明:![alt text](../Image/image-278.png)
## 5.Part5-再见
>课程的总结或展望
