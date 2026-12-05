"""讲义：第 4 章 · GR 1.0 VLA：云端大脑 + 本地小脑（notes/lessons/04-gr1-vla-architecture.md）

运行：uv run python ch04_gr1_vla.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

import math


def min_horizon_steps(latency_s: float, replan_s: float, hz: int = 50, blend_steps: int = 3) -> dict:
    """异步动作块不断流且能做 M 步平滑的最小预测视野 H_min = d + R + M（第二步）。"""
    d = math.ceil(round(latency_s * hz, 9))
    r = math.ceil(round(replan_s * hz, 9))
    return {"delay_steps": d, "replan_steps": r, "blend_steps": blend_steps, "h_min": d + r + blend_steps}


def blend_handoff(old_tail: list[float], new_chunk: list[float], delay_steps: int, blend_steps: int) -> list[float]:
    """机载动作解码器的块间交接：先砍掉过期的 delay_steps 步，再对前 blend_steps 步做线性过渡（第二步）。"""
    aligned = new_chunk[delay_steps:]
    m = min(blend_steps, len(old_tail), len(aligned))
    out = []
    for k in range(m):
        w = (k + 1) / (m + 1)
        out.append((1.0 - w) * old_tail[k] + w * aligned[k])
    return out + aligned[m:]


def simulate_async_tracking(
    mode: str, total_steps: int = 60, delay_steps: int = 13, replan_steps: int = 10, horizon: int = 36, blend: int = 4
) -> dict:
    """对比三种异步块接管模式：'naive'（不跳步）、'skip_only'（跳步硬切）、'skip_blend'（跳步+平滑）。"""

    def ideal(k: int) -> float:
        return math.sin(k * 0.11) * 80.0

    queue: list[float] = []
    pending: list[tuple[int, list[float]]] = []
    executed: list[float] = []
    req_idx = 0

    for k in range(total_steps + 1):
        if k % replan_steps == 0:
            bias = (1 if req_idx % 2 == 0 else -1) * 6.0  # 模拟每次新视觉观测带来的毫米级轨迹修正
            req_idx += 1
            chunk = [ideal(k + i) + bias for i in range(horizon)]
            pending.append((k + delay_steps, chunk))

        for arrive_k, ch in pending:
            if arrive_k == k:
                if mode == "naive":
                    queue = list(ch)
                elif mode == "skip_only":
                    queue = list(ch[delay_steps:])
                elif mode == "skip_blend":
                    queue = blend_handoff(queue, ch, delay_steps, blend)
                else:
                    raise ValueError(f"unknown mode: {mode}")

        executed.append(queue.pop(0) if queue else ideal(k))

    # 从第一个块到达后统计均方根跟踪误差与最大单步位移跳变
    valid = range(delay_steps + 1, total_steps + 1)
    rmse = math.sqrt(sum((executed[k] - ideal(k)) ** 2 for k in valid) / len(valid))
    max_jump = max(abs(executed[k] - executed[k - 1]) for k in valid)
    return {"rmse": rmse, "max_jump": max_jump}


def dataset_and_eval_stats(hours: int = 1000, hz: int = 50, total_eval_tasks: int = 85) -> dict:
    """第三、四步：ALOHA 2 采集步数换算与 85 个泛化评测任务的四维拆分（20% / 28% / 28% / 24%）。"""
    steps = hours * 3600 * hz
    ratios = {"in_dist": 0.20, "visual": 0.28, "instruction": 0.28, "action": 0.24}
    counts = {k: round(total_eval_tasks * v) for k, v in ratios.items()}
    return {"steps": steps, "counts": counts, "sum_counts": sum(counts.values())}


def main() -> None:
    print("第二步 异步流水线最小视野下限（延迟 260 ms，每 200 ms 重规划，50 Hz，平滑 3 步）")
    h = min_horizon_steps(0.26, 0.20, hz=50, blend_steps=3)
    print(f"  d={h['delay_steps']} 步, R={h['replan_steps']} 步, M={h['blend_steps']} 步 -> H_min={h['h_min']} 步")

    print("\n第二步 交接处跳过过期步 + 线性过渡（上一步刚走完 98 mm）")
    old_tail = [100.0, 102.0, 104.0]
    # 新块前 13 步已过期，从下标 13 起是 [108, 110, 112, 114]
    new_chunk = [0.0] * 13 + [108.0, 110.0, 112.0, 114.0]
    blended = blend_handoff(old_tail, new_chunk, delay_steps=13, blend_steps=3)
    hard_jump = abs(108.0 - 98.0)
    smooth_jump = abs(blended[0] - 98.0)
    print(f"  平滑后前 4 步：{[round(v, 1) for v in blended]} mm")
    print(f"  交接首步跳变：硬切 {hard_jump:.1f} mm -> 线性过渡 {smooth_jump:.1f} mm")

    print("\n第二步 三种接管模式全程仿真对比")
    for mode, label in (
        ("naive", "① 不跳过期步（倒退锯齿）"),
        ("skip_only", "② 只跳前 d 步（硬切台阶）"),
        ("skip_blend", "③ 跳 d 步 + 4 步线性平滑"),
    ):
        r = simulate_async_tracking(mode)
        print(f"  {label}：RMSE = {r['rmse']:5.2f} mm，最大单步位移 = {r['max_jump']:5.2f} mm")

    print("\n第三、四步 车队帧数与 85 个泛化任务拆分")
    st = dataset_and_eval_stats()
    print(f"  1000 小时 @ 50 Hz = {st['steps']:,} 个控制步")
    print(f"  85 任务四维计数：{st['counts']}（合计 {st['sum_counts']}）")


if __name__ == "__main__":
    main()
