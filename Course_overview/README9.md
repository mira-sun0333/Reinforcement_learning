# 第九课:Policy Gradient Methods
## 1.Basic idea(基本思想)
### ![alt text](../Image/image-213.png)
### 介绍
### ![alt text](../Image/image-214.png),![alt text](../Image/image-215.png),![alt text](../Image/image-216.png)
>展示了它们的不同
### 概述->![alt text](../Image/image-217.png)
## 2.Metric1-Average value(平均价值/起始状态价值)
### The average value:一般值
>average:一般
### ![alt text](../Image/image-218.png),简洁写法->![alt text](../Image/image-219.png)
>probability distribution:概率分布
### ![alt text](../Image/image-220.png)
### ![alt text](../Image/image-221.png)
> state transition probability matrix:状态过度分布指标
## 3.Metric2-Average reward(平均奖励)
>immediate reward;即使奖励
### ![alt text](../Image/image-222.png),![alt text](../Image/image-223.png),![alt text](../Image/image-224.png),![alt text](../Image/image-225.png)
>generate a trajectory:生成轨迹
### policy gradient(策略梯度)的基本思路->![alt text](../Image/image-226.png)
### discounted case和undiscounted case(折扣回报和不折扣汇报)
### ![alt text](../Image/image-227.png)
### ![alt text](../Image/image-228.png)
### 练习:![alt text](../Image/image-229.png),![alt text](../Image/image-230.png)
>可以参考代码:Objective_function.py 
## 4.Gradiets of the metrics(指标梯度)
### 认识指标梯度![alt text](../Image/image-231.png)
### 了解公式:![alt text](../Image/image-232.png)
### ![alt text](../Image/image-233.png),![alt text](../Image/image-234.png),![alt text](../Image/image-235.png)
>distinguish:区分
>stationary distribution:稳态分布
### 补充说明->![alt text](../Image/image-236.png),![alt text](../Image/image-237.png)
## 5.Gradient-based algorithms and REINFORCE(基于梯度的算法与REINFORCE)
### 梯度上升算法->![alt text](../Image/image-238.png),![alt text](../Image/image-239.png)
>要用随机的梯度代替真实的梯度
### 怎么样去做采样
### ![alt text](../Image/image-240.png)
### 如何理解这个算法
### ![alt text](../Image/image-241.png),![alt text](../Image/image-242.png),![alt text](../Image/image-243.png),![alt text](../Image/image-244.png)
### 伪代码:![alt text](../Image/image-245.png)
