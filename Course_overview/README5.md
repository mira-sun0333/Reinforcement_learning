# 第五课:Monte Carlo Learning
>蒙特卡洛方法的学习 
>说明:policy iteration和value iteration也称为model-based reinforcement learning的方法
## Motivating example(奖励示例)
### 重要的方法和思想:![alt text](../Image/image-88.png)
### model-free(无模型的强化学习)：![alt text](../Image/image-89.png)
### 大数定理:![alt text](../Image/image-90.png)
>expectation->期望,evaluation->评估,improvement->改进
## The simplest MC-based RL algorithm(最简单的基于蒙特卡洛的强化学习算法)->MC Basic(基础蒙特卡洛方法)
### 理解evaluation和improvement![alt text](../Image/image-91.png)
### 两种方法:![alt text](../Image/image-92.png)
>episode->开始到结束的一个经历,efficiency->效率,MC Basic->基础蒙特卡洛方法
![alt text](../Image/image-93.png)
## MC Basic(基础蒙特卡洛方法)2
### 两部分:![alt text](../Image/image-95.png)
### step1:![alt text](../Image/image-96.png)
>说明:确定性策略：在每个状态下，策略总是选择同一个动作（如 s1 总是向上走）。优势：因为行为完全可预测，所以只需运行一局游戏，就能完整记录从 s1 开始的路径和最终回报，从而准确估计 qπk(s1,a)。例子：如果策略规定 s1 → 上 → s4 → 右 → s5 → 下 → s8 → 右 → s9（目标），那么这一局的回报就是确定的，可以直接用于更新价值。随机性策略：在每个状态下，策略以一定概率选择不同动作（如 s1 有 80% 概率向上，20% 概率向右）。劣势：因为行为不确定，每次运行的路径和回报都可能不同。解决方案：必须运行大量 Episode（理论上无限次），才能通过大数定律逼近真实的期望回报。例子：如果 s1 有时向上、有时向右，那么需要多次运行才能平均出"向上"这个动作的真实价值。
### step2:![alt text](../Image/image-97.png)
>比较policy vlaue哪个更好
### ![alt text](../Image/image-98.png)
>Episode length可以直观理解为目标点的半径,注意value为代表不是好的策略是错误的策略不需要使用到.
### Episode value的总结![alt text](../Image/image-99.png)
### 总结:![alt text](../Image/image-94.png)
## Use data more efficiently(更高效地使用数据)->MC Basic的一个推广
### visit进行访问->![alt text](../Image/image-100.png)
### first-visit method and every-visit method->![alt text](../Image/image-101.png)
>首次访问法和每次访问法
### ![alt text](../Image/image-102.png)
>first-visit method->这就是标准的"求平均数"逻辑。比如你想算 s1 状态下走"上"的平均得分，你必须先把这局游戏玩 100 次，把这 100 次的分数加起来除以 100，才算出准确的价值,"先收集完所有数据再更新",缺点:效率低：你必须攒够数据才能动。如果环境很复杂，或者你需要实时反应，这种方法太慢了。而且在实际操作中，"所有幕"是一个理论概念，你不可能真的玩无限次
>every-visit method->不再傻等所有数据。每玩完一局（Episode），拿到这一局的分数（Return），就立刻用这个分数去更新一下当前的估值。虽然单局的分数可能不准（运气好分高，运气差分低），但随着玩的局数越来越多，通过不断的微调，最终估值会收敛到真实值."每玩一局就更新一次"
>exploring 表示可以确保不会漏掉state action确保不会漏掉最优的state action
>exploring->从每一个(s,a)出发
### Epsilon-greedy的一个介绍->![alt text](../Image/image-103.png)
>能够平衡exploitation和exploration(利用和探索)
### MC Exploring Starts->![alt text](../Image/image-104.png)
## MC without exploring starts(不需要"探索性初始状态"的蒙特卡洛)
### ![alt text](../Image/image-105.png)
### ![alt text](../Image/image-106.png)
>trajectory->轨迹
