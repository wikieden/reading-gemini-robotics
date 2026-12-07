"""第 15 章代码对照：灵巧手对捏向量重定向、ER 2 验收门控、On-Device 2 新本体缩放律与 CLIFT 块级归因。

讲义：gemini-robotics/notes/lessons/15-dexterous-hands-and-adaptation.md
运行：uv run python ch15_dexterous_adaptation.py
（仅验算讲义正文中的已讲算例，不涉及练习题待作答数字。）
"""

import math


def chunk_scalar_count(horizon: int, arm_dof: int, hand_dof: int, extra_dof: int = 0) -> int:
    """公式 (15.1)：计算一个动作块需要联合预测的连续控制标量总数。"""
    return horizon * (arm_dof + hand_dof + extra_dof)


def pinch_gap_mm(d_base_cm: float, finger_len_cm: float, theta_deg: float) -> float:
    """公式 (15.3)：对称双指平面模型下的指尖间隙（毫米）。"""
    gap_cm = d_base_cm - 2.0 * finger_len_cm * math.cos(math.radians(theta_deg))
    return gap_cm * 10.0


def pinch_retarget_angle_deg(d_base_cm: float, finger_len_cm: float, target_gap_mm: float = 0.0) -> float:
    """公式 (15.2) 对称解析特例：锁定目标指尖捏合间隙反解机械手指内弯角（度）。"""
    cos_val = (d_base_cm - target_gap_mm / 10.0) / (2.0 * finger_len_cm)
    cos_val = max(-1.0, min(1.0, cos_val))
    return math.degrees(math.acos(cos_val))


def build_er2_dexterous_contract(effort_level: float = 0.75) -> dict:
    """对照官方 robotics-samples 构造 ER 2 操控双臂五指灵巧手的免重训初始化包。"""
    if not 0.0 <= effort_level <= 1.0:
        raise ValueError("effort_level must be within [0.0, 1.0]")
    si = (
        f"SPECIAL INSTRUCTION: think silently if needed. EFFORT LEVEL: {effort_level:.2f}.\n\n"
        "### PERSONA ###\nYou orchestrate an Apollo 2 humanoid with two 22-DoF five-finger hands.\n\n"
        "### DEXTEROUS VERIFICATION ###\n"
        "Never output raw 22-DoF joint angles; verify 80-100% video progress before switching steps."
    )
    tools = ["detect_functional_part", "run_hand_skill", "ask_clarification", "emergency_stop"]
    return {"model": "models/gemini-robotics-er-2-preview", "system_instruction": si, "tools": tools}


def er2_verify_dexterous_step(progress_pct: float, mechanically_seated: bool) -> str:
    """ER 2 连续视频流对拧灯泡 / 系垃圾袋的完成度门控决策。"""
    if progress_pct >= 80.0 and mechanically_seated:
        return "ADVANCE_NEXT_STEP"
    if progress_pct < 20.0:
        return "REGRASP_AND_ALIGN"
    return "RETRY_TIGHTEN_IN_PLACE"


def posttrain_saturation(hours: float, s_init: float, s_inf: float, kappa: float) -> float:
    """公式 (15.4)：新本体后训练成功率随有效训练时长爬升的指数饱和曲线。"""
    return s_inf - (s_inf - s_init) * math.exp(-kappa * hours)


def grod_scaling_gain() -> dict:
    """核算 On-Device 2 模型卡在新本体 SO101 与 Dexmate 上的后训练增益。"""
    so101_v1, so101_v2 = 6.7, 53.3
    dexmate_v1, dexmate_v2 = 33.3, 75.6
    return {
        "so101_ratio": round(so101_v2 / so101_v1, 2),
        "so101_delta_pp": round(so101_v2 - so101_v1, 1),
        "dexmate_ratio": round(dexmate_v2 / dexmate_v1, 2),
        "dexmate_delta_pp": round(dexmate_v2 - dexmate_v1, 1),
    }


