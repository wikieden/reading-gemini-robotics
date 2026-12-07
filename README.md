# 读懂 Gemini Robotics

**在线阅读：<https://wikieden.github.io/reading-gemini-robotics/>** · [讲义目录](https://wikieden.github.io/reading-gemini-robotics/lessons/index.html) · [全部动画](https://wikieden.github.io/reading-gemini-robotics/animations/index.html) · [复习卡片](https://wikieden.github.io/reading-gemini-robotics/review.html) · [全部讲义书](https://wikieden.github.io/ai-books/)

> 英文名 Reading Gemini Robotics。
> 在线阅读：<https://wikieden.github.io/reading-gemini-robotics/>
> 15 章（全书完） · 15 个动画（GIF + 可交互页面）· 30 张静态图 · 52 张复习卡片 · 覆盖 Gemini Robotics 1.0（2025-03）到 2.5（2026-11）的八次发布与灵巧手适配实战，每章照 讲义书范本 配静态图、可交互动画、代码对照、Jupyter notebook 和复习卡片（GM01–GM52）

## 这本书讲什么

Google DeepMind 用 18 个月把 Gemini 接到了机器人身上：一个具身推理模型（ER）当大脑，一个 VLA 当手，后来又加了本地小模型、人形全身控制、多机协作，最后连通用前沿模型 Gemini 4 Argon 也进场当研发引擎。这本书从全景和 Google 机器人十年的前史讲起，逐个拆开 ER 的具身推理、VLA 的"云端大脑 + 本地小脑"、专精适配、先想再动、一个模型控制多种身体、ER 当编排者、On-Device 闭环微调、人形全身与多机，再讲统计与世界模拟器评测、语义与 Agentic 安全，最后看前沿模型进场以后专用机器人模型的位置。

