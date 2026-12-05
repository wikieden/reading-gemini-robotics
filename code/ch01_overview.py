"""讲义：第 1 章 · 全景：两个模型、八次发布（notes/lessons/01-overview.md）

运行：uv run python ch01_overview.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

import math

CONTROL_HZ = 50  # 1.0 报告 L837：有效控制频率 50 Hz


def min_chunk_len(latency_s: float, hz: int = CONTROL_HZ) -> int:
    """一次推理要覆盖的控制步数 = 延迟 × 控制频率，向上取整（第三步）。"""
    return math.ceil(round(latency_s * hz, 9))


def simulate_chunk_stream(latency_ms: int, chunk: int, hz: int = CONTROL_HZ, total_ms: int = 3000) -> dict:
    """模拟"慢 backbone + 动作块"：请求一个接一个发，每隔 latency_ms 到一个 chunk，新块替换旧块。

    机器人每 1000/hz 毫秒执行一个动作；缓冲区空了就卡住（stall）。只统计第一个块到达之后的时间。
    """
    dt = 1000 // hz  # 50 Hz → 20 ms 一步
    next_arrival, buffer, executed, stalled = latency_ms, 0, 0, 0
    for t in range(0, total_ms, dt):
        while next_arrival <= t:  # 到达的块替换掉缓冲区里剩下的旧动作
            buffer, next_arrival = chunk, next_arrival + latency_ms
        if t < latency_ms:  # 第一个块还没到：开机等待，不算卡顿
            continue
        if buffer > 0:
            buffer, executed = buffer - 1, executed + 1
        else:
            stalled += 1
    busy_s = (total_ms - latency_ms) / 1000
    return {"executed": executed, "stalled_ms": stalled * dt, "effective_hz": executed / busy_s}


def steady_effective_hz(latency_s: float, chunk: int, hz: int = CONTROL_HZ) -> float:
    """稳态有效频率 = min(chunk / 延迟, 控制频率)。"""
    return min(chunk / latency_s, hz)


def gain(p_old: float, p_new: float) -> tuple[float, float | None]:
    """成功率提升：(绝对提升的百分点, 相对提升倍数)。旧值为 0 时相对提升没有意义，返回 None（第五步）。"""
    absolute_pp = (p_new - p_old) * 100
    relative = None if p_old == 0 else p_new / p_old
    return absolute_pp, relative


def failure_ratio(rate_old: float, rate_new: float) -> float:
    """把"抵抗率"换成"失败率"再比：旧失败率 / 新失败率（第五步）。"""
    return (1 - rate_old) / (1 - rate_new)


def main() -> None:
    print("第三步 延迟账：一次推理要覆盖多少个控制步")
    for lat in (0.10, 0.16, 0.25):
        print(f"  延迟 {lat * 1000:.0f} ms × {CONTROL_HZ} Hz = {lat * CONTROL_HZ:.1f} 步 → chunk 至少 {min_chunk_len(lat)} 步")

    print("\n第三步 模拟：延迟 250 ms，chunk 长度不同")
    for k in (13, 10):
        r = simulate_chunk_stream(250, k)
        print(f"  chunk={k:2d}：卡顿 {r['stalled_ms']:4d} ms / 2.75 s，有效频率 {r['effective_hz']:.1f} Hz"
              f"（稳态公式 {steady_effective_hz(0.25, k):.0f} Hz）")

    print("\n第五步 看懂官方数字")
    for name, a, b in (("包糕点（夹子）", 0.05, 1.00), ("合上工具箱盖", 0.00, 0.93)):
        pp, rel = gain(a, b)
        rel_s = "没有意义（旧值是 0）" if rel is None else f"×{rel:.0f}"
        print(f"  {name}：{a:.0%} → {b:.0%}，绝对 +{pp:.0f} 个百分点，相对 {rel_s}")
    print(f"  越狱抵抗率 82% → 99.5%：失败率 {1 - 0.82:.1%} → {1 - 0.995:.1%}，降到 1/{failure_ratio(0.82, 0.995):.0f}")


if __name__ == "__main__":
    main()
