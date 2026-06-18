# 强化学习
## 第一课(基本概念)->state,action,policy等(状态,动作,策略)
# grid-world example(网格世界示例)
## ![网格世界](../Image/image.png)
# State在网格世界中共有9中可能的位置,对应9个状态(s1-s9)
## ![state示意图](../Image/image-1.png)
## 全部的空间state总和=s1+.....s9
# Action:对于每一个状态,智能体都有5种可能的动作选择,记为a1-a5
## ![动作选择](../Image/image-2.png)
# State transition
## ![状态转移](../Image/image-3.png)
# Forbidden area
## ![禁止区域](../Image/image-4.png)
>说明: Case1:可以进去区域里,但是会被惩罚;Case2:进不去可能周围有墙壁.
# State transition可以用Tabular的形式表现出来
## ![Tabular](../Image/image-5.png)
# Policy
## ![策略图](../Image/image-6.png)
>说明:绿色箭头表示策略的走向
# Mathematical representation是policy的数学表达式
## ![数学表达式](../Image/image-7.png)
>说明:派表示策略
# Reward(奖励)
## ![奖励](../Image/image-8.png)
>说明:positive 正,negative 负;encouragement 鼓励,punishment 惩罚.
## 例子
## ![例子](../Image/image-9.png)
## 表格表达式
## ![Tabular](../Image/image-10.png)
>说明: determinisric指采取了一个行动得到了reward,但是reward的大小是不确定的，这种情况下,表格类不适用了
# 数学表达式
## ![Mathematical](../Image/image-11.png)
# Trajectory and return(轨迹回报)
## ![轨迹和回报](../Image/image-12.png)
# Discounted return(折扣回报)
## ![折扣回报](../Image/image-13.png)
## ![discounted rate](../Image/image-14.png)
>说明:平衡未来所得到的reward和最近得到的reward
# Episode [指的是智能体（Agent）与环境（Environment）之间，从初始状态开始，经过一系列交互，直到任务完成或失败（达到终止状态）的一次完整过程]
## ![Episode](../Image/image-15.png)
### Markov decision process是指用于描述智能体在部分随机、部分受控的环境中进行序贯决策的问题
