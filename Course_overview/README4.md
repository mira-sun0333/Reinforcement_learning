# 第四课:Value lteration and Policy literation Algorithms
>Value Iteration（价值迭代）和 Policy Iteration（策略迭代）
## Path1:Value iteration algorithm->价值迭代算法
### 价值迭代算法得数学分解过程:![alt text](../Image/image-68.png)
### Policy update详细过程:![alt text](../Image/image-69.png)
### Value uodate详细过程:![alt text](../Image/image-70.png)
### Procedure summary:![流程算法总结](../Image/image-71.png)
## Example:![alt text](../Image/image-72.png),![alt text](../Image/image-73.png),带入新的值得到新得q-table->![alt text](../Image/image-74.png)

##  Policy iteration algorithm->策略迭代算法
### 策略迭代算法图(分为两步,1->算法初始化,2->策略评估,3->策略改进)->![alt text](../Image/image-75.png),![alt text](../Image/image-76.png)
## 核心问题1:在策略评估步骤中，如何通过求解贝尔曼方程得到状态价值V派k?
## ![alt text](../Image/image-77.png)
>解析解(Closed-form- solution)
>迭代解(iterative solution)
## 核心问题2:在策略改进这一步,为什么新生成的策略πk+1一定优于（或至少等于）当前的旧策略πk？
## ![alt text](../Image/image-78.png)
## 核心问题3:为什么这样一个迭代算法能够最后找到一个最优得策略
## ![alt text](../Image/image-79.png)
## 核心问题4:policy iteration和value iteration之间有什么样的关系
## ![alt text](../Image/image-80.png)
## 如何实现policy iteration算法
### ![alt text](../Image/image-81.png)
>Matrix-vector form矩阵-向量形式
>Elementwise form元素-向量形式
### ![alt text](../Image/image-82.png)
>Policy improvement->策略改进
>Policy Evaluation->策略评估
## 策略迭代算法的完整伪代码,这是强化学习中求解马尔可夫决策过程(MDP)最优策略的经典方法
### ![alt text](../Image/image-83.png)

## Truncated policy iteration algorithm->截断策略迭代算法
### 迭代:![alt text](../Image/image-84.png)
### 核心:![alt text](../Image/image-85.png)
### 原理:![alt text](../Image/image-86.png)
### ![alt text](../Image/image-87.png)
