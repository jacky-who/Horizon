---
layout: default
title: "Horizon Summary: 2026-12-15 (ZH)"
date: 2026-12-15
lang: zh
---

{% raw %}
> 从 32 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [DeepSeek-v4.1-Flash-1214 发布：代理编码基准领先](#item-tech-news-1) ⭐️ 8.4/10
2. [OpenAI 展示语音免手操作电脑的 Skydive](#item-tech-news-2) ⭐️ 8.0/10
3. [美国安全公司 Kryptos Logic 被曝为 Predator 间谍软件提供代码](#item-tech-news-3) ⭐️ 8.0/10
4. [Google Antigravity CLI 被指 3.5 小时写入 287 GB](#item-tech-news-4) ⭐️ 8.0/10
5. [反对 H.R. 1130：开放模型不该强制身份验证](#item-tech-news-5) ⭐️ 8.0/10
6. [Google 推出 Gemini Agent，限四国个人账户免费使用](#item-tech-news-6) ⭐️ 7.0/10
7. [GPUI Kit 1.0 发布：基于 Zed GPUI 的 Rust 原生 UI 工具包](#item-tech-news-7) ⭐️ 7.0/10
8. [HashiCorp HCP Terraform 周末持续宕机，恢复需客户手动重新启用](#item-tech-news-8) ⭐️ 7.0/10

**全球芯片**
1. [荷兰首相拟在 G20 向特朗普交涉涉及 ASML 对华销售的美国出口管制](#item-chip-news-1) ⭐️ 8.0/10

**科技博客**
1. [编译式推理：把请求变成可自检程序](#item-tech-blog-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [DeepSeek-v4.1-Flash-1214 发布：代理编码基准领先](https://api-docs.deepseek.com/zh-cn/updates/) ⭐️ 8.4/10

据 DeepSeek API 文档更新页 12 月 14 日条目，DeepSeek 发布了新模型 DeepSeek-v4.1-Flash-1214。社区转述的基准表显示，其在 SWE-sweep 上得 13.1%，高于 GPT-6.2 Sol 的 11.6%、MiniMax M4 的 3.9% 与 Claude Opus 5.5 的 3.6%；在 Terminal-Bench 4.1 上则落后于 Kimi K3.1 Pro 的 68.2%。以上分数来自论坛用户的转贴，官方技术细节与完整评测条件尚未在页面中给出。

hackernews · dares2573 · 12月14日 12:40 · [社区讨论](https://news.ycombinator.com/item?id=50889013)

**「前期版本与评测背景」** DeepSeek 此前已发布 V4.1-Flash 及 V4.1-Flash-1017，本次 1214 版本是在此基础上的升级，官方称系统性解决了前代的关键短板，重点增强智能体能力并加快任务完成。另据 Artificial Analysis 介绍，社区讨论中引用的 Terminal-Bench 4.1 由 Laude Institute 与斯坦福研究者等构建，66 项任务覆盖软件、机器学习、科学、运维、安全、硬件与媒体；因此它与 SWE-sweep 这类软件工程修复评测衡量的并不是同一类能力。

**「影响」** 有用户称自 10 月启用旧版 v4.1-Flash 后，通过 OpenRouter 接入 Claude Code 的账单成本大幅下降而 token 用量上升，若这一性价比延续，预算敏感的开发团队可先小范围替换日常编码代理并核对实际计费。

**「社区讨论」** 有评论者认为 DeepSeek 比 GLM、Kimi 更“实在”，后者在基准上表现不错却存在思维循环和非英语小语种支持弱的问题；另一用户把该模型与 Gemini-4-Neon 放在同一套药物化学任务上比较，称二者均能完成抽取与构效分析，而 Neon 作图更好。这些均为个人使用体验，而非独立评测。

<details><summary>参考链接</summary>
<ul>
<li>DeepSeek on X: &quot;🚀 DeepSeek-V4.1-Flash-1214 is here! More autonomy. Less effort. Now live across Web, App &amp; API, with stronger agentic capabilities and faster task completion. API calls remain unchanged. V4.1-Flash-1214 systematically addresses key limitations of its predecessor and dramatically… / X</li>
<li>deepseek-ai/DeepSeek-V4.1-Flash-1214 · Hugging Face</li>
<li><a href="https://artificialanalysis.ai/evaluations/terminalbench-4-1">Terminal-Bench 4.1 Benchmark | Artificial Analysis</a></li>

</ul>
</details>

**标签**: `#LLM release`, `#AI coding agents`, `#benchmarks`, `#inference cost`, `#model comparison`

---

<a id="item-tech-news-2"></a>
### [OpenAI 展示语音免手操作电脑的 Skydive](https://openai.com/index/meet-skydive/) ⭐️ 8.0/10

OpenAI 公布了名为 Skydive 的免手操作电脑交互演示，用户可推开键盘、合上笔记本后完全以语音驱动桌面。该消息在 Hacker News 获得 925 分、867 条评论，但公开材料未提供产品架构、可用性或基准测试数据。讨论集中在其与电影《Her》式交互的相似性，以及对语音精度和信任的疑虑。

hackernews · OpenAI News · 12月14日 19:02 · [社区讨论](https://news.ycombinator.com/item?id=50895017)

**「背景」** OpenAI 此前已分别提供让 AI 操作电脑的产品和语音交互功能。据 TechCrunch 报道，Skydive 的主要进展在于以低延迟把两者结合起来，并配套一套能同步跟进的安全机制。OpenAI 官方页面则说明，Skydive 可让 ChatGPT 实时“看到”并操作你的 Mac，接受键入或语音指令，并允许用户在它执行过程中进行引导。

**「影响与风险」** 对开发者而言，Skydive 的实时屏幕画面与麦克风音频采集意味着部署前必须评估隐私与合规边界：语音模式能“看到”屏幕内容，若用于办公环境，敏感信息可能进入模型上下文。同时，语音替代键鼠在需要精确操作的任务上仍不如键盘可靠，团队引入时应限定在检索、导航等低精度场景，并保留手动接管手段。

**「社区讨论」** 多位评论者认为键盘输入仍比语音精确，并指出演示缺少真实创作过程中的犹豫与试错。也有人担心把机器控制权交给私营公司会带来依赖、隐私与安全风险，并提到使用额度限制会引发对着 AI 说话的表演焦虑。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/">OpenAI&#x27;s Skydive offers high-speed voice-controlled computer ...</a></li>
<li><a href="https://openai.com/index/meet-skydive/">Meet Skydive - OpenAI</a></li>
<li>Skydive - ChatGPT Learn</li>
<li>OpenAI&#x27;s Skydive offers high-speed voice-controlled computer use</li>

</ul>
</details>

**标签**: `#OpenAI`, `#voice computing`, `#human-computer interaction`, `#AI interfaces`, `#developer tools`

---

<a id="item-tech-news-3"></a>
### [美国安全公司 Kryptos Logic 被曝为 Predator 间谍软件提供代码](https://www.lighthousereports.com/investigation/hidden-exploits/) ⭐️ 8.0/10

Lighthouse Reports 的一项调查称，美国网络安全公司 Kryptos Logic 向 Intellexa 提供了支撑 Predator 间谍软件的代码。评论者引用了 Amnesty International 的技术分析，并讨论零日漏洞销售的出口管制问题。报道未说明相关监管机构或涉事公司是否已作出回应。

hackernews · bhrlady · 12月14日 17:30 · [社区讨论](https://news.ycombinator.com/item?id=50893491)

**「背景」** Predator 是 Intellexa 联盟开发的商用手机间谍软件，其入侵高度依赖针对主流软件的零日漏洞利用链。大赦国际安全实验室与 Lighthouse Reports 依据文件证据及技术分析指出，美国安全公司 Kryptos Logic 在至少 2021 至 2024 年间持续向 Intellexa 提供此类漏洞利用代码。

**「社区讨论」** 评论者关注美国对出售利用未公开漏洞的软件有何法律限制，并追问执法力度是否充足；有人担忧能开发此类工具的人正在增多。上述均为社区观点，并非已核实事实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.amnesty.org/en/latest/news/2026/12/spyware-supply-chain-abuses/">Amnesty: US and UK firms linked to spyware human rights abuses</a></li>
<li><a href="https://securitylab.amnesty.org/latest/2026/12/the-spyware-supply-chain-behind-intellexas-zero-day-arsenal/">The Spyware Supply Chain: behind Intellexa’s zero-day arsenal</a></li>
<li><a href="https://thehackernews.com/2026/12/researchers-identify-kryptos-logic-as.html">Researchers Identify Kryptos Logic as Supplier of Zero-Days ...</a></li>

</ul>
</details>

**标签**: `#security`, `#spyware`, `#zero-day exploits`, `#export controls`, `#surveillance`

---

<a id="item-tech-news-4"></a>
### [Google Antigravity CLI 被指 3.5 小时写入 287 GB](https://github.com/google-antigravity/antigravity-cli/issues/1641) ⭐️ 8.0/10

GitHub 上一份针对 Google Antigravity CLI 的 issue 记录了异常磁盘写入：一个约 25 MB 的后台任务日志，在约 3.5 小时内伴随产生 287 GB 写入量。该报告来自用户而非厂商确认，未给出根因或修复时间表，讨论将其归为 AI 编码代理的可靠性缺陷，并担忧对 SSD 寿命的实际影响。

hackernews · paulgdp · 12月14日 10:40 · [社区讨论](https://news.ycombinator.com/item?id=50888073)

**「背景」** Antigravity 是 Google 推出的 AI 编码代理工具，同时提供 CLI 和 GUI 形态。正常情况下，后台任务日志的大小应与其产生的磁盘 I/O 大致相当；一旦程序反复重写或复制同一文件，实际写入量就会远超日志体积。

**「影响」** 受影响的是在本地或虚拟机中运行 Antigravity 的开发者：持续高写入会加速消费级 NVMe SSD 的磨损，并使虚拟化环境的磁盘驱动 CPU 占用出现尖峰。在厂商修复前，监控自身磁盘写入量是可行的自查手段。

**「社区讨论」** 多名评论者报告了类似经历：有人称 GUI 版 Antigravity 每天写入约 25 GB、并随运行时长增加而上升，担心廉价 NVMe 硬盘撑不过五年；也有人贴出 OpenAI Codex 仓库中的同类 issue 及 SSD 磨损估算作为参照。这些均为用户个体经验，尚不构成对问题范围的独立验证。

**标签**: `#AI coding agents`, `#developer tools`, `#storage I/O`, `#SSD wear`, `#software reliability`

---

<a id="item-tech-news-5"></a>
### [反对 H.R. 1130：开放模型不该强制身份验证](https://osaidefense.org/campaigns/stop-the-trace-act/) ⭐️ 8.0/10

OSAI Defense 发起请愿，反对 H.R. 1130（TRACE Act）要求访问开放 AI 模型前进行身份验证。该运动在 Hacker News 引发大量讨论，焦点集中在开源模型的分发、开发者日常调用与自托管是否会因此受阻。评论者还引用法案文本指出，“derived from” 将微调、蒸馏、合并、量化等修改权重的行为一并纳入，可能直接影响常规开发流程。

hackernews · bilsbie · 12月14日 16:32 · [社区讨论](https://news.ycombinator.com/item?id=50892409)

**「背景」** 《TRACE 法案》（H.R. 11301）由众议员 Josh Gottheimer 与 John Moolenaar 提出，属两党共同提案，要求商务部制定并执行规则，对访问“强大”基础模型者进行身份核验，以追踪可能被滥用的使用者。该法案的“派生模型”定义涵盖通过微调、蒸馏、合并或量化等修改权重所产生的一切模型，因此社区讨论认为其影响会超出单一推理 API，延伸至自托管与二次开发流程。

**「对平台与开发者的直接影响」** 若按现有文本实施，Hugging Face、GitHub 等平台在提供受涵盖模型权重前须收集姓名和电话号码，上传者还需提供政府身份证件；社区发布的微调、蒸馏、合并和量化版本同样被“衍生自”定义覆盖。这会使常见的二次分发与自托管流程增加身份核验环节，开发者需评估合规成本及替代访问路径。

**「社区讨论」** 有评论者认为立法者误判了攻击方式：攻击者多靠窃取凭证和他人算力，而非自己付费运行模型，身份检查难以奏效。也有人质疑单边限制的实际效力，认为模型与训练硬件可在美国境外提供，相关规则难以约束全球。另有用户从更广的隐私趋势出发，反对人脸扫描等强制验证成为使用服务的前提。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.congress.gov/119/bills/hr11301/BILLS-119hr11301ih.pdf">H. R. 11301 - Congress.gov</a></li>
<li><a href="https://www.semafor.com/article/12/09/2026/bipartisan-duo-wants-to-trace-ai-model-use">Bipartisan duo wants to trace AI model use | Semafor</a></li>
<li><a href="https://cryptobriefing.com/trace-act-open-source-ai-identity-verification/">Gottheimer and Moolenaar introduce TRACE Act to require ...</a></li>
<li><a href="https://letsdatascience.com/blog/congress-wants-id-checks-chinese-ai-downloads-quantized-copies">TRACE Act: ID Checks for Chinese AI Model Downloads on ...</a></li>
<li><a href="https://kyc-chain.com/insight/trace-act-kyc-for-ai-model-platforms/">Proposed TRACE Act: KYC for AI Model Platforms | KYC-Chain</a></li>

</ul>
</details>

**标签**: `#AI regulation`, `#open models`, `#privacy`, `#open source`, `#AI policy`

---

<a id="item-tech-news-6"></a>
### [Google 推出 Gemini Agent，限四国个人账户免费使用](https://gemini.google/overview/agent/) ⭐️ 7.0/10

Google 发布 Gemini Agent，一个可自主执行任务的 AI 代理，覆盖移动端、网页和桌面端。该功能面向美国、加拿大、澳大利亚和韩国 18 岁以上、持有个人 Google 账户的用户免费推出。非上述地区的访问者会被重定向到普通 Gemini 页面，说明上线范围仍受地域限制。

hackernews · asdfologist · 12月14日 17:12 · [社区讨论](https://news.ycombinator.com/item?id=50893169)

**「背景」** Google 近年持续在 Gemini 品牌下调整助手产品的形态与命名，并逐步从对话式问答转向能主动执行任务的代理能力。此次发布的 Gemini agent 被定位为可跨移动端、网页和桌面端接入个人 Google 账户的主动型助手，相比以往的 Gemini 聊天界面更强调代为操作，但当前覆盖范围仍限于四个国家的成年个人账户用户。

**「影响」** 对受限地区之外的用户，链接不会显示 Agent 功能，实际可用性取决于所在地和账户类型。评论指出单个 Google 账户无法同时接入多个 Gmail、日历或 Drive 账户，多账户用户可能因此继续使用其他工具。

**「社区讨论」** 有评论批评 Google 频繁更名产品，认为这削弱了采用意愿，甚至影响其对 Gemini API 稳定性的信心；也有人表示，在代理以本人名义自主操作、且需要高度敏感权限的情况下，仍难以建立信任。另有用户指出多账户支持缺失是其选择其他产品的原因。

<details><summary>参考链接</summary>
<ul>
<li>Google introduces the new proactive Gemini agent</li>
<li>Google launches Gemini agent for personal use in four countries | LDS</li>

</ul>
</details>

**标签**: `#AI agents`, `#Google Gemini`, `#autonomous agents`, `#LLM products`, `#product launch`

---

<a id="item-tech-news-7"></a>
### [GPUI Kit 1.0 发布：基于 Zed GPUI 的 Rust 原生 UI 工具包](https://github.com/longbridge/gpui-kit/releases/tag/v1.0.0) ⭐️ 7.0/10

GPUI Kit 发布 1.0.0 版本，为基于 Zed 的 GPUI 框架构建原生 Rust 桌面应用提供更高层级的工具包，并直接纳入官方 GPUI 库。开发者 Swalden123 表示自己已在 GPUI 之上构建 mallet.build，将改用该工具包替代大量手动实现。目前公开信息主要来自发布页，具体 API 范围与平台兼容性尚未在可用材料中说明。

hackernews · twoquestions · 12月14日 14:04 · [社区讨论](https://news.ycombinator.com/item?id=50890140)

**「背景」** GPUI 是 Zed 编辑器自研的 Rust 原生 GUI 框架，gpui-kit 在其之上提供更高层封装。此前 gpui-kit 0.12 版本将 WebAssembly 仅定位为在线演示用途，社区因此关注 1.0 直接引入官方 GPUI 库后，其 WebAssembly 定位是否改变。

**「对开发者的影响」** 对于已经在 GPUI 上自行搭建组件的团队，采用 1.0 可省去重复开发：其提供 75+ 有文档的组件与基础件，并包含 WebAssembly 支持、AccessKit 可访问性以及 UI 集成测试能力。不过 WebAssembly 的实际定位仍有待澄清——有社区成员指出 0.12 版仅将其用于在线演示，而 1.0 直接引入官方 GPUI 后是否放宽生产环境限制，目前尚无明确说明。

**「社区讨论」** 有评论者比较了 Rust 跨平台 UI 的不同路线：Rust 核心加 Tauri/JavaScript 浏览器界面便于接入现有 Web 生态和可访问性，但需要较大的 Web 运行时；Crux 则用 Rust 核心与视图模型驱动原生 SwiftUI/Compose。另有评论追问，1.0 直接纳入官方 GPUI 后，是否改变此前把 WebAssembly 视为仅适合演示、不推荐用于生产的定位。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://gpui-kit.com/">GPUI Kit</a></li>
<li><a href="https://github.com/longbridge/gpui-kit?ref=explainx">GitHub - longbridge/gpui-kit at explainx</a></li>

</ul>
</details>

**标签**: `#rust`, `#gpui`, `#developer tools`, `#cross-platform UI`, `#open source`

---

<a id="item-tech-news-8"></a>
### [HashiCorp HCP Terraform 周末持续宕机，恢复需客户手动重新启用](https://status.hashicorp.com/) ⭐️ 7.0/10

HashiCorp 的 HCP Terraform（原 Terraform Cloud/Terraform SaaS）在周末期间持续不可用，状态页周一更新称正在筹备恢复，预计美东时间周一晚 8 点前完成，且客户需要执行一个重新启用步骤。更新还提到，此前点击订阅更新的用户并未收到通知邮件。故障原因与受影响范围尚未公布。

hackernews · Atreiden · 12月14日 12:58 · [社区讨论](https://news.ycombinator.com/item?id=50889233)

**「背景」** 这次停服源于 12 月 9 日发布的 HCSEC-2026-64 安全公告：HCP Terraform 环境中发现未经授权的访问，HashiCorp 随即暂停全部服务，并确认少数客户受影响、已直接通知。此后官方在状态页持续更新“安全加固进行中”，直至本次给出 12 月 14 日（周一）美东晚 8 点的恢复预期。

**「影响与应对」** 控制平面不可用期间，Terraform 在 CI/CD 中的步骤会直接失败，依赖托管状态与远端执行的基础设施团队因此无法通过原流程变更配置或完成部署。有用户指出迁移状态存储到 S3 兼容后端（如 Cloudflare R2）可移除对 app.terraform.io 的运行时依赖，但 outage 期间能否完成迁移本身受限于平台不可访问。评论还提到恢复可能需客户重新启用步骤，实际恢复节奏并非完全自动。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://status.hashicorp.com/">HashiCorp Services Status</a></li>
<li><a href="https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W">HashiCorp has identified unauthorized access within the HCP ...</a></li>
<li><a href="https://agentbeam.com/blog/hashicorp-hcp-terraform-suspended-hcsec-2026-64-december-2026">HCP Terraform Down? HCSEC-2026-64 Update | Beam</a></li>
<li>HashiCorp suspends HCP Terraform after finding unauthorized access</li>
<li>HashiCorp HCP Terraform Still Down After the Weekend: Incident Overview and Impact Analysis - KongchangAI</li>
<li>ci: Cloudflare + Grafana Terraform CD red — HCP Terraform Cloud (app.terraform.io) major outage · Issue #3037 · wifihaven/wifihaven · GitHub</li>

</ul>
</details>

**标签**: `#infrastructure-as-code`, `#terraform`, `#cloud-outage`, `#devops`, `#ci-cd`

---

## 全球芯片

<a id="item-chip-news-1"></a>
### [荷兰首相拟在 G20 向特朗普交涉涉及 ASML 对华销售的美国出口管制](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b20843e93954f10b1f60f67a8965249&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fasml-a-company-crucial-to-nvidia-s-ai-chips-is-caught-in-an-export-controls-dispute-heading-to-trump-s-g20%2far-AA2jwjDm&amp;c=2205622479380100287&amp;mkt=en-us) ⭐️ 8.0/10

荷兰首相罗布·耶滕计划在迈阿密举行的 G20 峰会上向美国总统特朗普提出交涉，针对拟议中的美国出口管制措施，因为该措施将影响 ASML 的对华销售。报道没有披露拟议管制的具体条款、适用范围或生效时间，也没有说明荷方希望美方作出何种调整。ASML 是关键的光刻设备供应商，其设备用于支撑英伟达等 AI 芯片所需的先进制程产能。

rss · Bing News - NVIDIA and China · 12月14日 06:32

**「背景」** 荷兰首相罗布·耶滕（Rob Jetten）此前已在 12 月 2 日公开称，这项可能限制 ASML 向中国出口芯片制造设备的美国拟议法案「极不明智」。该法案尚未成为正式生效的规则，目前仍处于美国立法提案阶段，具体条款、适用范围与生效时间均未在现有材料中说明。耶滕将于迈阿密 G20 期间当面向特朗普提出这一议题，说明荷兰政府试图在规则落地前进行干预。

**「影响」** 如果这项拟议管制按目前方向推进，ASML 对华销售可能面临新的许可或出口限制，进而影响中国晶圆厂获取先进光刻设备的节奏。但报道没有给出条款细节与生效日期，因此实际受限范围和出货影响仍不确定。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.usnews.com/news/world/articles/2026-12-02/dutch-pm-calls-proposed-us-curbs-on-chipmaking-exports-to-china-extremely-unwise">Dutch PM Calls Proposed US Curbs on Chipmaking Exports to ...</a></li>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-02/dutch-premier-calls-proposed-us-export-curbs-on-asml-extremely-unwise">Dutch Premier Criticizes US Export Curbs on ASML Sales to ...</a></li>

</ul>
</details>

**标签**: `#对华出口管制`, `#ASML`, `#英伟达`, `#AI 算力`, `#中美芯片合作`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [编译式推理：把请求变成可自检程序](https://huggingface.co/blog/ibm-research/programmatic-inference) ⭐️ 8.0/10

rss · Hugging Face Blog · 12月14日 21:49

**「背景」** 语言模型常能把握请求主旨，却漏掉可检查的硬性要求——字数超限、顺序错误、表格合计不符。以往检测与纠正这些错误要靠应用或代理框架事后处理：检查答案，再决定如何重试或改写。

**「方案」** IBM Research 提出 Programmatic Inference（ProgInf）：一个经训练的 Program Generator 把请求编译成针对性的 Mellea Python 程序，另一个 Executor 用未加适配器的 Granite 4.1 基座模型执行程序中的模型调用。生成器学会把请求显式或隐含的要求表达成 Python 校验器或模型评判，并为每次调用挂上局部修复策略，失败时带着反馈重试该调用，最多若干次；同一程序中的其他已完成调用结果得以保留。作者用 FollowBench 的“月亮白天可见”表格示例演示：首次尝试只返回表头，Python 校验和模型判断同时失败，程序带着反馈重试，第二次得到完整表格并通过两项检查。在十个基准上独立评估，3B 和 8B 的七项指令遵循平均分分别提升 4.7 和 5.3 分（3B+ProgInf 达 42.1，接近直接推理的 8B 的 41.0）；计数与长度类要求增益最大，3B 提升 12.1 分、8B 提升 10.9 分。保持程序不变、仅消融局部修复时，无修复带来约 2 分提升，修复再加 1.7–2.3 分，且额外生成 token 少于 Best-of-N 和拒绝采样。训练分两阶段：先用约 3.4 万/2.4 万条指令—程序对做 SFT，再用 GRPO 以执行、输出质量和程序质量信号成对优化；未经训练时 74% 的 3B 程序无法运行，训练后可用性大幅改善。作者也坦言：trace 无法暴露被遗漏或曲解的要求，重试预算耗尽时答案仍可能不合格，TreB 的 LLM 评判分数略有回退（-0.3 和 -2.4），结果由厂商报告，尚缺外部复现。

**「启示」** 作者的结论是：把请求编译成带检查与局部修复的自验证程序，是一种可训练、可检查、能随模型规模复用的推理配方；其收益集中在可判定约束密集的请求上，但验证器本身的遗漏和重试预算仍是可信度的边界。

**标签**: `#programmatic inference`, `#self-verifying programs`, `#instruction following`, `#LLM agents`, `#benchmark evaluation`

---
{% endraw %}
