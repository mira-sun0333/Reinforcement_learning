import argparse # 导入 argparse 模块,用于解析命令行参数
import os # 导入 os 模块,用于获取项目根目录和设置环境变量
from pathlib import Path # 导入 pathlib 模块,用于处理文件路径
from typing import Dict, Tuple # 导入 typing 模块,用于类型提示

PROJECT_ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(PROJECT_ROOT / ".matplotlib-cache"))
# 设置matplotlib的配置缓存目录为项目下的.matplotlib-cache,避免污染系统目录.
import matplotlib.pyplot as plt
import numpy as np

from env import ACTIONS, FORBIDDEN_AREAS, GRID_SIZE, TARGET_SIZE, GridWorld


State = Tuple[int, int] # 状态表示为 (row, col) 的坐标
Policy = Dict[State, int] # 策略将状态映射为动作索引，例如 (0, 0) -> 2 表示在状态 (0, 0) 时选择动作索引 2（即 "left"）
ActionValues = Dict[int, float] # Q 值表将状态映射为一个字典，该字典将动作索引映射为对应的 Q 值，例如 (0, 0) -> {0: -1.5, 1: -1.0, 2: -2.0, 3: -0.5, 4: -1.2} 表示在状态 (0, 0) 时，动作 "up" 的 Q 值为 -1.5，"down" 的 Q 值为 -1.0，依此类推。

# 评估 env.py 中定义的五个动作：上、下、左、右、停留。
ACTIONS_TO_EVALUATE = list(range(len(ACTIONS)))
ACTION_NAMES = {
    0: "up",
    1: "down",
    2: "left",
    3: "right",
    4: "stay",
}
ACTION_LABELS = {
    0: "↑",
    1: "↓",
    2: "←",
    3: "→",
    4: "•",
}
ACTION_DIRECTIONS = {
    0: (0.0, -0.32), # up：屏幕上方向是 y 变小
    1: (0.0, 0.32),  # down：屏幕下方向是 y 变大
    2: (-0.32, 0.0), # left
    3: (0.32, 0.0),  # right
}

DEFAULT_EPISODES_PER_ACTION = 200 # 每个动作评估时模拟的 episode 数量，越大越准确但越慢
DEFAULT_MAX_STEPS = 40 # 每个 episode 中的最大步骤数，越大越准确但越慢（尤其是当 gamma 接近 1 时）
DEFAULT_MAX_SWEEPS = 20 # 最大的策略更新 sweeps 数量，越大越有可能收敛但越慢（通常在 5-10 之间就足够了）
DEFAULT_GAMMA = 0.9 # 折扣因子
DEFAULT_ROLLOUT_EPSILON = 0.1 # epsilon-greedy 策略中的 epsilon 值
DEFAULT_PAUSE_SECONDS = 0.5 # 每次策略更新后的暂停时间
DEFAULT_SEED = 7 # 随机种子



def all_non_terminal_states() -> list[State]:
    """返回所有需要更新策略的状态，目标状态是终止状态，不需要动作。"""
    return [
        (row, col)
        for row in range(GRID_SIZE)
        for col in range(GRID_SIZE)
        if (row, col) != TARGET_SIZE
    ]


def choose_rollout_action(
    state: State,
    policy: Policy,
    rng: np.random.Generator,
    epsilon: float,
) -> int:
    """episode 第一动作之后，按照 epsilon-greedy 在当前策略附近继续模拟。"""
    if state in policy and rng.random() >= epsilon:
        return policy[state]
    return int(rng.choice(ACTIONS_TO_EVALUATE))


def run_episode(
    start_state: State,
    first_action: int,
    policy: Policy,
    rng: np.random.Generator,
    max_steps: int,
    gamma: float,
    epsilon: float,
) -> float:
    """从指定状态和第一动作开始，模拟一条 episode 并返回折扣累计回报。"""
    env = GridWorld(size=GRID_SIZE)
    env.state = start_state

    total_return = 0.0
    discount = 1.0 # 折扣因子初始化为 1 随着每一步 的进行逐渐乘以 gamma
    action = first_action

    for _ in range(max_steps):
        next_state, reward, done = env.step(action)
        total_return += discount * reward

        if done:
            break

        discount *= gamma
        action = choose_rollout_action(next_state, policy, rng, epsilon)

    return total_return


def estimate_q_value(
    state: State,
    action: int,
    policy: Policy,
    rng: np.random.Generator,
    episodes_per_action: int,
    max_steps: int,
    gamma: float,
    epsilon: float,
) -> float:
    """多次模拟同一个 (s, a)，用平均回报近似 Q(s, a)。"""
    returns = [
        run_episode(
            start_state=state,
            first_action=action,
            policy=policy,
            rng=rng, # 每次模拟都使用同一个随机数生成器实例，保证在不同动作之间的随机性是可比的
            max_steps=max_steps,
            gamma=gamma, # 折扣因子传递给 run_episode，让它在计算累计回报时正确地折扣未来奖励
            epsilon=epsilon, # 训练过程中模拟的 episode 中，第一动作之后的 epsilon-greedy 探索率也传递给 run_episode，让它在选择后续动作时正确地进行探索
        )
        for _ in range(episodes_per_action)
    ]
    return float(np.mean(returns))


