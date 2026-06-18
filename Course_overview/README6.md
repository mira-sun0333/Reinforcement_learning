# 第六课:Stochastic Approximation and Stochastic Gradient Descent(随机近似与随机梯度下降)
## Motivating examples(激励性的例子)
### mean estimation(均值估计)->![alt text](../Image/image-107.png)
### 了解W(k+1)与W(k)之间的关系![alt text](../Image/image-108.png)
### 求平均数的迭代式的算法->![alt text](../Image/image-109.png)
## Robbins-Monro algorithm(罗宾斯-门罗算法)
### ![alt text](../Image/image-110.png)
>定义：SA 指的是一大类用于解决求根问题（root finding）或优化问题（optimization problems）的随机迭代算法。通俗理解：当你想找一个方程的解或者函数的极值，但环境充满噪音、数据不完全确定时，你通过一次次尝试（迭代）并加入随机性来逼近答案的方法，就叫随机近似。
>RM:它可以用来分析课程开始时介绍的均值估计（mean estimation）算法
### RM的算法总结
### ![alt text](../Image/image-111.png)
## RM算法为什么会收敛
### ![alt text](../Image/image-112.png)
### 数学上的解释->![alt text](../Image/image-113.png)
>probability->概率
### 以下进行分部解释RM的数学算法
### ![alt text](../Image/image-114.png)
>1.关于函数g(w)梯度的条件:这里∇wg(w) 代表函数g关于变量w的导数（如果w是向量则是梯度）。这个不等式说明导数始终被限制在两个正数c1和c2之间。
>单调递增（Monotonically Increasing）：因为导数大于 0 (c1>0 )，这意味着函数g(w) 是一条一直向上的曲线。这保证了方程g(w)=0 的解（即我们要找的根）如果存在，那么它一定是唯一的。不会出现波浪线那样有多个交点的情况。
>梯度有界（Gradient is bounded）：导数有一个上限c2，意味着函数的增长速度不会无限快，它是"温和"增长的。这在数学分析中非常重要，用于控制误差项的增长速度。
>2.关于步长序列ak的条件:这是随机逼近算法中最著名的Robbins-Monro 步长条件。这里的ak通常代表学习率（Learning Rate）或步长
>第一部分:∑ak=∞ （级数发散）含义：步长的总和必须是无穷大,作用：这确保了算法有足够的"能量"去探索整个空间。如果步长衰减得太快（比如ak=1/k的平方），总和是有限的，算法可能在还没到达真正的解之前就停止移动了（卡在半路）。这一条保证了算法不会过早停止，能够到达目标点。
>第二部分:∑ak2<∞平方级数收敛）含义：步长的平方和必须是有限的。作用：这要求步长必须随着时间推移逐渐趋近于 0（即ak→0 ）。为什么要趋近于 0？是为了消除随机噪声的影响。如果不趋近于 0，算法会在解的附近永远震荡，无法精确收敛。这一条保证了算法最终能稳定下来。
>3.关于噪声项ηk的条件E[ηk∣Hk]=0andE[ηk2∣Hk]<∞
>零均值条件 (E[…]=0 )：这意味着噪声是无偏的。虽然我们在每一步看到的梯度可能是不准确的（带有噪声），但在统计平均意义上，它指向正确的方向。噪声不会系统性地把你带偏。
>有限方差条件 (E[…]<∞ )：这意味着噪声的能量是有限的，不会出现那种极其罕见的、数值巨大的异常值（Outliers）把算法直接"炸飞"
>converge->收敛
### RM算法的推理过程以及对于mean estimation的直接分析和后续学习的Q-learning的相关性:![alt text](../Image/image-115.png)
## Stochastic gradient descent(SGD:随机梯度下降)
### ![alt text](../Image/image-117.png)
### gradient descent(梯度下降)and batch gradient descent(批次梯度下降)->![alt text](../Image/image-116.png)
> minimize->最小化,objective function->目标函数
### 如何使用SGD的算法收敛性:
### ![alt text](../Image/image-118.png)
### SGD的收敛性结论->![alt text](../Image/image-119.png)
### 分析:核心问题:SGD的收敛是慢还是随机的->![alt text](../Image/image-120.png)
### ![alt text](../Image/image-121.png)
## BGD,MBGD,and SGD
### ![alt text](../Image/image-122.png)
## Summary
### ![alt text](../Image/image-123.png)
