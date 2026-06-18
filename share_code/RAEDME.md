# 强化学习 3x3 demo

![](.img/image.png)


## 搭建环境

1. 使用 brew 安装 Python 3.12.13 

2. 创建虚拟环境并激活
```bash
mkdir rl_3x3_demo

cd rl_3x3_demo

python3.12 -m venv .venv
source .venv/bin/activate
python --version
```

3. 安装依赖
```bash

```


运行策略更新 demo：

```bash
python scripts/main.py
```

对每个状态 s，分别尝试 上、下、左、右、停留 五个动作。
每个动作都模拟很多次 episode，算平均回报 Q(s,a)。
最后哪个动作平均回报最高，就把当前状态的策略更新成哪个动作，并实时显示策略更新状态。


state=state,
                    action=action,
                    policy=policy,
                    rng=rng,
                    episodes_per_action=args.episodes,
                    max_steps=args.max_steps,
                    gamma=args.gamma,
                    epsilon=args.epsilon,


```bash
python3 scripts/main.py --episodes 1000 --max-steps 100 --gamma 0.9 --epsilon 0.1 
```

- `episodes-per-action`：每个动作模拟多少次 episode 来估计 Q(s,a)。
- `max-steps`：每个 episode 最多执行多少步，防止死循环。
- `gamma`：折扣因子，计算累计回报时对未来奖励的折扣程度。
- `epsilon`：训练过程中模拟的 episode 中，第一动作之后的 epsilon-greedy 探索率，控制后续动作的探索程度。
- `pause-seconds`：每次策略更新后暂停多少秒，方便观察策略更新过程。
设置 `pause-seconds` 为 0 可以跳过 GUI 事件循环，适合自动化测试。