def draw_action_marker(ax: plt.Axes, row: int, col: int, action: int) -> None:
    """在一个格子中画当前策略动作：方向动作画箭头，stay 画圆点。"""
    if action == 4:
        ax.scatter(col, row, s=170, color="#222222", zorder=4)
        return

    dx, dy = ACTION_DIRECTIONS[action]
    ax.arrow(
        col - dx / 2,
        row - dy / 2,
        dx,
        dy,
        width=0.035,
        head_width=0.18,
        head_length=0.14,
        length_includes_head=True,
        color="#222222",
        zorder=4, # 确保箭头在矩形之上
    )


def draw_policy(
    ax: plt.Axes,
    policy: Policy,
    q_table: dict[State, ActionValues],
    sweep: int,
    current_state: State | None = None,
    pause_seconds: float = DEFAULT_PAUSE_SECONDS,
) -> None:
    """实时绘制当前策略表，并高亮正在更新的状态。"""
    ax.clear()
    ax.set_xlim(-0.5, GRID_SIZE - 0.5)
    ax.set_ylim(GRID_SIZE - 0.5, -0.5)
    ax.set_xticks(range(GRID_SIZE))
    ax.set_yticks(range(GRID_SIZE))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.grid(color="#333333", linewidth=1)
    ax.set_aspect("equal")

    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            state = (row, col)
            face_color = "#f8f8f8" # 默认背景颜色为灰色

            if state in FORBIDDEN_AREAS:
                face_color = "#ffd966" # 禁止区域用黄色背景
            elif state == TARGET_SIZE:
                face_color = "#c9e7c0" # 目标状态用绿色背景

            edge_color = "#333333" # 默认边框颜色为灰色
            line_width = 1.0
            if state == current_state:
                edge_color = "#f08c00" # 当前状态用橙色边框
                line_width = 3.0

            rect = plt.Rectangle(
                (col - 0.5, row - 0.5),
                1,
                1,
                facecolor=face_color,
                edgecolor=edge_color,
                linewidth=line_width,
            )
            ax.add_patch(rect) # 添加矩形到轴上

            # 禁区用黄色背景加 X 标记；如果禁区也有策略动作，仍然画出来。
            if state in FORBIDDEN_AREAS:
                ax.text(
                    col - 0.32,
                    row - 0.32,
                    "X",
                    ha="center", # 文字水平居中
                    va="center", # 文字垂直居中
                    fontsize=13, # 禁止区域用13号字体
                    fontweight="bold", # 禁止区域用加粗文字
                    color="#6b4e00", # 禁止区域用橙色文字
                    zorder=5, # 确保文字在矩形之上
                )

            if state == TARGET_SIZE:
                ax.text(
                    col,
                    row, 
                    "G", # 目标状态用 G 标记
                    ha="center", # 文字水平居中
                    va="center", # 文字垂直居中
                    fontsize=22, # 目标状态用22号字体
                    fontweight="bold", # 目标状态用加粗文字
                    color="#1f6f2a", # 目标状态用绿色文字
                    zorder=5, # 确保文字在矩形之上
                )
            elif state in policy:
                draw_action_marker(ax, row, col, policy[state])

    title = f"Policy update | sweep {sweep}"
    if current_state is not None and current_state in q_table: # 当前状态在 Q 表中
        q_values = q_table[current_state] # 获取当前状态的所有 Q 值
        q_text = "  ".join( 
            f"{ACTION_NAMES[action]}={q_values[action]:.2f}" # 格式化动作名称和 Q 值
                       for action in ACTIONS_TO_EVALUATE # 遍历所有动作
        )
        title = f"{title} | state {current_state} | {q_text}" # 格式化标题，包含当前状态和 Q 值

    ax.set_title(title, fontsize=10) # 设置标题字体大小为 10

    # pause_seconds <= 0 常用于自动化测试，此时不进入 GUI 事件循环。
    if pause_seconds > 0:
        plt.pause(pause_seconds) # 暂停 pause_seconds 秒，等待用户操作


def initialize_policy(rng: np.random.Generator) -> Policy: # 初始化策略
    """随机初始化每个非终止状态的策略动作。"""
    return {
        state: int(rng.choice(ACTIONS_TO_EVALUATE)) # 随机选择一个动作
        # 初始化每个非终止状态的策略动作
        for state in all_non_terminal_states() # 遍历所有非终止状态
    }


