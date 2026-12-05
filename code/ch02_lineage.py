"""讲义：第 2 章 · 前史：Google 机器人十年（notes/lessons/02-google-lineage.md）

运行：uv run python ch02_lineage.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""


def saycan_select(candidates: list[tuple[str, float, float]]) -> dict:
    """SayCan 选技能（第一步）：每个元素为 (技能名, p_say, p_can)，返回乘积最高者与只看 Say 的对比。"""
    scored = [(name, p_say, p_can, p_say * p_can) for name, p_say, p_can in candidates]
    best_joint = max(scored, key=lambda x: x[3])
    best_say_only = max(scored, key=lambda x: x[1])
    return {
        "scored": scored,
        "selected": best_joint[0],
        "selected_score": best_joint[3],
        "say_only_choice": best_say_only[0],
        "say_only_score": best_say_only[1],
    }


def quantize_action(a: float, a_min: float, a_max: float, bins: int = 256) -> int:
    """RT-1 / RT-2 均匀动作离散化（第二步）：连续值映射到 0 .. bins-1 整数格。"""
    ratio = (a - a_min) / (a_max - a_min)
    b = round(ratio * (bins - 1))
    return max(0, min(bins - 1, b))


def dequantize_action(b: int, a_min: float, a_max: float, bins: int = 256) -> float:
    """从整数格号还原连续动作值（第二步）。"""
    return a_min + (b / (bins - 1)) * (a_max - a_min)


def max_quantization_error(a_min: float, a_max: float, bins: int = 256) -> float:
    """B 格均匀量化的最坏半格绝对误差 = 区间跨度 / (2 * (B - 1))。"""
    return (a_max - a_min) / (2 * (bins - 1))


def token_reduction(num_frames: int, spatial_tokens: int, learned_tokens: int) -> tuple[int, int, float]:
    """RT-1 TokenLearner 压缩前后的视觉 token 总数与压缩倍数（第二步）。"""
    before = num_frames * spatial_tokens
    after = num_frames * learned_tokens
    return before, after, before / after


def main() -> None:
    print("第一步 SayCan 联合打分（指令：桌面湿了，擦一下）")
    demo_candidates = [
        ("拿纸巾", 0.70, 0.10),
        ("拿海绵", 0.25, 0.90),
        ("拿可乐罐", 0.05, 0.80),
    ]
    res = saycan_select(demo_candidates)
    for name, p_say, p_can, prod in res["scored"]:
        mark = " <-- 选中" if name == res["selected"] else ""
        print(f"  {name:<5s}：Say={p_say:.2f} × Can={p_can:.2f} = {prod:.3f}{mark}")
    print(f"  若不接可行度只看 Say，会误选「{res['say_only_choice']}」（Say={res['say_only_score']:.2f}）")

    print("\n第二步 RT-1 / RT-2 的 256 格动作离散化（量程 [-0.10, +0.10] m）")
    a_min, a_max, a = -0.10, 0.10, 0.035
    b = quantize_action(a, a_min, a_max)
    a_hat = dequantize_action(b, a_min, a_max)
    err_mm = abs(a - a_hat) * 1000
    worst_mm = max_quantization_error(a_min, a_max) * 1000
    print(f"  原始位移 a={a:+.4f} m -> 格号 b={b} -> 还原 a_hat={a_hat:+.5f} m")
    print(f"  该点误差 {err_mm:.3f} mm（256 格最坏半格误差 {worst_mm:.3f} mm）")

    b_zero = quantize_action(0.0, a_min, a_max)
    zero_hat = dequantize_action(b_zero, a_min, a_max)
    print(f"  偶数格细节：a=0.0 -> 0.5×255=127.5 -> 格号 {b_zero} -> 还原 {zero_hat:+.5f} m")

    print("\n第二步 TokenLearner 视觉 token 压缩")
    before, after, ratio = token_reduction(6, 81, 8)
    print(f"  6 帧 × 81 格 = {before} 个 token -> 压缩后 6 × 8 = {after} 个（省 {ratio:.3f} 倍）")


if __name__ == "__main__":
    main()
