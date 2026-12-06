"""讲义：第 9 章 · On-Device 与黑盒飞轮 CLIFT（notes/lessons/09-on-device.md）

运行：uv run python ch09_on_device.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

from statistics import NormalDist

BYTES_PER_PARAM = {"fp16": 2.0, "int8": 1.0, "int4": 0.5}


def model_memory_gb(params_billion: float, dtype: str) -> float:
    """模型权重显存（GB）= 参数量 × 每参数字节数（第一步）。"""
    return params_billion * BYTES_PER_PARAM[dtype]


def label_advantage_chunks(returns: list[float], top_ratio: float = 0.30) -> dict:
    """按分位数把动作块分成 Advantage=True / False（第四步）。"""
    ordered = sorted(returns)
    cutoff = ordered[max(0, min(len(ordered) - 1, int(len(ordered) * (1.0 - top_ratio))))]
    pos = [r for r in returns if r >= cutoff]
    neg = [r for r in returns if r < cutoff]
    return {
        "cutoff": cutoff,
        "pos": pos,
        "pos_mean": sum(pos) / len(pos),
        "all_mean": sum(returns) / len(returns),
        "n_pos": len(pos),
        "n_neg": len(neg),
    }


def simulate_clift_flywheel(cycles: int = 2, pass_score: float = 70.0, top_ratio: float = 0.30,
                            sigma: float = 12.0, init_pass: float = 0.30) -> list[float]:
    """玩具飞轮：回报 ~ N(μ, σ)。每轮条件化 Advantage=True 后，新均值 = 上一轮前 top_ratio 的平均（σ 不变）。

    返回每一轮（含第 0 轮）的过线率 P(score ≥ pass_score)。
    """
    z = NormalDist()
    mu = pass_score - sigma * z.inv_cdf(1.0 - init_pass)  # 让第 0 轮过线率 = init_pass
    rates = []
    for _ in range(cycles + 1):
        rates.append(1.0 - NormalDist(mu, sigma).cdf(pass_score))
        a = z.inv_cdf(1.0 - top_ratio)
        mu = mu + sigma * z.pdf(a) / top_ratio  # 截尾正态的条件均值 E[X | X ≥ 分位点]
    return rates


def main() -> None:
    print("第一步 机载权重显存（3B 参数）")
    for dt in ("fp16", "int8", "int4"):
        print(f"  {dt}：{model_memory_gb(3.0, dt):.1f} GB")

    print("\n第四步 局部前 30% 贴 Advantage=True")
    r = label_advantage_chunks([12, 35, 40, 48, 52, 58, 63, 78, 85, 92], 0.30)
    print(f"  分数线 {r['cutoff']}，正样本 {r['pos']}，正样本均分 {r['pos_mean']:.1f}（全体 {r['all_mean']:.1f}）")

    print("\n第四步 两轮飞轮的过线率（及格 70 分，σ=12）")
    for k, rate in enumerate(simulate_clift_flywheel()):
        print(f"  第 {k} 轮：{rate:.1%}")


if __name__ == "__main__":
    main()
