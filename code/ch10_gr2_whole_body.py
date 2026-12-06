"""讲义：第 10 章 · GR 2：全身、灵巧手与多机协作（notes/lessons/10-gr2-whole-body-multi-robot.md）

运行：uv run python ch10_gr2_whole_body.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

# GR 2 博客图注公开数字（gr-2-blog.txt L34–L40），单位 %
WHOLE_BODY = {"货架": 76.3, "桌面": 68.4, "地板": 45.7}
SHARPA_HAND = {"拧上灯泡": 36, "拧下灯泡": 92, "系垃圾袋": 44, "扫簸箕": 32, "封自封袋": 40}
FRANKA = {"拾放": 74.2, "工具配料": 78.9, "精密插装": 89.6}


def vertical_reach_range(shoulder_h: float, arm_len: float, crouch: float = 0.0) -> tuple[float, float]:
    """手部垂直可达区间 [最低, 最高]（米）；crouch 为屈膝 + 俯身降低的总高度（第一步）。"""
    return shoulder_h - crouch - arm_len, shoulder_h + arm_len


def combined_com_x(m_robot: float, x_body: float, m_obj: float, x_obj: float) -> float:
    """拎起外物后的合成水平质心（第一步）。"""
    return (m_robot * x_body + m_obj * x_obj) / (m_robot + m_obj)


def safe_body_x_upper(m_robot: float, m_obj: float, x_obj: float, x_foot_max: float) -> float:
    """合成质心不越过 x_foot_max 时，躯干质心允许的最靠前位置。"""
    return ((m_robot + m_obj) * x_foot_max - m_obj * x_obj) / m_robot


def gr2_public_benchmarks() -> dict:
    """三组公开成绩的均值与拧灯泡的正反差（第二步）。"""
    mean = lambda d: sum(d.values()) / len(d)  # noqa: E731
    return {
        "whole_body_mean": mean(WHOLE_BODY),
        "hand_mean": mean(SHARPA_HAND),
        "franka_mean": mean(FRANKA),
        "bulb_gap": SHARPA_HAND["拧下灯泡"] - SHARPA_HAND["拧上灯泡"],
        "floor_vs_table": WHOLE_BODY["桌面"] - WHOLE_BODY["地板"],
    }


def main() -> None:
    print("第一步 站桩 vs 屈膝的可达高度（肩高 1.35 m，臂长 0.65 m）")
    lo0, hi0 = vertical_reach_range(1.35, 0.65)
    lo1, _ = vertical_reach_range(1.35, 0.65, crouch=0.75)
    print(f"  站桩：[{lo0:.2f}, {hi0:.2f}] m；屈膝俯身：最低 {lo1:+.2f} m")

    print("\n第一步 拎 5 kg 水壶（伸到 +0.55 m），脚掌前沿 +0.18 m")
    c0 = combined_com_x(70, 0.16, 5, 0.55)
    c1 = combined_com_x(70, 0.05, 5, 0.55)
    print(f"  不后坐（躯干 +0.16 m）：合成质心 {c0:+.3f} m {'越界翻车' if c0 > 0.18 else '稳'}")
    print(f"  后坐（躯干 +0.05 m）：合成质心 {c1:+.3f} m {'越界翻车' if c1 > 0.18 else '稳'}")
    print(f"  躯干质心最多可以在 {safe_body_x_upper(70, 5, 0.55, 0.18):+.3f} m")

    print("\n第二步 GR 2 博客公开成绩")
    b = gr2_public_benchmarks()
    print(f"  全身操控均值 {b['whole_body_mean']:.1f}%（桌面比地板高 {b['floor_vs_table']:.1f} pp）")
    print(f"  五指手均值 {b['hand_mean']:.1f}%，拧下 vs 拧上差 {b['bulb_gap']} pp；Franka 均值 {b['franka_mean']:.1f}%")


if __name__ == "__main__":
    main()
