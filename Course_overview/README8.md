# 第八课:Value function approximation(值函数近似)
>在现实世界（如围棋、自动驾驶、机器人控制）中，状态空间往往是巨大的甚至是连续的。你无法为每一个可能的像素组合或传感器读数都建一个表格条目。这时候就需要 值函数近似（Value Function Approximation, VFA）
## 1Motivating examples:curve fitting(曲线拟合)
### 例子![alt text](../Image/image-161.png),![alt text](../Image/image-162.png),![alt text](../Image/image-163.png)
>可以参考代码->Table_optimization.py
### 二阶曲线->![alt text](../Image/image-164.png)
>可以参考代码->Quadratic_function.py
### ![alt text](../Image/image-165.png)
### 简单总结:![alt text](../Image/image-166.png)
## 2.Algorithm for state value estimation(状态价值估计算法)
### 目标函数:![alt text](../Image/image-167.png)
### first:![alt text](../Image/image-168.png)
>uniform distribution:均匀分布
### second:![alt text](../Image/image-169.png),![alt text](../Image/image-170.png)
>stationary distribution:稳态分布
### 例子:![alt text](../Image/image-171.png),![alt text](../Image/image-172.png)
>可以参考代码->Stationary_distribution.py
## 优化的算法:![alt text](../Image/image-173.png),![alt text](../Image/image-174.png),![alt text](../Image/image-175.png)
>梯度方法
### ![alt text](../Image/image-176.png)
>不知道V派(St)怎么办,往下看(可以用其他的量来代替)
### 用蒙特卡洛的方法来代替->![alt text](../Image/image-177.png)
### TD来代替->![alt text](../Image/image-178.png)
### TD伪代码:![alt text](../Image/image-179.png)和![alt text](../Image/image-180.png)
### Function approximation其他学习->![alt text](../Image/image-181.png)
### TD-linner->![alt text](../Image/image-182.png)
### 优劣势:![alt text](../Image/image-183.png)
### 为什么tabular的情况是value function approximation的一个特殊情况
### 解释:![alt text](../Image/image-184.png)
>feature vector:功能矢量
### ![alt text](../Image/image-185.png)
### 例子:![alt text](../Image/image-186.png),![alt text](../Image/image-187.png),![alt text](../Image/image-188.png)
>可以参考代码->Policy_evaluation.py
### 例子:![alt text](../Image/image-189.png),![alt text](../Image/image-190.png)
>可以参考代码->Linear_value_function.py
### 例子:利用上一个例子的更高阶数来求解:![alt text](../Image/image-191.png)
>可以参考代码->Linner_pro.py
### 三阶:![alt text](../Image/image-192.png)
>也是一样的做法
### 总结:![alt text](../Image/image-193.png),![alt text](../Image/image-194.png),![alt text](../Image/image-195.png),![alt text](../Image/image-196.png)
>projected:预计的
## 3.Sarsa with function approximation(状态价值的Sarsa)
### 算法介绍:![alt text](../Image/image-197.png)
### 伪代码:![alt text](../Image/image-198.png)
### 例子:![alt text](../Image/image-199.png)
>可以参考代码->Sarsa_function.py
## 4.Q-learning with function approximation(状态价值的Q-learning)
### 算法介绍:![alt text](../Image/image-200.png)
### 伪代码:![alt text](../Image/image-201.png)
>parameter:参数
## 5.Deep Q-learning(深度Q-learning)
### 算法介绍:Q-learning:![alt text](../Image/image-202.png) deep Q-learning:![alt text](../Image/image-203.png)
### 计算梯度:![alt text](../Image/image-204.png)
### 做法过程:![alt text](../Image/image-205.png)
>network:网络
### Deep Q-learning的基本思想:![alt text](../Image/image-206.png)
### 详细介绍:![alt text](../Image/image-207.png)
### Experience replay:经验回放
### 经验回放是什么,为什么要使用经验回放,请看如下解释:
### ![alt text](../Image/image-208.png),![alt text](../Image/image-209.png),
>experience sample:体验样本
>uniform distribution:均匀分布
>objective function:目标函数
>a single random variable:一个随机函数
### revisit the tabular case:重复查看表格案例
### ![alt text](../Image/image-210.png)
### Deep Q-learning的pseudocode:伪代码->![alt text](../Image/image-211.png)
### 例子:![alt text](../Image/image-212.png)
>可以参考代码:behavior_policy.py
## 6.Summary(摘要)
