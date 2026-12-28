# 领域架构插件

中文 ｜ [英文](README.md)

[![变更日志](https://img.shields.io/badge/Keep_a_Changelog-2.0.0-E05735)](CHANGELOG.md) [变更日志](CHANGELOG.md)

---

面向业务领域软件系统的插件优先架构指导包。它帮助人工智能编程智能体从业务需求走到领域模型、架构决策，并在适用时提供框架落地指导；不会把 DDD、六边形架构、洋葱架构、CQRS 或某个框架约定混成一套强制组合模型。

## 快速开始

### Codex

```bash
codex plugin marketplace add huahill/domain-architecture-skills
codex plugin add domain-architecture@huahill
```

`plugin add` 必须在市场已经添加之后才能使用。如果 Codex 提示在 `huahill` 市场中找不到插件，请先执行 `codex plugin marketplace add`，再用 `codex plugin list --marketplace huahill` 确认插件已出现。

通过 `codex plugin list` 确认插件已出现，然后直接发送：

```text
请将 $domain-architecture-workflow 用于这个业务项目。

业务目标与已知规则：
现有项目或产物：
技术约束：
是否使用 jfoundry：是 | 否 | 未决定
期望的下一步活动：
```

工作流会利用已有证据，只询问阻碍负责决策的事实，并返回适用的专业结果和供规划、实施或评审使用的 `Domain Architecture Handoff`。

如果从当前检出目录做本地开发，改用本地来源：

```bash
codex plugin marketplace add .
codex plugin add domain-architecture@huahill
```

`huahill` 市场名称只能对应一个来源。要在本地检出与 Git 来源之间切换，先移除已有市场：

```bash
codex plugin marketplace remove huahill
```

### Claude Code 与兼容的智能体

Claude Code 可以校验并安装同一个插件源码：

```bash
claude plugin validate .
claude plugin marketplace add huahill/domain-architecture-skills
claude plugin install domain-architecture@huahill
```

仓库还提供适用于兼容智能体的 [`.agents/plugins` 市场清单](.agents/plugins/marketplace.json)。`skills/` 是插件内部能力，应安装 `domain-architecture` 插件，而非单独复制技能。

## 它能做什么

端到端任务从 `domain-architecture-workflow` 开始：

```text
需求
-> 领域建模
-> 架构指导
-> 可选的 jfoundry 落地
-> 可选的 FlowKit 落地
-> Domain Architecture Handoff
-> 详细规划或用户选定的流程伴侣
```

交接会保留专业结果、决策、约束、开放问题和阻塞项，并标明最小的规划就绪增量及其下一步所有者；它是规划输入，不是详细实施计划。持久化的 `docs/domain-architecture/` 产物是目标业务项目的决策记忆：不要把专业技能教程抄进去，也不要用它替代技能本身。实施已决定的能力（例如持久化）时，即使该阶段已经 `completed`，也要重新调用对应的专业技能。工作流支持带版本的机器可读交接契约，其中包含稳定身份、修订版本、按依赖范围划分的阻塞项、产物引用、带接受证据的假设以及规划就绪元数据。Markdown 仍然是便于人工评审的投影，已有只理解文本交接的消费方仍可兼容。新的持久化交接写入 `docs/domain-architecture/handoff.json`，契约为 `1.2`；`handoff.md` 由该文件渲染，不要手工修改。不要再生成实施路线图。不要把 jfoundry 或 FlowKit 的发行版本、BOM 或 Maven 坐标抄进这些产物：项目构建文件选择版本，实施时再解析当前发行版。持久化的工作流产物位于 `docs/domain-architecture/`，独立详细计划位于其 `plans/` 子目录。

| 需求 | 入口 |
|---|---|
| 端到端的业务领域分析与交接 | `domain-architecture-workflow` |
| 有范围的战略与战术建模：业务能力、子域、限界上下文、上下文映射、现状/目标语义冲突、业务规则、生命周期和战术模式 | `domain-modeling` |
| 架构决策或边界评审 | `domain-architecture-guidance` |
| 已确认的 jfoundry 实现落地 | `using-jfoundry` |
| FlowKit 运行时、管理后台与会话故障接管接入 | `using-flowkit` |

`domain-modeling` 仅在待决策问题确实需要时启用战略建模，例如系统拆分、多团队责任归属或跨上下文语义冲突。已建立限界上下文内的增量可以只做战术建模，也可以返回轻量的 `not-applicable` 结果。战略建模描述业务问题空间，不会据此推导团队、模块、微服务、数据库、部署边界或架构风格。

## 适用范围与限制

- 核心领域建模和架构指导方法与语言、框架无关，但 Java/Kotlin 的实现指导最深入。C#/.NET、Go、Python 提供生态映射而非代码模板；`using-jfoundry` 仅适用于 Java。智能体读取技能入口和当前任务选中的参考，而不是把整个插件当作一本手册读完。技术栈确定后，后端指导和架构测试只使用该技术栈的一节，不套用其他语言的写法。
- 引入抽象前说明实际问题、隔离的变化、缺少抽象的风险和更简单的方案。六边形架构项目分别确定入站契约可复用的领域值以及驱动适配器可访问的类型。
- [表现层架构](skills/domain-architecture-guidance/references/presentation-architecture.md)适用于普通业务客户端和服务端渲染的界面，区分业务事实、可用操作、局部交互、用户确认前固定的命令意图键、安全重放边界（远端副作用 `OUTCOME_UNKNOWN` 禁止自动重放）和用户反馈，不绑定具体框架。客户端的本地业务行为确有需要时再引入后端架构模式。
- 领域建模可以区分业务能力、子域、限界上下文和上下文映射，也能表达棕地系统中的现状与目标语义。它只按当前决策所需的深度记录业务规则、生命周期转换、不变量、聚合及其他战术模式。
- 不要把 DDD、端口与适配器、CQRS、仓储或分层架构强行套到简单 CRUD、薄客户端或小脚本中。

- 多个业务能力共享进程且需要强制边界时，可使用[同进程单元边界指导](skills/domain-architecture-guidance/references/in-process-unit-boundaries.md)，明确契约暴露、调用方向、模型所有权和依赖验证。这是项目选择，不是强制模块结构。
- 架构规则的价值取决于它的证明。[架构测试指导](skills/domain-architecture-guidance/references/architecture-testing.md)要求每条规则都匹配它要保护的生产代码，并能拒绝一个反例。[六边形架构指导](skills/domain-architecture-guidance/references/hexagonal-architecture.md)要求为所有入站适配器统一记录一种入站访问策略，并说明契约词汇、共享模型与端口专属模型的归属、端口粒度和应用能力之间的协作规则。

## 进阶使用

- 只有在确认或明确要求 jfoundry 时才使用 `using-jfoundry`；框架尚未决定不会阻塞框架中立的领域建模和架构指导。其[架构落地说明](skills/using-jfoundry/references/architecture.md)保留已选架构风格，而不是替项目选择一种风格。
- 在已确认使用 jfoundry 的项目中，每一处 Java 改动都要重新调用 `using-jfoundry`。选择 Maven、持久化、消息或运行时组装只是举例，不是全部触发条件。重新调用时读取 Java 基线和这一处改动对应的一份参考；聚合持久化还要读取仓储参考，不读取该技能的其余参考。应用侧 Java 遵循所选发行版的语言基线，见 [Java 基线](skills/using-jfoundry/references/java-baseline.md)。注释风格留在业务项目自己的约定里。
- 多个业务行为共用一条规则时，[领域建模](skills/domain-modeling/references/modeling-output.md)明确谁负责定义规则、需要哪些事实、哪些行为使用它。[后端指引](skills/domain-architecture-guidance/references/backend-guidance.md#application-decisions)检查预览、命令执行、状态迁移和定时批处理的判断是否一致。对于采用 jfoundry 的项目，[实现指引](skills/using-jfoundry/references/architecture.md#application-decisions-and-reusable-rules)说明何时复用框架能力、何时保留局部判断，并将高风险决策关联到具体验证用例。
- 涉及共享规则或架构调整时，[规划与评审](skills/domain-architecture-workflow/references/implementation-planning.md#verifying-shared-rules-and-architecture-changes)将已确认的决策与调用入口、测试及实际结果关联起来，分别标明缺失的验证证据和待完成的独立审查。
- 对于聚合生命周期，[jfoundry 指引](skills/using-jfoundry/references/architecture.md#lifecycle-transitions)会核对所选版本的状态机与规约能力，明确转换规则由聚合维护，并检查延迟回调和并发命令。
- 实施聚合持久化前，`using-jfoundry` 要求完成项目局部的 **Aggregate Persistence Preflight**，并建立仓储语义架构规则。该预检把聚合生命周期仓储与非聚合的读取、存储、CAS、租约和历史契约区分开；参见[持久化指导](skills/using-jfoundry/references/persistence-data-mappers.md)、[仓储契约](skills/using-jfoundry/references/repository-and-read-contracts.md)和[测试指导](skills/using-jfoundry/references/testing.md)。
- 对于命令幂等与内嵌工作流，`using-jfoundry` 指导应用层显式使用 `IdempotencyExecutor`（模式 A 本地事务共享连接联合提交/回滚与模式 B 事务外远端副作用、`OUTCOME_UNKNOWN` 禁止自动重放及可选 `IdempotencyReconciler`）、由业务迁移管理的 SQL 模板、RFC 9457 `409` Problem Details 映射，以及 Spring Boot、Quarkus 与 Helidon MP 三运行时的启动期快速失败配置校验；见[命令幂等](skills/using-jfoundry/references/idempotency.md)与[工作流](skills/using-jfoundry/references/workflow.md)。
- `using-flowkit` 按需选择能力形态（纯前台 `runtime`、单副本管理后台 `admin`、多副本 `failover-redis` 或前后台共存 `COEXIST`），并按所选发行版的[运行时指引](skills/using-flowkit/references/spring-boot-runtime.md)核对宿主应用的 Spring Boot 兼容性。宿主应用管理 Spring Boot，FlowKit 统一 Vaadin 版本。
- 业务管理页面使用 FlowKit 的共享页面模式与 Vaadin 的 Aura 主题，并严格遵守零 Lumo 规则（仅使用 Aura 原生变体和 `--vaadin-*` 令牌），不另选外观，不为业务模块添加 CSS，也不用手搭布局替换共享模式。独立或同进程并存的嵌入式业务前台通过 `@Route(autoLayout = false)` 显式退出后台壳层，在 Spring Boot AOT 下使用 `@FlowRoutePrototype` 装配，并在样式作用域、同域 Cookie 与会话范围（`SessionScopeMatcher`）及生产前端锚点上保持隔离；有状态 Flow 视图同时遵守 `FlowBeanResolver`、`transient` 与 `StateNode` 敏感态安全清单。见[首次使用](skills/using-flowkit/references/first-use.md)、[壳层边界](skills/using-flowkit/references/shell-boundaries.md)、[页面交互](skills/using-flowkit/references/page-interactions.md)、[Spring Boot 运行时](skills/using-flowkit/references/spring-boot-runtime.md)与[会话故障接管](skills/using-flowkit/references/session-failover.md)。
- Superpowers、SpecKit、OpenSpec 等流程伴侣是可选且由用户选择的。它们拥有自身的规格、规划、任务、实施、评审、文件和命令；本插件拥有专业结果和交接。[首次使用指南](skills/domain-architecture-workflow/references/first-use.md)定义了输入、责任归属、状态和返回规则。
- 结构化交接契约以增量方式加入，不改变专业结果的所有权，也不要求工作流引擎。仓库在 `scripts/` 中提供基于标准库的交接校验、阻塞项解决后生成新修订版本，以及摘要/完整 Markdown 投影工具；数据库持久化和分布式恢复仍不在当前阶段。当前契约见 [handoff-contract.md](skills/domain-architecture-workflow/references/handoff-contract.md)，其 JSON Schema 见[这里](schemas/domain-architecture-handoff.schema.json)。
- 交接消费方可以请求摘要或完整投影。持久化产物可以声明敏感性分类和脱敏要求；流程伴侣消费契约和引用，但仍然拥有自己的规划与执行状态。
- 已选择的架构风格保留自身约束。聚合仓储、适配器词汇、集成契约和可靠消息应遵循[架构约束](skills/domain-architecture-guidance/references/architecture-constraints.md)及适用的专业参考资料；插件不会根据包名或可用框架能力推断这些选择。

## 资料来源策略

架构指导把资料分为三层：

- 基础来源：Eric Evans 用于 DDD，Alistair Cockburn 用于 Hexagonal Architecture，Martin Fowler 用于企业应用模式和 CQRS 讨论，Greg Young 用于 CQRS，Jeffrey Palermo 用于 Onion Architecture，Clean Architecture 只谨慎用于依赖方向综合。
- 广泛使用的实现指导：jMolecules、Microsoft .NET 架构指导、Spring Modulith、ArchUnit、ArchUnitNET、microservices.io。
- 带个人观点的综合模型和示例：可以参考，但不能作为权威标准。

这个插件区分 DDD 建模概念、架构风格约束和框架约定，不会把 DDD、分层架构、洋葱架构、六边形架构、CQRS 和事件溯源表述成一个标准架构。

## 仓库结构

```text
.codex-plugin/
  plugin.json
.claude-plugin/
  marketplace.json
  plugin.json
.agents/plugins/
  marketplace.json
schemas/
scripts/
skills/
  domain-architecture-workflow/
  domain-modeling/
  domain-architecture-guidance/
  using-jfoundry/
  using-flowkit/
```

## 更新

本地开发时，保持目标智能体的市场源指向本仓库即可。修改插件元数据后，在目标智能体中重新安装或更新插件，让它刷新缓存。

Codex 与 Claude 清单共享同一个 SemVer 发布版本。向后兼容的新能力递增 `MINOR`，兼容性修复递增 `PATCH`；`1.0.0` 之后的不兼容公共契约变更递增 `MAJOR`，`1.0.0` 之前则递增下一个 `MINOR`。发布标签采用 `v<版本号>` 格式，例如 `v0.12.2`，不含插件名和 Codex 构建元数据。

Codex 的 `.codex-plugin/plugin.json` 会在发布版本后追加 `+codex.<cachebuster>`。当插件内容或元数据变化并需要使 Codex 缓存失效时，只刷新该后缀；不要仅为刷新缓存而递增发布版本。之后从 `domain-architecture@huahill` 重新安装。

## 设计原则

用架构模式保护业务含义和变化边界，不要把它们当成装饰性目录结构。
