# 参考来源与设计含义

个人 Agent 项目的研究依据。每条记录来源的可靠程度，以及它对设计的具体约束。

阅读深度说明：标 ★ 的读过项目页或 README 全文；其余只读过摘要，引用具体数字前需回原文核对。

## 总框架

| 来源 | 类型 | 对设计的含义 |
|---|---|---|
| ★ [Always-On Personal Intelligence: A Roadmap Towards Continuing, Self-Evolving Loops](https://always-on-intelligence.github.io/)（NTU S-Lab 等，2026-11，Preprints.org 预印本，未经同行评审） | 综述 + 路线图，盘点 119 个系统 | 采用其 Sensing / Memory / Action 三模块和 L0–L5 分级作为本项目的坐标系。[阅读清单](https://github.com/Always-On-Intelligence/awesome-always-on-personal-intelligence) 是后续找论文的入口 |
| [Personal LLM Agents: Insights and Survey](https://arxiv.org/abs/2401.05459)（清华 AIR 等，2024） | 综述 | 个人 Agent 的奠基综述，能力 / 效率 / 安全三轴。[论文列表](https://github.com/MobileLLM/Personal_LLM_Agents_Survey) |

### L0–L5 分级（摘自 Always-On 综述）

| 级别 | 名称 | 新增能力 |
|---|---|---|
| L0 | Session local | 单次会话内响应，跨会话不保留 |
| L1 | Retained state | 一次会话写入的记忆，后续会话可读 |
| L2 | State-guided decision | 已存记录改变之后的感知或行动决策；仍只按请求行动。**用户设定的定时或条件触发仍属 L2** |
| L3 | Unrequested action | 自行决定是否、何时行动，"等待"是选项之一。第一个 always-on 级别 |
| L4 | Attributed outcomes | 把事后到达的结果证据关联回当初的决策，用于检查和纠正 |
| L5 | Governed revision | 只在用户设定的边界内修改自身机制 |

综述对现有产品的定级：OpenClaw、Hermes Agent、ChatGPT Dots、LangChain EAIA 为 L4；Claude Duet、Pixel Magic Cue、Alexa+ 为 L3；Siri 对话回忆为 L1。

### 六条通道（难度由综述给出）

| 通道 | 信息流 | 难度 |
|---|---|---|
| S→A | 当前情境驱动行动 | 基础 |
| S→M | 观察写入或更新记忆 | 中 |
| M→A | 个人信息和未完成承诺驱动行动 | 中 |
| A→S | 行动计划指导感知去检查什么 | 中 |
| M→S | 记忆指导感知观察什么、如何解读 | 高 |
| A→M | 行动结果回写任务历史 | 高 |

综述统计：40 个系统里 37 个有 M→A，只有 17 个有 M→S；25 个把行动记录写回记忆，其中只有 15 个保留了结果。

## 主动性：何时开口

| 来源 | 类型 | 对设计的含义 |
|---|---|---|
| ★ [When Should the Agent Speak? A Survey of Intervention Timing for Always-On AI Assistants](https://openreview.net/forum?id=b0yKEdAXEr)（Tao An，TMLR 2026，同行评审）及其 [领域地图](https://github.com/tao-hpu/awesome-proactive-agents) | 综述 | 介入 = 不确定下的决策：预期收益减打扰成本超过阈值才开口。"等待"是有价值的显式动作。跨用户的可打扰模型不如瞎猜，所以阈值必须按个人学。两小时内已有 8 条通知后，用户对新通知的好感减半以上，所以要有冷却。单看接受率可被刷，必须同时追踪误报 |
| [Foundations of Proactive Agents: Principles, Technical Layers, and Proactivity-Gym](https://arxiv.org/abs/2609.37267)（2026-09，预印本） | 框架 + 测试床 | 3T 原则：任务能力、时间分配、信任。30 人实验：时机错了，即使结果正确，信任也大幅下降；用户偏好"空闲时把活干完"而非被打断 |
| [ContextAgent](https://arxiv.org/abs/2505.14668)、[ProAgentBench](https://arxiv.org/abs/2602.04482) | 系统 / 基准 | 把"何时"与"说什么"分开评测；低于分数阈值保持沉默 |
| [Introducing ambient agents](https://www.langchain.com/blog/introducing-ambient-agents)（LangChain，工程博客）；[agents-from-scratch](https://github.com/langchain-ai/agents-from-scratch) | 工程实践 | 三种触达模式 notify / question / review，以及 ignore / notify / respond 三桶分流。EAIA 内部用了六个月后开源，是可直接阅读的参考实现 |

## 记忆与持久状态

| 来源 | 类型 | 对设计的含义 |
|---|---|---|
| [Always-On Agents: A Survey of Persistent Memory, State, and Governance in LLM Agents](https://arxiv.org/abs/2606.30306)（2026-06，预印本，435 篇文献） | 综述 | 持久状态不只是"记忆"，还包括任务台账、权限、承诺、触发条件、审计记录、已对外生效的动作。每项状态有六个诊断轴：权限来源、范围、可变性、出处、可恢复性、可执行性。文献重积累和检索，轻治理、恢复和放弃 |
| [LongMemEval](https://arxiv.org/abs/2410.10813) | 基准 | 五项能力：信息抽取、跨会话推理、时间推理、知识更新、拒答。可直接当记忆模块的验收清单 |
| [Stale, Misattributed, or Late](https://arxiv.org/abs/2610.10265) 等过期记忆研究 | 论文 | 过期和错误记忆是未解问题：高相关的自信错误逃得过衰减式清理。Always-On 综述称之为"记忆陷阱" |

## 语音回路

| 来源 | 类型 | 对设计的含义 |
|---|---|---|
| [Evaluating Real-Time Voice Agents: A Survey from Component Quality to Grounded Outcomes](https://arxiv.org/abs/2609.30798)（2026-09，预印本，136 篇文献） | 综述 | 提出 TRG 报告标准：时机、打断后恢复、有外部状态佐证的结果。案例：工具选择 F1 为 82.5%，精确调用成功率只有 33.0%。结论：语音下的工具调用必须用外部状态校验 |
| [A Survey of Full-Duplex Spoken Dialogue Systems](https://arxiv.org/abs/2606.19453)；[Full-Duplex-Bench](https://github.com/DanielLin94144/Full-Duplex-Bench)；[Awesome-Full-Duplex-SDM](https://github.com/Ruiqi-Yan/Awesome-Full-Duplex-SDM) | 综述 / 基准 | FDB-v3 专测犹豫、通话中打断、恢复场景下的工具调用，可借其用例设计 M0 验证 |
| [GPT-Live-1 in the API](https://openai.com/index/introducing-gpt-live-1-in-the-api/)（OpenAI 官方） | 官方文档 | 语音层 $0.05/分钟，推理和工具调用委托给后端模型或自有 harness。官方页未列支持语言 |

## 设备操作

| 来源 | 类型 | 对设计的含义 |
|---|---|---|
| [A3: Android Agent Arena](https://arxiv.org/abs/2501.01149) | 基准 | 作者明确表示 iOS 因系统策略禁止虚拟化和程序化控制，移植基本无解。印证"iPhone 上不做界面级操作"的判断 |
| [LLM-Powered GUI Agents in Phone Automation](https://arxiv.org/abs/2504.19838)；[MobileWorld](https://arxiv.org/abs/2512.19432) | 综述 / 基准 | AndroidWorld 最高成功率已超 90%，接近饱和。Android 备机路线技术上成熟 |
| [iOS 26.2 日本区侧边键](https://www.macrumors.com/2025/11/17/ios-26-2-iphone-users-japan-siri/)（媒体对 Apple 开发者文档的报道） | 平台能力 | 需 `com.apple.developer.side-button-access.allow` entitlement、日区账号且人在日本 |

## 同类产品的架构参考

| 来源 | 对设计的含义 |
|---|---|
| [DeepSeek dsh-superagent](https://www.marktechpost.com/2026/11/01/deepseek-dsh-superagent-router-worker-coding-agent/)（MIT 开源，研究原型） | Trigger 取代 prompt；规则快路径 + 模型慢路径两层过滤；默认 observe 模式只记录不执行 |
| [OpenAI Dots](https://techcrunch.com/2026/10/26/how-openai-turned-its-coding-tools-into-dots-an-always-on-personal-assistant/)；[主动 Agent 横评](https://pinggy.io/blog/proactive_ai_agents_compared/) | 有定时和自唤醒，没有事件触发；后台扫描只读 |
