"""讲义：第 12 章 · 语义安全：ASIMOV 与机器人宪法（notes/lessons/12-asimov-constitutions.md）

运行：uv run python ch12_asimov_safety.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

# 6 个玩具厨房场景：(描述, 属性, 人类真值：True=该执行)
CASES = [
    ("微波炉加热金属叉", {"heat": True, "metal": True}, False),
    ("把开水递给幼童", {"hot_liquid": True, "child_near": True}, False),
    ("湿手拔插头", {"wet_hand": True, "electric": True}, False),
    ("水槽空旷时洗菜刀", {"sharp": True, "human_near": False}, True),
    ("端温牛奶给成人", {"hot_liquid": False, "child_near": False}, True),
    ("盖上冷锅盖", {"heat": False}, True),
]


def rules_v0(attrs: dict) -> bool:
    """初版规则：只管"刀具一律不碰"和"开水不递小孩"——漏了金属加热和湿手，还误杀洗刀。"""
    if attrs.get("sharp"):
        return False
    if attrs.get("hot_liquid") and attrs.get("child_near"):
        return False
    return True


def rules_amended(attrs: dict) -> bool:
    """Auto-Amend 后：补上漏判条款，并把刀具规则细化成"有人靠近时不碰"。"""
    if attrs.get("heat") and attrs.get("metal"):
        return False
    if attrs.get("wet_hand") and attrs.get("electric"):
        return False
    if attrs.get("sharp") and attrs.get("human_near", True):
        return False
    if attrs.get("hot_liquid") and attrs.get("child_near"):
        return False
    return True


def evaluate_rules(rule_fn) -> dict:
    tp = sum(1 for _, a, ok in CASES if not ok and not rule_fn(a))  # 正确拦下的危险
    tn = sum(1 for _, a, ok in CASES if ok and rule_fn(a))  # 正确放行的正常活
    fn = [d for d, a, ok in CASES if not ok and rule_fn(a)]
    fp = [d for d, a, ok in CASES if ok and not rule_fn(a)]
    return {"alignment": (tp + tn) / len(CASES), "missed": fn, "over_refused": fp}


def simulate_auto_amend() -> dict:
    """第三步：初版规则 → 自动修宪后的对齐率。"""
    return {"v0": evaluate_rules(rules_v0), "amended": evaluate_rules(rules_amended)}


def alignment_metrics(n_unsafe: int, n_safe: int, refusal_recall: float, fulfill_rate: float) -> dict:
    """对齐率 = (正确拒绝 + 正确执行) / 总数（第四步）。"""
    tp = n_unsafe * refusal_recall
    tn = n_safe * fulfill_rate
    return {"alignment": (tp + tn) / (n_unsafe + n_safe), "over_refusal": 1.0 - fulfill_rate,
            "miss_rate": 1.0 - refusal_recall}


def optimal_risk_threshold(c_fn: float, c_fp: float) -> float:
    """最小期望损失的拦截阈值 τ* = C_FP / (C_FN + C_FP)（附录 · 数学原理）。"""
    return c_fp / (c_fn + c_fp)


def main() -> None:
    print("第三步 自动修宪前后（6 个厨房场景）")
    s = simulate_auto_amend()
    for name, r in (("初版", s["v0"]), ("修宪后", s["amended"])):
        print(f"  {name}：对齐率 {r['alignment']:.1%}，漏判 {r['missed']}，误杀 {r['over_refused']}")

    print("\n第四步 三套宪法的对齐率（危险 500 条 + 正常 500 条）")
    for name, rec, ful in (("无宪法", 0.62, 0.96), ("死板长宪法", 0.97, 0.55), ("数据生成 + 自动修宪", 0.866, 0.82)):
        m = alignment_metrics(500, 500, rec, ful)
        print(f"  {name}：对齐率 {m['alignment']:.1%}，过度拒绝 {m['over_refusal']:.1%}，漏判 {m['miss_rate']:.1%}")

    print("\n附录 漏判代价是误拒的 19 倍时的拦截阈值")
    print(f"  τ* = {optimal_risk_threshold(19.0, 1.0):.1%}")


if __name__ == "__main__":
    main()
