# 第七课:Temporal-Difference Learning(时序差分学习)
## 1.Motivating examples(激励性例子)
### ![alt text](../Image/image-124.png),![alt text](../Image/image-125.png),![alt text](../Image/image-126.png)
### 用policy估计所需要的state value:TD 算法->![alt text](../Image/image-127.png),![alt text](../Image/image-128.png)
### TD target:![alt text](../Image/image-129.png)
### TD error:![alt text](../Image/image-130.png)
>innovation->新的信息
## 2.TD learning of state value(状态价值的TD学习)
### TD 算法的基本性质:![alt text](../Image/image-131.png)
### Bellman expectation equation(新的贝尔曼公式):![alt text](../Image/image-132.png),![alt text](../Image/image-133.png),![alt text](../Image/image-134.png),![alt text](../Image/image-135.png)
### TD/Sarsa learning和 MC learning的对比:![alt text](../Image/image-136.png),![alt text](../Image/image-137.png)
## 3.TD learning of action values:Sarsa(动作价值的TD学习:Sarsa)
### ![alt text](../Image/image-138.png),![alt text](../Image/image-139.png)
### Sarsa对应的Pseudocode(伪代码):![alt text](../Image/image-140.png)
### ![alt text](../Image/image-141.png),例子:![alt text](../Image/image-142.png)
## 4.TD learning of action values:Expected Sarsa(期望Sarsa)
### 算法以及与Sarsa的对比:![alt text](../Image/image-143.png)
### 贝尔曼公式:![alt text](../Image/image-144.png),![alt text](../Image/image-145.png)
## 5.TD learning of action values:n-step Sarsa(n步Sarsa)->Sarsa的一个变形
### ![alt text](../Image/image-146.png),![alt text](../Image/image-147.png),![alt text](../Image/image-148.png)
>Sarsa是来估计一个给定的策略它的action value,可以把它和policy imporvement结合起来,然后在policy evaluation和policy imporvement之间相互的迭代,最终得到一个最优的策略
## 6.TD learning of optimal action values:Q-learning(Q学习)
### Q-learning的算法:![alt text](../Image/image-149.png),Q-learning就是求解一个最优的贝尔曼公式![alt text](../Image/image-150.png)
>最优的Q值对应最优的策略
### off-policy和on-policy(异策略和同策略):![alt text](../Image/image-151.png)
>behavior-policy->行为策略,on-policy->同策略
>off-policy->异策略,target-policy->目标策略
>off-policy策略是用一个策略来估计另一个策略的action value,而on-policy策略是用一个策略来估计它的action value
### ![alt text](../Image/image-152.png)
### 问题:![alt text](../Image/image-153.png)
### 判断Sarsa是off-policy还是on-policy:![alt text](../Image/image-154.png)
>如果Sarsa是off-policy,那么它就可以用一个策略来估计另一个策略的action value,如果Sarsa是on-policy,那么它就可以用一个策略来估计它的action value
### 判断基于蒙特卡洛学习的策略是否是on-policy:![alt text](../Image/image-155.png)
>如果基于蒙特卡洛学习的策略是off-policy,那么它就可以用一个策略来估计另一个策略的action value,如果基于蒙特卡洛学习的策略是on-policy,那么它就可以用一个策略来估计它的action value
### 判断Q-learning是否是off-policy:![alt text](../Image/image-156.png)
>如果Q-learning是off-policy,那么它就可以用一个策略来估计另一个策略的action value,如果Q-learning是on-policy,那么它就可以用一个策略来估计它的action value
### Q-learning的Pseudocode(伪代码):![alt text](../Image/image-157.png),![alt text](../Image/image-158.png)
## 7. A unified point of view(统一的视角)
## 总结:![alt text](../Image/image-159.png),![alt text](../Image/image-160.png)
## 8.Summary(摘要)
