"""讲义：第 3 章 · 具身推理（ER）：让大模型看懂物理世界（notes/lessons/03-embodied-reasoning.md）

运行：uv run python ch03_embodied_reasoning.py
只算讲义里讲过的例子，不算练习答案。纯标准库。
"""

import math


def norm_yx_to_pixel(y: int, x: int, width: int, height: int) -> tuple[float, float]:
    """把 ER 输出的 0..1000 千分位 [y, x] 换算成原图像素坐标 (px, py)（第二步）。"""
    return (x / 1000.0) * width, (y / 1000.0) * height


def pixel_to_norm_yx(px: float, py: float, width: int, height: int) -> tuple[int, int]:
    """把原图像素坐标 (px, py) 编码成 0..1000 千分位整数 [y, x]（第二步）。"""
    return round((py / height) * 1000), round((px / width) * 1000)


def wrap_gripper_angle_deg(theta_deg: float) -> float:
    """平行二指夹爪旋转 180° 对称，将任意角度折回 [-90°, +90°) 唯一区间（第三步）。"""
    return ((theta_deg + 90.0) % 180.0) - 90.0


def deproject_pixel_to_3d(
    px: float, py: float, z_m: float, fx: float, fy: float, cx: float, cy: float
) -> tuple[float, float, float]:
    """针孔相机反投影：像素 (px, py) + 深度 Z（米）-> 相机坐标系 (X, Y, Z)（第四步）。"""
    x_m = (px - cx) * z_m / fx
    y_m = (py - cy) * z_m / fy
    return x_m, y_m, z_m


def clockwise_sweep_deg(cy: float, cx: float, y0: float, x0: float, y1: float, x1: float) -> float:
    """图像坐标系（y 向下、x 向右）中，从射线 (cx,cy)->(x0,y0) 顺时针扫到 (x1,y1) 的正张角（度）。"""
    a0 = math.degrees(math.atan2(y0 - cy, x0 - cx))
    a1 = math.degrees(math.atan2(y1 - cy, x1 - cx))
    return (a1 - a0) % 360.0


def read_circular_gauge(
    center_yx: tuple[float, float],
    min_yx: tuple[float, float],
    max_yx: tuple[float, float],
    needle_yx: tuple[float, float],
    v_min: float,
    v_max: float,
) -> dict:
    """ER 1.6 Agentic Vision 第 4 拍：由正方形放大图上的四点坐标算顺时针表盘读数（第五步）。"""
    cy, cx = center_yx
    span_deg = clockwise_sweep_deg(cy, cx, min_yx[0], min_yx[1], max_yx[0], max_yx[1])
    needle_deg = clockwise_sweep_deg(cy, cx, min_yx[0], min_yx[1], needle_yx[0], needle_yx[1])
    value = v_min + (needle_deg / span_deg) * (v_max - v_min)
    return {"span_deg": span_deg, "needle_deg": needle_deg, "value": value}


def main() -> None:
    print("第二步 千分位 [y, x] 转像素坐标（原图 640×480）")
    px, py = norm_yx_to_pixel(375, 625, 640, 480)
    wrong_px, wrong_py = norm_yx_to_pixel(625, 375, 640, 480)
    dist = math.hypot(px - wrong_px, py - wrong_py)
    print(f"  [y=375, x=625] -> 正确像素 (px={px:.1f}, py={py:.1f})")
    print(f"  若横竖写反拆成 x, y -> 歪到 ({wrong_px:.1f}, {wrong_py:.1f})，偏离 {dist:.1f} px")

    print("\n第三步 平行二指夹爪对称角度折叠 [-90°, +90°)")
    for raw in (-30, 150, 135, -45):
        print(f"  原始角 {raw:+4d}° -> 唯一表示 {wrap_gripper_angle_deg(raw):+5.1f}°")

    print("\n第四步 针孔相机深度反投影（f=600, 主点 320×240, Z=0.75 m）")
    x_m, y_m, z_m = deproject_pixel_to_3d(px, py, z_m=0.75, fx=600.0, fy=600.0, cx=320.0, cy=240.0)
    print(f"  勺子把三维坐标：(X={x_m:+.3f} m, Y={y_m:+.3f} m, Z={z_m:+.3f} m)")

    print("\n第五步 ER 1.6 Agentic Vision 四点指点读压力表（0..100 psi，顺时针 270°）")
    # 正方形放大图中心 (500, 500)，半径 300：0 psi 在左下 135°，100 psi 在右下 45°，65 psi 在 135°+175.5°=310.5°
    cy, cx, r = 500.0, 500.0, 300.0
    p_min = (cy + r * math.sin(math.radians(135.0)), cx + r * math.cos(math.radians(135.0)))
    p_max = (cy + r * math.sin(math.radians(45.0)), cx + r * math.cos(math.radians(45.0)))
    p_needle = (cy + r * math.sin(math.radians(135.0 + 175.5)), cx + r * math.cos(math.radians(135.0 + 175.5)))
    g = read_circular_gauge((cy, cx), p_min, p_max, p_needle, 0.0, 100.0)
    print(f"  量程张角 {g['span_deg']:.1f}°，指针张角 {g['needle_deg']:.1f}° -> 读数 {g['value']:.1f} psi")


if __name__ == "__main__":
    main()
