"""讲义：第 14 章 · 前沿模型进场与总复盘（notes/lessons/14-argon-and-recap.md）

运行：uv run python ch14_argon_recap.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""


def erqa_evolution(old: float = 54.8, new: float = 87.0) -> dict:
    """ERQA 从 Gemini 2.0 Pro + CoT 到 Argon 的绝对提升与剩余错题比例（第一步）。"""
    return {"gain_pp": new - old, "error_ratio": (100 - new) / (100 - old)}


def grid_quant_bound_cm(grid_cm: float) -> float:
    """读最近格点时单轴最坏误差 = 半格（第二步）。"""
    return grid_cm / 2.0


def expected_item_seconds(attempt_s: float, success_prob: float) -> float:
    """失败即重试时单件期望耗时 = T / p（第三步）。"""
    return attempt_s / success_prob


def kitting_throughput_gain(t0: float, p0: float, t1: float, p1: float) -> dict:
    """新旧两种策略的每小时合格件数与倍数（第三步）。"""
    iph0 = 3600.0 / expected_item_seconds(t0, p0)
    iph1 = 3600.0 / expected_item_seconds(t1, p1)
    return {"iph_old": iph0, "iph_new": iph1, "gain_ratio": iph1 / iph0}


def main() -> None:
    print("第一步 ERQA 的跨代跃升")
    e = erqa_evolution()
    print(f"  54.8% → 87.0%：+{e['gain_pp']:.1f} pp，剩余错题只剩原来的 {e['error_ratio']:.3f}")

    print("\n第二步 2 cm 网格的读数误差上限")
    print(f"  单轴最坏 {grid_quant_bound_cm(2.0):.1f} cm")

    print("\n第三步 汽车支架配料的有效吞吐（老：10 s, 70%；新：7.5 s, 96%）")
    k = kitting_throughput_gain(10.0, 0.70, 7.5, 0.96)
    print(f"  每小时合格件 {k['iph_old']:.1f} → {k['iph_new']:.1f}，提升 {k['gain_ratio']:.2f} 倍")


if __name__ == "__main__":
    main()
