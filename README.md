# 读懂 Gemini Robotics

**在线阅读：<https://wikieden.github.io/reading-gemini-robotics/>** · [讲义目录](https://wikieden.github.io/reading-gemini-robotics/lessons/index.html) · [全部动画](https://wikieden.github.io/reading-gemini-robotics/animations/index.html) · [复习卡片](https://wikieden.github.io/reading-gemini-robotics/review.html) · [全部讲义书](https://wikieden.github.io/ai-books/)

> 英文名 Reading Gemini Robotics。
> 在线阅读：<https://wikieden.github.io/reading-gemini-robotics/>
> 14 章大纲 · 已写 4 章 · 4 个动画（GIF + 可交互页面）· 8 张静态图 · 18 张复习卡片 · 覆盖 Gemini Robotics 1.0（2025-03）到 2.5（2026-11）的八次发布，讲到哪章写哪章，每章照 讲义书范本 配静态图、动画、代码对照、notebook 和复习卡片（GM01 起）

## 这本书讲什么

Google DeepMind 用 18 个月把 Gemini 接到了机器人身上：一个具身推理模型（ER）当大脑，一个 VLA 当手，后来又加了本地小模型、人形全身控制、多机协作，最后连通用前沿模型 Gemini 4 Argon 也进场当研发引擎。这本书从全景和 Google 机器人十年的前史讲起，逐个拆开 ER 的具身推理、VLA 的"云端大脑 + 本地小脑"、先想再动、一个模型控制多种身体、ER 当编排者，再讲评测和安全，最后看前沿模型进场以后专用机器人模型的位置。

