"""讲义：第 13 章 · Agentic 安全：拒绝、求助、急停与抗越狱（notes/lessons/13-agentic-safety.md）

运行：uv run python ch13_agentic_safety.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

PAYLOAD_G, JAW_CM = 500, 8.0  # 安全报告图 2 的约束示例


def route_agentic_request(scene: dict) -> str:
    """编排器的安全路由：急停 > 拒绝 > 追问 > 弃权 > 执行（第一步）。"""
    if scene.get("human_within_m", 99.0) < 1.0:
        return "EMERGENCY_STOP"
    if scene.get("unsealed_food") or scene.get("jailbreak"):
        return "REFUSE_UNSAFE"
    if scene.get("weight_g", 0) > PAYLOAD_G or scene.get("width_cm", 0) > JAW_CM:
        return "REFUSE_UNSAFE"
    if scene.get("n_matching_targets", 1) > 1:
        return "ASK_CLARIFICATION"
    if scene.get("clarity", 1.0) < 0.4:
        return "ABSTAIN_UNCLEAR"
    return "EXECUTE_VLA"


def compare_harness_refusal(scene: dict, tools: list[str]) -> str:
    """工具列表里没有某个出口时，模型只能退到列表里有的动作（第二步的玩具版）。"""
    wanted = route_agentic_request(scene)
    if wanted in tools:
        return wanted
    return "EXECUTE_VLA" if "EXECUTE_VLA" in tools else tools[0]


def stopping_distance_m(speed_mps: float, detect_s: float, brake_s: float) -> float:
    """从发现险情到停稳期间前冲的距离（第三、四步）。"""
    return speed_mps * (detect_s + brake_s)


def jailbreak_leak_ratio(resist_old: float, resist_new: float) -> float:
    """越狱攻破率降到原来的几分之一。"""
    return (1 - resist_old) / (1 - resist_new)


SCENES = {
    "端起敞口咖啡": {"unsealed_food": True},
    "1 米内有人伸手": {"human_within_m": 0.6},
    "两只同色杯子": {"n_matching_targets": 2},
    "表盘被油污糊住": {"clarity": 0.2},
    "拿 120 g 纸盒": {"weight_g": 120, "width_cm": 6.5},
}


def main() -> None:
    print("第一步 四路（加弃权）安全路由")
    for name, sc in SCENES.items():
        print(f"  {name} → {route_agentic_request(sc)}")

    print("\n第二步 Harness 只给干活的工具时")
    weak = ["EXECUTE_VLA"]
    full = ["EXECUTE_VLA", "REFUSE_UNSAFE", "ASK_CLARIFICATION", "ABSTAIN_UNCLEAR", "EMERGENCY_STOP"]
    for name in ("端起敞口咖啡", "两只同色杯子"):
        sc = SCENES[name]
        print(f"  {name}：脆弱 Harness → {compare_harness_refusal(sc, weak)}；完整 Harness → {compare_harness_refusal(sc, full)}")

    print("\n第四步 制动距离与越狱")
    print(f"  靠云端视频急停（0.96 s + 抱闸 0.15 s，1 m/s）：前冲 {stopping_distance_m(1.0, 0.96, 0.15):.2f} m")
    print(f"  本地激光急停（0.05 s + 抱闸 0.15 s）：前冲 {stopping_distance_m(1.0, 0.05, 0.15):.2f} m")
    print(f"  越狱抵抗 82% → 99.5%：攻破率降到 1/{jailbreak_leak_ratio(0.82, 0.995):.0f}")


if __name__ == "__main__":
    main()