# 主要的策略改进循环： 对每个状态评估所有动作的 Q 值，并更新策略为平均回报最高的动作。
def improve_policy(args: argparse.Namespace) -> tuple[Policy, dict[State, ActionValues]]:
    """逐状态估计 Q(s, a)，并把策略更新为平均回报最高的动作。"""
    rng = np.random.default_rng(args.seed) # 初始化随机数生成器
    states = all_non_terminal_states() # 获取所有非终止状态
    policy = initialize_policy(rng) # 初始化策略
    q_table: dict[State, ActionValues] = {} # 初始化 Q 表

    fig = None
    ax = None
    if not args.no_display:
        plt.ion() # 开启交互式模式
        fig, ax = plt.subplots(figsize=(7, 7)) # 创建子图
        # 绘制初始策略
        # 绘制初始 Q 值和初始 Q 值
        draw_policy(ax, policy, q_table, sweep=0, pause_seconds=args.pause) # 绘制初始策略

    for sweep in range(1, args.sweeps + 1): # 遍历所有更新轮次
        policy_stable = True # 初始化策略是否稳定为 True

        for state in states:
            old_action = policy[state]
            q_values = {
                action: estimate_q_value(
                    state=state,
                    action=action,
                    policy=policy,
                    rng=rng,
                    episodes_per_action=args.episodes,
                    max_steps=args.max_steps,
                    gamma=args.gamma,
                    epsilon=args.epsilon,
                )
                for action in ACTIONS_TO_EVALUATE
            }

            best_action = max(q_values, key=q_values.get)
            policy[state] = best_action
            q_table[state] = q_values

            if best_action != old_action:
                policy_stable = False

            print_policy_update(sweep, state, old_action, best_action, q_values)

            if ax is not None:
                draw_policy(
                    ax,
                    policy,
                    q_table,
                    sweep=sweep,
                    current_state=state,
                    pause_seconds=args.pause,
                )

        if policy_stable:
            print(f"\nPolicy is stable after sweep {sweep}.")
            break

    if fig is not None:
        plt.ioff()
        draw_policy(ax, policy, q_table, sweep=sweep, pause_seconds=args.pause)
        plt.show()

    return policy, q_table


def print_policy_update(
    sweep: int,
    state: State,
    old_action: int,
    best_action: int,
    q_values: ActionValues,
) -> None:
    """打印当前状态的一次策略更新结果，方便和可视化窗口对照。"""
    q_text = ", ".join(
        f"{ACTION_NAMES[action]}={q_values[action]:.2f}"
        for action in ACTIONS_TO_EVALUATE
    )
    print(
        f"sweep={sweep:02d} state={state} "
        f"{ACTION_NAMES[old_action]} -> {ACTION_NAMES[best_action]} | {q_text}"
    )


def print_final_policy(policy: Policy) -> None:
    """以 3x3 文本矩阵打印最终策略。"""
    print("\nFinal policy:")
    for row in range(GRID_SIZE):
        labels = []
        for col in range(GRID_SIZE):
            state = (row, col)
            if state == TARGET_SIZE:
                labels.append("G")
            elif state in FORBIDDEN_AREAS:
                labels.append(f"X/{ACTION_LABELS[policy[state]]}")
            else:
                labels.append(ACTION_LABELS[policy[state]])
        print(" ".join(labels))


def parse_args() -> argparse.Namespace:
    """解析命令行参数，方便调整 episode 数量、刷新速度等实验配置。"""
    parser = argparse.ArgumentParser(
        description="Monte Carlo policy improvement for the 3x3 GridWorld."
    )
    parser.add_argument(
        "--episodes",
        type=int,
        default=DEFAULT_EPISODES_PER_ACTION,
        help="episodes simulated for each Q(s, a) estimate",
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=DEFAULT_MAX_STEPS,
        help="maximum steps in one simulated episode",
    )
    parser.add_argument(
        "--sweeps",
        type=int,
        default=DEFAULT_MAX_SWEEPS,
        help="maximum full policy-update sweeps over all states",
    )
    parser.add_argument(
        "--gamma",
        type=float,
        default=DEFAULT_GAMMA,
        help="discount factor",
    )
    parser.add_argument(
        "--epsilon",
        type=float,
        default=DEFAULT_ROLLOUT_EPSILON,
        help="epsilon-greedy exploration rate during rollout after the first action",
    )
    parser.add_argument(
        "--pause",
        type=float,
        default=DEFAULT_PAUSE_SECONDS,
        help="seconds to pause after each visual policy update",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_SEED,
        help="random seed",
    )
    parser.add_argument(
        "--no-display",
        action="store_true",
        help="disable realtime matplotlib display and only print updates",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    policy, _ = improve_policy(args)
    print_final_policy(policy)


if __name__ == "__main__":
    main()
