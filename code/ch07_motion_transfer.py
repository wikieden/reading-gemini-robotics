"""讲义：第 7 章 · Motion Transfer：一个模型控制多种身体（notes/lessons/07-motion-transfer.md）

运行：uv run python ch07_motion_transfer.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

import math


def planar_jacobian(l1: float, l2: float, th1_deg: float, th2_deg: float) -> tuple[tuple[float, float], tuple[float, float]]:
    """平面两连杆的 2×2 速度雅可比矩阵（第一步）。"""
    t1, t2 = math.radians(th1_deg), math.radians(th1_deg + th2_deg)
    j11, j12 = -(l1 * math.sin(t1) + l2 * math.sin(t2)), -l2 * math.sin(t2)
    j21, j22 = (l1 * math.cos(t1) + l2 * math.cos(t2)), l2 * math.cos(t2)
    return (j11, j12), (j21, j22)


def planar_dx(l1: float, l2: float, th1_deg: float, th2_deg: float, dth1: float, dth2: float = 0.0) -> float:
    """关节增量带来的末端横向位移 Δx（一阶近似，第一步）。"""
    (j11, j12), _ = planar_jacobian(l1, l2, th1_deg, th2_deg)
    return j11 * dth1 + j12 * dth2


def solve_ik_step(l1: float, l2: float, th1_deg: float, th2_deg: float, target_dx: float) -> float:
    """只动 1 号关节时，实现目标 Δx 需要的关节增量（第二步）。"""
    (j11, _), _ = planar_jacobian(l1, l2, th1_deg, th2_deg)
    return target_dx / j11


def effective_data_gain(n_self: float, n_ext: float, alpha: float) -> float:
    """跨本体对齐系数 α 下的等效数据倍数 (N_self + α N_ext) / N_self（第四步）。"""
    return (n_self + alpha * n_ext) / n_self


def main() -> None:
    print("第一步 同一个关节指令 +0.10 rad，两台机器人往相反方向走")
    dx_a = planar_dx(0.25, 0.25, 30, 60, 0.10)
    dx_b = planar_dx(0.40, 0.40, -30, -60, 0.10)
    print(f"  甲（短臂 30°/60°）：Δx = {dx_a * 100:+.2f} cm；乙（长臂反肘 -30°/-60°）：Δx = {dx_b * 100:+.2f} cm")

    print("\n第二步 共享末端意图 Δx* = -3.75 cm，各自解关节增量")
    dth_a = solve_ik_step(0.25, 0.25, 30, 60, -0.0375)
    dth_b = solve_ik_step(0.40, 0.40, -30, -60, -0.0375)
    print(f"  甲需要 {dth_a:+.4f} rad，乙需要 {dth_b:+.4f} rad")
    avg = (dth_a + dth_b) / 2
    print(f"  若把两个关节标签硬平均成 {avg:+.5f} rad：甲走 {planar_dx(0.25, 0.25, 30, 60, avg) * 100:+.2f} cm，"
          f"乙走 {planar_dx(0.40, 0.40, -30, -60, avg) * 100:+.2f} cm")

    print("\n第四步 三档数据量的等效数据倍数（总库 1200 份）")
    print(f"  Franka（自有 160）：无 MT α=0.10 → {effective_data_gain(160, 1040, 0.10):.2f}x；"
          f"开 MT α=0.35 → {effective_data_gain(160, 1040, 0.35):.2f}x")
    print(f"  Apollo（自有 40）：无 MT α=0.12 → {effective_data_gain(40, 1160, 0.12):.2f}x；"
          f"开 MT α=0.16 → {effective_data_gain(40, 1160, 0.16):.2f}x")


if __name__ == "__main__":
    main()