def label_chunk_advantages(chunk_returns: list[float], top_q: float = 0.30) -> list[bool]:
    """公式 (15.5)：在相似起点邻域内按前 top_q 分位数为每个动作块打 Advantage=True/False 标签。"""
    if not chunk_returns:
        return []
    ordered = sorted(chunk_returns, reverse=True)
    k = max(1, math.ceil(len(ordered) * top_q))
    cutoff = ordered[k - 1]
    return [r >= cutoff for r in chunk_returns]


def main() -> None:
    print("\n=== 第一步：22-DoF 五指手动作块规模 & 指尖对捏重定向 ===")
    n_aloha = chunk_scalar_count(50, arm_dof=12, hand_dof=2)
    n_apollo_upper = chunk_scalar_count(50, arm_dof=14, hand_dof=44)
    print(f"ALOHA 双臂平行爪单块标量数: {n_aloha} | Apollo 2 双臂+双22D灵巧手: {n_apollo_upper} ({n_apollo_upper / n_aloha:.2f}x)")

    human_gap = pinch_gap_mm(6.0, 6.0, 60.0)
    raw_copy_gap = pinch_gap_mm(7.4, 6.5, 60.0)
    theta_star = pinch_retarget_angle_deg(7.4, 6.5, target_gap_mm=0.0)
    retargeted_gap = pinch_gap_mm(7.4, 6.5, theta_star)
    print(f"人手 60° 间隙: {human_gap:.1f} mm | 裸拷机械手留缝: {raw_copy_gap:.1f} mm (抓空!)")
    print(f"对捏向量重定向解出 θ* = {theta_star:.2f}°, 重定向后指尖间隙: {retargeted_gap:.2f} mm")

    print("\n=== 第二步：ER 2 免重训契约与拧灯泡/系袋子完成度门控 ===")
    contract = build_er2_dexterous_contract(effort_level=0.75)
    print("ER 2 初始化首行:", contract["system_instruction"].splitlines()[0])
    print("拧了半圈未到位 (55%, False) ->", er2_verify_dexterous_step(55.0, False))
    print("旋紧到位验收通过 (88%, True) ->", er2_verify_dexterous_step(88.0, True))

    print("\n=== 第三步：On-Device 2 新本体后训练数据缩放对账 ===")
    gains = grod_scaling_gain()
    print(
        f"SO101 终点提升: {gains['so101_ratio']}x (+{gains['so101_delta_pp']} pp) | "
        f"Dexmate 终点提升: {gains['dexmate_ratio']}x (+{gains['dexmate_delta_pp']} pp)"
    )
    for h in (0.0, 2.0, 5.0):
        s_v1 = posttrain_saturation(h, 13.3, 33.3, 0.55)
        s_v2 = posttrain_saturation(h, 24.4, 75.6, 0.85)
        print(f"  投入 h={h:.0f}h: GRODv1={s_v1:.1f}%  vs  GRODv2(MT)={s_v2:.1f}%")

    print("\n=== 第四步：CLIFT 块级混合归因（失败回合淘金、成功回合剔疵） ===")
    # 模拟同一视觉起点邻域下的 10 个动作块折扣密集回报（含来自失败回合的优质起手块 89.0，与来自成功回合的卡边块 48.0）
    neighborhood_returns = [42.0, 89.0, 55.0, 93.0, 48.0, 61.0, 86.0, 39.0, 72.0, 58.0]
    adv_labels = label_chunk_advantages(neighborhood_returns, top_q=0.30)
    print("邻域回报:", neighborhood_returns)
    print("前 30% Advantage=True 标签:", adv_labels)
    print(f"失败回合里的稳抓起手块 (89.0) -> {adv_labels[1]} | 成功回合里的卡边硬蹭块 (48.0) -> {adv_labels[4]}")


if __name__ == "__main__":
    main()
