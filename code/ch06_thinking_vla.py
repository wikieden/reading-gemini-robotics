"""讲义：第 6 章 · 先想再动：Thinking VLA（notes/lessons/06-thinking-vla.md）

运行：uv run python ch06_thinking_vla.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

import math


def compare_multimodal_grasp(left_cm: float, right_cm: float) -> dict:
    """两个同样合规的目标：不思考的回归头学到条件均值，先选一句思考再走就落到其中一个（第一步）。"""
    no_thinking = (left_cm + right_cm) / 2.0
    return {"no_thinking": no_thinking, "think_left": left_cm, "think_right": right_cm}


def thinking_latency_budget(base_ms: float, n_tokens: int, ms_per_token: float, kre: int = 1, hz: int = 50) -> dict:
    """刷新思考那一轮的峰值延迟、每 kre 块刷新一次的平摊延迟、按峰值算的最小块长（第三步）。"""
    peak_ms = base_ms + n_tokens * ms_per_token
    amortized_ms = base_ms + (n_tokens * ms_per_token) / kre
    min_chunk_peak = math.ceil(round((peak_ms / 1000.0) * hz, 9))
    return {"peak_ms": peak_ms, "amortized_ms": amortized_ms, "min_chunk_peak": min_chunk_peak}


def simulate_bagging(slip_at_step: int | None, thinking: bool) -> dict:
    """玩具装袋任务：[右手拿水瓶, 放入袋, 拿网球, 放入袋]。水瓶在第 slip_at_step 步滑到左侧（第二步）。

    不思考：策略只记得最初的"右手拿水瓶"，水瓶滑走后右手反复空抓。
    思考：每步重想一句，看到水瓶在左边就改成"左手拿水瓶"。
    """
    log, bottle_side, done = [], "right", 0
    plan = ["拿水瓶", "水瓶入袋", "拿网球", "网球入袋"]
    step = 0
    for _ in range(8):  # 最多 8 拍
        if done == len(plan):
            break
        if slip_at_step is not None and step == slip_at_step and done == 1:
            bottle_side, done = "left", 0  # 水瓶从右手滑落到左侧，回到"拿水瓶"
            log.append("水瓶滑落到左侧")
        target = plan[done]
        if target == "拿水瓶":
            hand = bottle_side if thinking else "right"
            thought = f"用{'左' if hand == 'left' else '右'}手拿起水瓶" if thinking else ""
            ok = hand == bottle_side
        else:
            thought, ok = (target if thinking else ""), True
        log.append(f"{thought or target}：{'成功' if ok else '空抓'}")
        done += 1 if ok else 0
        step += 1
    return {"completed": done == len(plan), "log": log}


def main() -> None:
    print("第一步 多峰目标：不思考会伸到中间抓空")
    r = compare_multimodal_grasp(-20.0, 20.0)
    print(f"  不思考：{r['no_thinking']:.1f} cm；先想'抓左边'：{r['think_left']:.1f} cm；先想'抓右边'：{r['think_right']:.1f} cm")

    print("\n第三步 思考的延迟账（基线 250 ms，10 个词，每词 8 ms）")
    b1 = thinking_latency_budget(250, 10, 8, kre=1)
    b5 = thinking_latency_budget(250, 10, 8, kre=5)
    print(f"  每块都重想：峰值 {b1['peak_ms']:.0f} ms，块长至少 {b1['min_chunk_peak']} 步")
    print(f"  每 5 块重想一次：平摊 {b5['amortized_ms']:.1f} ms（峰值仍是 {b5['peak_ms']:.0f} ms）")
    long = thinking_latency_budget(250, 120, 8)
    print(f"  ECoT 式 120 个词：峰值 {long['peak_ms']:.0f} ms，块长至少 {long['min_chunk_peak']} 步")

    print("\n第二步 水瓶滑落后的反应")
    for flag in (False, True):
        s = simulate_bagging(slip_at_step=1, thinking=flag)
        print(f"  {'开启' if flag else '关闭'}思考：{'完成' if s['completed'] else '没完成'}；" + " → ".join(s["log"]))


if __name__ == "__main__":
    main()
