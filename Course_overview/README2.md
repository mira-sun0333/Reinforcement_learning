# 第二课:Bellman Equation(贝尔曼公式)
>说明:首先先分析return的重要性
# Return的重要性回顾(return最本质的定义去计算)
## ![alt text](../Image/image-16.png)
## 策略1得到的return
## ![alt text](../Image/image-17.png)
## 策略2得到的return
## ![alt text](../Image/image-18.png)
## 策略3得到的return
## ![alt text](../Image/image-19.png)
# Return(更好的计算方法)
## ![简单的计算](../Image/image-20.png)
## ![第二种计算方法](../Image/image-21.png)
>说明:从不同状态出发得到的return依赖于从其它状态出发所得到的return
## ![alt text](../Image/image-22.png)

# 介绍State Value(状态值)
## 相关知识![alt text](../Image/image-23.png)
# return和state value的区别
## 参考图片![alt text](../Image/image-24.png)
>说明:区别:Return是针对单个trajectory(轨迹)我求的return,state vlaue是针对多个trajectory我得到的return再求平均值.如果我从多个trajectory出发得到的return是不一样的,单个是一样的.
## 不同策略下的State Value
## ![alt text](../Image/image-25.png)

# Bellman equation - Derivation(贝尔曼公式的推导)
## ![推导过程](../Image/image-26.png)
### 推导过程可以参考如下解释:![alt text](../Image/image-27.png),![alt text](../Image/image-28.png),![alt text](../Image/image-29.png),![alt text](../Image/image-30.png)
>exoectation->期望
## 分析图中的两个expectation:![推导过程](../Image/image-26.png)
### 第一个expectation
### ![alt text](../Image/image-31.png),解释:![alt text](../Image/image-32.png)
>说明:Immediate Reward表示即时奖励
### 第二个expectation
### ![alt text](../Image/image-33.png) 推导过程的解释:![alt text](../Image/image-34.png)
>说明:在已知S(t+1)=s`的情况下,St=s可以去掉了,不影响未来的期望回报
### 贝尔曼公式的总表达式->![alt text](../Image/image-35.png)
### 深层解剖:![alt text](../Image/image-36.png)

# Bellman equation: Matrix-vector form(贝尔曼公式的矩阵和向量的形式)
>说明: 如果我们把所有的方程放在一起,我们就得到了一组线性方程组(set of linear equations),它可以简洁的写成矩阵-向量形式(matrix-vector form)
>方程组构建：既然每个状态s都有一个对应的方程，如果有N个状态就有N个方程.

# Bellman equation: Solve the state values(求解状态价值)
>policy evaluation->策略评估
## 学习策略评估的基础:![alt text](../Image/image-37.png)
### 为什么Vk会收敛到V派.解释:![alt text](../Image/image-38.png)
### 策略评估:![alt text](../Image/image-39.png)->![alt text](../Image/image-40.png)

# Action value->动作价值
## action value和state value的区别如下;
### ![alt text](../Image/image-41.png)
>state value->它衡量的是当你处于某个状态s时未来能拿到的平均总分
>action value->它衡量的是当你处于状态s并且强制先做了一个特定动作a之后，未来能拿到的平均总分
### ![alt text](../Image/image-42.png),![alt text](../Image/image-43.png)

# 小结
## ![alt text](../Image/image-44.png)