- **适合谁**：知道 VLM、VLA 是什么，读过本仓库 [VLA 讲义](https://wikieden.github.io/vla-from-scratch/lessons/index.html)前几章更好；缺的背景在用到的那一章现场补。
- **读完能做什么**：说清 Gemini Robotics 每一代改了什么、为什么这样设计；用 ER API 搭一个"编排 + 工具 + 安全路由"的机器人 agent；拿到一篇机器人基础模型的报告，能按"能力、本体、安全"三条线读，知道官方数字该怎么追问。做 学习计划 的里程碑 GM-M0–GM-M7。
- **怎么读**：按章顺序读。每章先看讲解、静态图和动画，再自己做练习，最后用复习卡片隔几天考自己。

## 讲解的特点

- **一次一小步**：每个概念按"白话类比 → 公式（每个符号说清楚怎么读）→ 小数字亲手算一遍"讲。
- **关键机制都有图和动画**：全书 30 张静态架构/数据图 + 15 个可交互动画页（▶ 播放、→ 单步、↺ 重来，带参数滑块），讲义里嵌 PNG 与 GIF。
- **对照原文**：讲到原文的地方标本地文本行号（如 1.0 报告 L830–L837），引用原句。
- **分清"官方写了"和"我们推测"**：GR 2 以后没有技术报告，凡是推测都写明。
- **保留真实的学习过程**：练习与作答记录里是学习时的原话、对错和点评。
- **术语不设门槛**：缩写第一次出现就给英文全称并逐词解释，全书缩写见 [缩写与术语表](https://wikieden.github.io/reading-gemini-robotics/lessons/appendix-glossary.html)。
- **每章都有代码对照**：15 章的数字全部用 Python 算一遍，配 48 个单元测试与 15 本可一键上 Colab 运行的 notebook；只算讲过的例子，不提前给练习答案。
- **每章收尾有口诀**：全部口诀汇总在本页末尾。

## 示例动画

<table>
<tr>
<td width="33%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/01-dual-model-loop.gif" width="100%" alt="双模型与动作块"><br><b>第 1 章 全景</b> · ER 拆任务、判成败；云端 VLA 每 250 ms 送一块动作<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/01-overview.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/01-dual-model-loop.html">▶ 交互</a></td>
<td width="33%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/03-er-spatial-gauge.gif" width="100%" alt="空间坐标与仪表读数"><br><b>第 3 章 具身推理</b> · 千分位 [y, x, θ] 抓取 + Agentic Vision 放大指点读压力表<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/03-embodied-reasoning.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/03-er-spatial-gauge.html">▶ 交互</a></td>
<td width="33%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/04-async-chunk-blending.gif" width="100%" alt="异步动作块延迟补偿与平滑"><br><b>第 4 章 GR 1.0 VLA</b> · 跳过过期 d 步对齐当下，接缝 M 步加权防抽搐<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/04-gr1-vla-architecture.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/04-async-chunk-blending.html">▶ 交互</a></td>
</tr>
<tr>
<td width="33%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/06-thinking-recovery.gif" width="100%" alt="Thinking VLA 失手自救"><br><b>第 6 章 先想再动</b> · 右手滑落水瓶后，内心独白秒切左手自救<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/06-thinking-vla.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/06-thinking-recovery.html">▶ 交互</a></td>
<td width="33%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/09-clift-flywheel.gif" width="100%" alt="CLIFT 黑盒闭环飞轮"><br><b>第 9 章 On-Device</b> · 局部前 30% 贴 Advantage=True 喂回黑盒，两轮近满分<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/09-on-device.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/09-clift-flywheel.html">▶ 交互</a></td>
<td width="33%" valign="top"><img src="https://wikieden.github.io/reading-gemini-robotics/animations/13-agentic-safety-router.gif" width="100%" alt="Agentic 安全四路路由"><br><b>第 13 章 Agentic 安全</b> · 执行、拒单、追问、1 米闯入急停四路显式路由<br><a href="https://wikieden.github.io/reading-gemini-robotics/lessons/13-agentic-safety.html">讲义</a> · <a href="https://wikieden.github.io/reading-gemini-robotics/animations/13-agentic-safety-router.html">▶ 交互</a></td>
</tr>
</table>

## 目录

| 章 | 主题 | 一句话精要 | 动画 | 卡片 | 状态 |
|---|---|---|---|---|---|
| 1 | [全景：两个模型、八次发布](https://wikieden.github.io/reading-gemini-robotics/lessons/01-overview.html) | ER 拆活判成败、VLA 当工具；延迟 × 频率 = 动作块下限；按能力、本体、安全三条线读发布；官方数字问三个问题 | [双模型与动作块](https://wikieden.github.io/reading-gemini-robotics/animations/01-dual-model-loop.gif) | GM01–GM06 | ✅ 正文（练习待作答） |
| 2 | [前史：Google 机器人十年](https://wikieden.github.io/reading-gemini-robotics/lessons/02-google-lineage.html) | SayCan 相乘落地 → RT-1 256 格离散化 → RT-2 网页混训但卡在 1–3 Hz → OXE / AutoRT / RT-H 铺路双模型 | [SayCan 与动作离散化](https://wikieden.github.io/reading-gemini-robotics/animations/02-saycan-rt2.gif) | GM07–GM10 | ✅ 正文（练习待作答） |
| 3 | [具身推理（ER）](https://wikieden.github.io/reading-gemini-robotics/lessons/03-embodied-reasoning.html) | ERQA 考动手前空间判断；千分位 `[y, x]` 先竖后横；俯视抓取角 $[-90^\circ, 90^\circ]$；Agentic Vision 放大指点代码读表 | [空间坐标与读表](https://wikieden.github.io/reading-gemini-robotics/animations/03-er-spatial-gauge.gif) | GM11–GM14 | ✅ 正文（练习待作答） |
| 4 | [GR 1.0 VLA：云端大脑 + 本地小脑](https://wikieden.github.io/reading-gemini-robotics/lessons/04-gr1-vla-architecture.html) | 云端蒸馏主干 <160 ms + 机载解码器 50 Hz；视野 $H \ge d + R + M$，砍前 $d$ 步再平滑；ALOHA 2 混网页赢泛化 | [异步块对齐与平滑](https://wikieden.github.io/reading-gemini-robotics/animations/04-async-chunk-blending.gif) | GM15–GM18 | ✅ 正文（练习待作答） |
| 5 | [专精与适配](https://wikieden.github.io/reading-gemini-robotics/lessons/05-specialization-adaptation.html) | 长程成功率按 $p^m$ 掉血需窄数据专精；关键点轨迹当草稿；≤100 条示范学新活；换工业臂与人形保住泛化 | [长程连乘与少样本](https://wikieden.github.io/reading-gemini-robotics/animations/05-horizon-and-fewshot.gif) | GM19–GM21 | ✅ 正文（练习待作答） |
| 6 | [先想再动：Thinking VLA](https://wikieden.github.io/reading-gemini-robotics/lessons/06-thinking-vla.html) | 内心独白把跨模态大跳拆两级；白得透明性、隐式判完与失手换手自救；按间隔复用思考平摊延迟 | [失手换手自救](https://wikieden.github.io/reading-gemini-robotics/animations/06-thinking-recovery.gif) | GM22–GM24 | ✅ 正文（练习待作答） |
| 7 | [Motion Transfer：一模型控多身](https://wikieden.github.io/reading-gemini-robotics/lessons/07-motion-transfer.html) | 裸混关节梯度相冲；MT 对齐中间交互语义，零样本跨 ALOHA / Franka / Apollo 传功；分清三档数据量边界 | [跨本体动作迁移](https://wikieden.github.io/reading-gemini-robotics/animations/07-motion-transfer.gif) | GM25–GM27 | ✅ 正文（练习待作答） |
| 8 | [ER 当 Orchestrator](https://wikieden.github.io/reading-gemini-robotics/lessons/08-er-orchestrator.html) | VLA 声明成标准函数工具；长程进度从 44% 提至 80%+；ER 2 五档视频进度、0.96s 时刻定位与流式预想 | [视频进度与时刻定位](https://wikieden.github.io/reading-gemini-robotics/animations/08-er2-video-progress.gif) | GM28–GM30 | ✅ 正文（练习待作答） |
| 9 | [On-Device 与黑盒飞轮 CLIFT](https://wikieden.github.io/reading-gemini-robotics/lessons/09-on-device.html) | Gemma 底座断网零抖动、<200 条几小时上新机身；CLIFT 局部前 30% 贴 `Advantage=True` 两轮近满分 | [CLIFT 闭环飞轮](https://wikieden.github.io/reading-gemini-robotics/animations/09-clift-flywheel.gif) | GM31–GM33 | ✅ 正文（练习待作答） |
| 10 | [GR 2：全身、灵巧手与多机协作](https://wikieden.github.io/reading-gemini-robotics/lessons/10-gr2-whole-body-multi-robot.html) | 屈膝后坐守质心；单检查点控三机身，五指拧下 92% vs 拧上 36% 漏斗差；多机语义交接；事实与推测分栏 | [全身蹲捡与双机交接](https://wikieden.github.io/reading-gemini-robotics/animations/10-whole-body-collab.gif) | GM34–GM36 | ✅ 正文（练习待作答） |
| 11 | [怎么评测通用机器人策略](https://wikieden.github.io/reading-gemini-robotics/lessons/11-evaluation-ab-and-veo.html) | 353 次才分清 60% vs 70%，同台交错防漂移；Veo 视频世界模拟器 1600+ 真机对账 $r=0.88, \text{MMRV}=0.03$ | [误差棒与 MMRV](https://wikieden.github.io/reading-gemini-robotics/animations/11-eval-ab-mmrv.gif) | GM37–GM39 | ✅ 正文（练习待作答） |
| 12 | [语义安全：ASIMOV 与机器人宪法](https://wikieden.github.io/reading-gemini-robotics/lessons/12-asimov-constitutions.html) | 医院急诊病历与改图造考题；数据归纳 + Auto-Amending 修补细微例外，对齐率 84.3% 超越手写宪法 | [自动修宪去误杀漏判](https://wikieden.github.io/reading-gemini-robotics/animations/12-asimov-amend.gif) | GM40–GM42 | ✅ 正文（练习待作答） |
| 13 | [Agentic 安全：拒绝、求助、急停](https://wikieden.github.io/reading-gemini-robotics/lessons/13-agentic-safety.html) | 六大子测试；文字 96% 落工具掉分，安全高度敏感于显式拒单 Harness；GR 2.5 推理引导与 Argon 抗越狱 99.5% | [四路安全路由实战](https://wikieden.github.io/reading-gemini-robotics/animations/13-agentic-safety-router.gif) | GM43–GM45 | ✅ 正文（练习待作答） |
| 14 | [前沿模型进场与总复盘](https://wikieden.github.io/reading-gemini-robotics/lessons/14-argon-and-recap.html) | Argon 四大角色、手腕 2cm 坐标网格直控；助推 GR 2.5 进奔驰产线 96%；离线院士 + 流式大脑 + 高频小脑三层分工 | [视觉网格与研发飞轮](https://wikieden.github.io/reading-gemini-robotics/animations/14-argon-grid-flywheel.gif) | GM46–GM48 | ✅ 正文（练习待作答） |
| 15 | [灵巧手应用与模型适配训练](https://wikieden.github.io/reading-gemini-robotics/lessons/15-dexterous-hands-and-adaptation.html) | 1D 夹爪→6D Inspire→22D Sharpa 手与对捏重定向；ER 2 视频质检与免训三件套；On-Device 2 新本体缩放与四级适配配方 | [对捏重定向与适配曲线](https://wikieden.github.io/reading-gemini-robotics/animations/15-dexterous-adaptation-lab.gif) | GM49–GM52 | ✅ 正文（练习待作答） |

## 联系与合作

欢迎来信：<wikieden@gmail.com>。可以合作的方向：

- 讲义勘误与建议
- 课程 / 企业内训
- 内容合作与转载授权
- 赞助本系列持续更新

赞助请发邮件联系。

---

本仓库由私有学习仓库里的脚本 `tools/publish-transformer/build.py` 自动生成，内容摘自讲义目录，不要直接修改这里的文件。
