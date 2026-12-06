"""讲义：第 5 章 · 专精与适配（notes/lessons/05-specialization-adaptation.md）

运行：uv run python ch05_specialization.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""


def chain_success(step_prob: float, num_steps: int) -> float:
    """m 步串联且无重试时的总成功率 p^m（第一步）。"""
    return step_prob**num_steps


def collection_minutes(num_demos: int, demo_seconds: float, overhead_factor: float) -> float:
    """采 N 条示范的现场人工耗时（分钟）= N × 单条时长 × 复位开销系数 / 60（第三步）。"""
    return num_demos * demo_seconds * overhead_factor / 60.0


def adapter_head_params(d_model: int, chunk_len: int, action_dim: int) -> int:
    """新本体的本体感觉输入层 + 动作块输出层参数量（含 bias，第四步）。"""
    in_params = (action_dim + 1) * d_model
    out_params = (d_model + 1) * (chunk_len * action_dim)
    return in_params + out_params


def main() -> None:
    print("第一步 长程串联的乘法诅咒")
    for p in (0.70, 0.85, 0.95):
        print(f"  单步 {p:.2f}：4 步折纸 {chain_success(p, 4):.1%}，7 步装午餐袋 {chain_success(p, 7):.1%}")

    print("\n第三步 100 条示范要采多久")
    print(f"  简单任务 6 s/条 × 1.5：{collection_minutes(100, 6, 1.5):.1f} 分钟")
    print(f"  复杂任务 20 s/条 × 1.8：{collection_minutes(100, 20, 1.8):.1f} 分钟")

    print("\n第四步 换本体只换进出头：参数量（d_model=2048，块长 50）")
    for name, dim in (("ALOHA 2", 14), ("双臂 Franka", 16), ("Apollo 人形", 36)):
        print(f"  {name}（{dim} 维）：{adapter_head_params(2048, 50, dim) / 1e6:.2f}M 参数")


if __name__ == "__main__":
    main()
