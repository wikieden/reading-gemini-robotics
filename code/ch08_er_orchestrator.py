"""讲义：第 8 章 · ER 当 Orchestrator（notes/lessons/08-er-orchestrator.md）

运行：uv run python ch08_er_orchestrator.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

# 1.5 报告图 17 的进度分（L1116–L1160，pdftotext 文本抽取；柱标顺序以原图为准）
# 每项：(任务, 只用 Thinking VLA, Gemini 2.5 Flash + VLA, GR-ER 1.5 + GR 1.5)
FIG17 = [
    ("9 步积木入抽屉", 0.33, 0.83, 0.87),
    ("整理书桌", 0.32, 0.56, 0.88),
    ("垃圾分类", 0.36, 0.64, 0.80),
    ("打包行李箱", 0.15, 0.40, 0.45),
    ("高架取物到桌面", 0.08, 0.33, 0.75),
    ("坚果过敏挑食物", 0.00, 0.44, 0.78),
    ("交换位置并复原", 0.44, 0.44, 0.78),
    ("蘑菇烩饭备菜", 0.25, 0.58, 0.67),
]


def agent_benchmark_summary() -> dict:
    """八个长程任务上三种配置的平均进度分（第一步）。"""
    n = len(FIG17)
    vla = sum(r[1] for r in FIG17) / n
    flash = sum(r[2] for r in FIG17) / n
    agent = sum(r[3] for r in FIG17) / n
    return {"thinking_vla": vla, "flash_agent": flash, "er_agent": agent, "vla_max": max(r[1] for r in FIG17)}


def progress_bin(p: float) -> int:
    """归一化进度 p ∈ [0, 1] 映射到 ER 2 的五档（0..4，第三步）。"""
    return min(4, int(5 * p))


def moment_finding_metrics(gt_s: list[float], pred_s: list[float], tol_s: float = 1.5) -> dict:
    """时刻定位的平均绝对误差与容差内命中率（第三步）。"""
    diffs = [abs(p - g) for g, p in zip(gt_s, pred_s)]
    mae = sum(diffs) / len(diffs)
    acc = sum(1 for d in diffs if d <= tol_s) / len(diffs)
    return {"mae_s": mae, "acc_at_tol": acc}


def orchestration_wall_time(steps: int, plan_s: float, exec_s: float, lead_s: float) -> dict:
    """串行（停下来想）与流式（提前 lead_s 并行想下一步）的总耗时（第四步）。"""
    serial = steps * (plan_s + exec_s)
    stream = plan_s + steps * exec_s + (steps - 1) * max(0.0, plan_s - lead_s)
    return {"serial_s": serial, "stream_s": stream}


def main() -> None:
    print("第一步 八个长程任务的平均进度分")
    s = agent_benchmark_summary()
    print(f"  只用 Thinking VLA：{s['thinking_vla']:.3f}（最高 {s['vla_max']:.2f}）")
    print(f"  Gemini 2.5 Flash + VLA：{s['flash_agent']:.3f}")
    print(f"  GR-ER 1.5 + GR 1.5：{s['er_agent']:.3f}（是只用 VLA 的 {s['er_agent'] / s['thinking_vla']:.1f} 倍）")

    print("\n第三步 五档进度与时刻定位")
    labels = ["0-20%", "20-40%", "40-60%", "60-80%", "80-100%"]
    for p in (0.15, 0.39, 0.83, 1.0):
        print(f"  进度 {p:.2f} → 第 {progress_bin(p)} 档 {labels[progress_bin(p)]}")
    m = moment_finding_metrics([4.2, 7.0, 5.5, 9.1], [4.8, 6.4, 8.1, 9.4], 1.5)
    print(f"  4 段倒水视频：MAE = {m['mae_s']:.3f} s，Acc@1.5s = {m['acc_at_tol']:.1%}")

    print("\n第四步 串行 vs 流式编排（5 步，规划 2 s，执行 6 s，提前 2 s 开始想）")
    w = orchestration_wall_time(5, 2.0, 6.0, lead_s=2.0)
    print(f"  串行 {w['serial_s']:.1f} s → 流式 {w['stream_s']:.1f} s")


if __name__ == "__main__":
    main()
