# 第三课:Bellman Optimality Equation(贝尔曼最优公式)
## Motivating example - how to improve policies?
>激励性的例子——如何改进策略？
>核心概念:最优状态价值和最优策略
>一个基础工具:贝尔曼最优方程(BOE),Optimal->最优
## Motivating examples->激励性例子
### ![alt text](../Image/image-45.png),![alt text](../Image/image-46.png),![alt text](../Image/image-47.png)

## Optimality policy and Bellman optimality equation
>最优策略（Optimal Policy）和贝尔曼最优方程（Bellman Optimality Equation, BOE）
### ![alt text](../Image/image-48.png)
### 贝尔曼最优公式:![alt text](../Image/image-49.png),![完整](../Image/image-50.png)->elementwise form(逐元素形式或分量形式)
### matrix-vector(矩阵-向量)->![alt text](../Image/image-51.png)
>公式解释:最优状态价值向量v等于在所有可能策略π中选择那个能让"即时奖励rπ+未来折扣价值γPπv"最大的策略所对应的值
### 例子:在给定状态价值的前提下，最优策略就是选择能最大化期望回报的动作->![alt text](../Image/image-52.png)
### 小结:![alt text](../Image/image-53.png)

## More on the Bellman Optimality equation(关于贝尔曼最优方程的更多内容)
### ![alt text](../Image/image-54.png)
### Contraction mapping theorem(压缩映射)
>Fixed point->不动点
>Contraction mapping(or contraction function)
### ![alt text](../Image/image-55.png)
### 例子:![alt text](../Image/image-56.png),![alt text](../Image/image-57.png)
### 压缩映射定理结论:![alt text](../Image/image-58.png),![alt text](../Image/image-59.png),![alt text](../Image/image-60.png)
### 派*是什么?
### 解释:![alt text](../Image/image-61.png)
>deterministic greedy->确定性的贪婪策略

## Interesting properties of optimal policies
>最优策略的有趣性质
### ![alt text](../Image/image-62.png),
### 减低ganma的值->![alt text](../Image/image-63.png),![alt text](../Image/image-64.png)
>ganma=0的时候,整个策略会变得非常地短视,非常不好,从很多状态出发到达不了target aera(目标区域)
### 当r->ar+b时,整个optimal policies会发生变化吗
### ![alt text](../Image/image-65.png)
### ![alt text](../Image/image-66.png)
### ![alt text](../Image/image-67.png)
