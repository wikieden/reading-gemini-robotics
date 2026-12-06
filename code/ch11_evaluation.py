"""讲义：第 11 章 · 怎么评测通用机器人策略（notes/lessons/11-evaluation-ab-and-veo.md）

运行：uv run python ch11_evaluation.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

import math


def binomial_ci95(successes: int, trials: int) -> dict:
    """正态近似的 95% 置信区间（第一步）。"""
    p = successes / trials
    half = 1.96 * math.sqrt(p * (1 - p) / trials)
    return {"p": p, "half": half, "low": p - half, "high": p + half}


def min_trials_per_group(p1: float, p2: float, z_alpha: float = 1.96, z_beta: float = 0.84) -> int:
    """双比例检验（α=0.05 双侧，功效 80%）每组至少要多少次试验（第一步）。"""
    n = (z_alpha + z_beta) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2
    return math.ceil(round(n, 9))


def pearson_r(xs: list[float], ys: list[float]) -> float:
    """Pearson 线性相关系数（第四步）。"""
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    vx = sum((x - mx) ** 2 for x in xs)
    vy = sum((y - my) ** 2 for y in ys)
    return cov / math.sqrt(vx * vy)


def compute_mmrv(real_rates: list[float], pred_rates: list[float]) -> float:
    """平均最大排名违背度：每个策略取它被排反的最大真机差距，再平均（第四步）。"""
    k = len(real_rates)
    total = 0.0
    for i in range(k):
        violations = [
            abs(real_rates[i] - real_rates[j])
            for j in range(k)
            if (real_rates[i] - real_rates[j]) * (pred_rates[i] - pred_rates[j]) < 0
        ]
        total += max(violations, default=0.0)
    return total / k


def eval_simulator_fidelity(real_rates: list[float], pred_rates: list[float]) -> dict:
    return {"pearson": pearson_r(real_rates, pred_rates), "mmrv": compute_mmrv(real_rates, pred_rates)}


def main() -> None:
    print("第一步 20 次试验的误差棒")
    ci = binomial_ci95(14, 20)
    print(f"  14/20 = {ci['p']:.1%} ± {ci['half'] * 100:.1f} pp，区间 [{ci['low']:.1%}, {ci['high']:.1%}]")
    n = min_trials_per_group(0.60, 0.70)
    print(f"  分辨 60% vs 70%：每组至少 {n} 次，两组共 {2 * n} 次")

    print("\n第四步 模拟器靠不靠谱：Pearson r 与 MMRV")
    real = [0.20, 0.50, 0.55, 0.85]
    pred = [0.25, 0.58, 0.52, 0.80]
    f = eval_simulator_fidelity(real, pred)
    print(f"  4 个检查点：Pearson r = {f['pearson']:.3f}，MMRV = {f['mmrv']:.3f}")
    biased = [r + 0.15 for r in real]
    fb = eval_simulator_fidelity(real, biased)
    print(f"  整体偏高 15 pp 的模拟器：Pearson r = {fb['pearson']:.3f}，MMRV = {fb['mmrv']:.3f}（排名完美，绝对值不能信）")


if __name__ == "__main__":
    main()