- **适合谁**：知道 VLM、VLA 是什么，读过本仓库 [VLA 讲义](https://wikieden.github.io/vla-from-scratch/lessons/index.html)前几章更好；缺的背景在用到的那一章现场补。
- **读完能做什么**：说清 Gemini Robotics 每一代改了什么、为什么这样设计；用 ER API 搭一个"编排 + 工具"的机器人 agent；拿到一篇机器人基础模型的报告，能按"能力、本体、安全"三条线读，知道官方数字该怎么追问。做 学习计划 的里程碑 GM-M0–GM-M7。
- **怎么读**：按章顺序读。每章先看讲解和动画，再自己做练习，最后用复习卡片隔几天考自己。

## 讲解的特点

- **一次一小步**：每个概念按"白话类比 → 公式（每个符号说清楚怎么读）→ 小数字亲手算一遍"讲。
- **关键机制都有图和动画**：结构与对比画成静态图，动态时序和几何关系做成可交互页面（▶ 播放、→ 单步、↺ 重来，有参数的配滑块），讲义里嵌 PNG 与 GIF。
- **对照原文**：讲到原文的地方标本地文本行号（如 1.0 报告 L830–L837），引用原句。
- **分清"官方写了"和"我们推测"**：GR 2 以后没有技术报告，凡是推测都写明。
- **保留真实的学习过程**：练习与作答记录里是学习时的原话、对错和点评。
- **术语不设门槛**：缩写第一次出现就给英文全称并逐词解释，全书缩写见 [缩写与术语表](https://wikieden.github.io/reading-gemini-robotics/lessons/appendix-glossary.html)。
- **每章都有代码对照**：讲义里的数字用 Python 算一遍，配测试与可交互 notebook；只算讲过的例子，不提前给练习答案。
- **每章收尾有口诀**：全部口诀汇总在本页末尾。

## 示例动画

<table>
<tr>
<td width="50%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/01-dual-model-loop.gif" width="100%" alt="双模型与动作块"><br><b>第 1 章 全景</b> · ER 拆任务、判成败；云端 VLA 每 250 ms 送一块动作<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/01-overview.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/01-dual-model-loop.html">▶ 交互</a></td>
<td width="50%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/02-saycan-rt2.gif" width="100%" alt="SayCan 打分与动作离散化"><br><b>第 2 章 前史</b> · Say × Can 筛掉空想技能，256 格离散化把连续动作编成整数词<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/02-google-lineage.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/02-saycan-rt2.html">▶ 交互</a></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/03-er-spatial-gauge.gif" width="100%" alt="空间坐标与仪表读数"><br><b>第 3 章 具身推理</b> · 千分位 [y, x, θ] 抓取坐标 + Agentic Vision 放大指点读压力表<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/03-embodied-reasoning.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/03-er-spatial-gauge.html">▶ 交互</a></td>
<td width="50%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/04-async-chunk-blending.gif" width="100%" alt="异步动作块延迟补偿与平滑"><br><b>第 4 章 GR 1.0 VLA</b> · 跳过过期 d 步对齐当下，接缝 M 步加权消除抽搐<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/04-gr1-vla-architecture.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/04-async-chunk-blending.html">▶ 交互</a></td>
</tr>
</table>

## 目录

| 章 | 主题 | 一句话精要 | 动画 | 卡片 | 状态 |
|---|---|---|---|---|---|
| 1 | [全景：两个模型、八次发布](https://wikieden.github.io/reading-gemini-robotics/lessons/01-overview.html) | ER 拆活判成败、VLA 当工具；延迟 × 频率 = 动作块下限；按能力、本体、安全三条线读发布；官方数字问三个问题 | [双模型与动作块](https://wikieden.github.io/reading-gemini-robotics/animations/01-dual-model-loop.gif) | GM01–GM06 | ✅ 正文（练习待作答） |
| 2 | [前史：Google 机器人十年](https://wikieden.github.io/reading-gemini-robotics/lessons/02-google-lineage.html) | SayCan 相乘落地 → RT-1 256 格离散化 → RT-2 网页混训但卡在 1–3 Hz → OXE / AutoRT / RT-H 铺路双模型 | [SayCan 与动作离散化](https://wikieden.github.io/reading-gemini-robotics/animations/02-saycan-rt2.gif) | GM07–GM10 | ✅ 正文（练习待作答） |
| 3 | [具身推理（ER）](https://wikieden.github.io/reading-gemini-robotics/lessons/03-embodied-reasoning.html) | ERQA 考动手前空间判断；千分位 `[y, x]` 先竖后横；俯视抓取角 $[-90^\circ, 90^\circ]$；Agentic Vision 放大指点代码读表 | [空间坐标与读表](https://wikieden.github.io/reading-gemini-robotics/animations/03-er-spatial-gauge.gif) | GM11–GM14 | ✅ 正文（练习待作答） |
| 4 | [GR 1.0 VLA：云端大脑 + 本地小脑](https://wikieden.github.io/reading-gemini-robotics/lessons/04-gr1-vla-architecture.html) | 云端蒸馏主干 <160 ms + 机载解码器 50 Hz；视野 $H \ge d + R + M$，砍前 $d$ 步再平滑；ALOHA 2 混网页赢细粒度泛化 | [异步块对齐与平滑](https://wikieden.github.io/reading-gemini-robotics/animations/04-async-chunk-blending.gif) | GM15–GM18 | ✅ 正文（练习待作答） |
| 5 | 专精与适配 | 长程灵巧、少样本新任务、新本体 | — | — | ⬜ |
| 6 | 先想再动：Thinking VLA | 思考写什么、为什么帮多步任务 | — | — | ⬜ |
| 7 | Motion Transfer | 一个模型控制 ALOHA、Franka、Apollo；零样本跨本体 | — | — | ⬜ |
| 8 | ER 当 orchestrator | VLA 作为工具；成功检测、进度、moment finding；Live API | — | — | ⬜ |
| 9 | On-Device | Gemma 底座、本地推理、几小时适配新本体；CLIFT | — | — | ⬜ |
| 10 | GR 2：全身、灵巧手、多机协作 | 公开数字和推测分开写 | — | — | ⬜ |
| 11 | 怎么评测通用机器人策略 | 真机 A/B 统计；Veo 世界模拟器评测 | — | — | ⬜ |
| 12 | 语义安全：ASIMOV 与机器人宪法 | 从伤害报告生成 benchmark；自动修订宪法 | — | — | ⬜ |
| 13 | Agentic 安全 | 拒绝、求助、急停；推理时引导；越狱 | — | — | ⬜ |
| 14 | 前沿模型进场与总复盘 | Argon 的四个用法；GR 2.5；专用模型的位置 | — | — | ⬜ |

各章要回答的问题见 学习计划 · 讲义章节大纲。

## 联系与合作

欢迎来信：<wikieden@gmail.com>。可以合作的方向：

- 讲义勘误与建议
- 课程 / 企业内训
- 内容合作与转载授权
- 赞助本系列持续更新

赞助请发邮件联系。

---

本仓库由私有学习仓库里的脚本 `tools/publish-transformer/build.py` 自动生成，内容摘自讲义目录，不要直接修改这里的文件。
