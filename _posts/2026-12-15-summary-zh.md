---
layout: default
title: "Horizon Summary: 2026-12-15 (ZH)"
date: 2026-12-15
lang: zh
---

{% raw %}
> 从 45 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [GPT-6.3 Astra 视频生成与 3D 建模获社区实测好评](#item-tech-news-1) ⭐️ 9.0/10
2. [OpenAI 公布 Skydive，引发免手语音电脑操作讨论](#item-tech-news-2) ⭐️ 8.0/10
3. [Oxide 发布技术评审 RFD，聚焦 LLM 代码注释与 AI 评审](#item-tech-news-3) ⭐️ 7.5/10
4. [MacBook 运动传感器可推断按键，keytremor 项目公开](#item-tech-news-4) ⭐️ 7.0/10
5. [《Principles of Loop Engineering》引发反馈循环与 AI 代理讨论](#item-tech-news-5) ⭐️ 7.0/10
6. [Sarah Drasner：AI 改变了 WebAssembly 的价值计算](#item-tech-news-6) ⭐️ 7.0/10

**全球芯片**
1. [报道：英伟达暂停向中国客户出货多款符合美出口管制的 AI 芯片](#item-chip-news-1) ⭐️ 7.0/10
2. [海光信息发布深算四号 DCU-4G，中科曙光推全国产 scaleX 超节点](#item-chip-news-2) ⭐️ 7.0/10

**科技博客**
1. [RAD-TFM：自适应合成数据补强表格基础模型](#item-tech-blog-1) ⭐️ 8.0/10
2. [Ash-Droid 在 8GB Jetson 上驱动真实机械臂](#item-tech-blog-2) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [GPT-6.3 Astra 视频生成与 3D 建模获社区实测好评](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) ⭐️ 9.0/10

Simon Willison 的文章与 Hacker News 讨论称，GPT-6.3 Astra 相比 6.2 在视频生成和 3D 建模上有大幅提升，并新增了名为 Persistent Mode 的能力。这些评价来自社区基准测试与实际用例，而非独立验证；报道同时指出原标题的措辞偏夸张。

hackernews · bigwheels · 12月15日 00:41 · [社区讨论](https://news.ycombinator.com/item?id=50899404)

**「背景」** OpenAI 今年早些时候已停用其视频生成模型 Sora，因此 Astra 的动画能力并非来自专门的视频模型，而是靠代码生成配合静态图像模型实现——Simon Willison 在 12 月 14 日的后续文章中把这条路径概括为“用图像和代码做动画”。该实验是在 Astra 大范围开放约 48 小时后、于 ChatGPT iOS 应用的新建 Work 会话中进行的。

**「对使用者的影响」** 一位做二战工业工程 3D 建模的用户称，此前 Claude Opus 5.5 明显更强，如今改为 Astra 6.3 领先，且同样工作量从占满 200 美元/月套餐的整周额度降到约 20%–30%。但另一位用户展示的生成作品仍含人类一眼可辨的错误，部分区域明显变慢，产出依旧需要人工审核。

**「社区讨论」** 有评论者认为，理解这一代模型的关键是亲自实验新的持久模式，用语言很难描述。也有人感慨，代码变得廉价且一次性之后，为一段 30 秒视频专门用 C++ 手写动画引擎竟成了合理选择。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://simonwillison.net/2026/Dec/13/astra-is-a-beast/">GPT - 6 . 3 Astra is a beast at video creation and 3 D modeling</a></li>
<li><a href="https://www.sofarbot.com/news/hALvX1CAk3-G">GPT - 6 . 3 Astra : Animating with Images and Code</a></li>

</ul>
</details>

**标签**: `#AI models`, `#video generation`, `#3D modeling`, `#LLM capabilities`, `#Hacker News`

---

<a id="item-tech-news-2"></a>
### [OpenAI 公布 Skydive，引发免手语音电脑操作讨论](https://openai.com/index/meet-skydive/) ⭐️ 8.0/10

OpenAI 公布名为 Skydive 的公告，主打免手操作、语音驱动的 AI 电脑使用方式。该消息在 Hacker News 上获得 1588 分和 1359 条评论，讨论集中在语音优先交互的实用性与局限。由于现有材料缺少技术细节，具体能力、版本和可用范围尚无法确认。

hackernews · OpenAI News · 12月14日 19:02 · [社区讨论](https://news.ycombinator.com/item?id=50895017)

**「背景」** OpenAI 此前已在 ChatGPT 中提供 computer use 能力，让模型能够操作电脑界面。新发布的 Skydive 是另一种语音驱动方式，可实时观看桌面视频流并在用户说话时执行任务；OpenAI 声称其速度超过原有 computer use 10 倍以上，并公布默认模式快 17 倍、最快模式快 26 倍的数据。

**「影响」** 对需要在电脑上处理密码、支付或机密信息的用户，评论中引述的“持续发送整个桌面实时视频流”若属实，会成为是否采用的关键顾虑；用户需在语音操作的便利与屏幕内容实时外传的风险之间权衡，并等待官方隐私说明。

**「社区讨论」** HN 评论者质疑语音操作精度不如键盘，并指出演示缺少创作过程里的犹豫与试错；也有人描述对 AI 讲话时的表现焦虑和用量压力。另有评论以隐私为由拒绝把实时屏幕流交给 OpenAI。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315">Meet Skydive : Use your computer at the speed of thought</a></li>
<li><a href="https://www.nacionale.com/en/articles/what-is-openai-skydive-chatgpt-control-mac-by-voice-who-can-use-it">Skydive : ChatGPT now drives your Mac by voice | Nacionale News</a></li>
<li><a href="https://www.androidauthority.com/openai-skydive-computer-use-3746433/">ChatGPT Skydive can control your Mac while you’re still talking</a></li>

</ul>
</details>

**标签**: `#AI assistants`, `#voice interfaces`, `#human-computer interaction`, `#OpenAI`, `#LLM agents`

---

<a id="item-tech-news-3"></a>
### [Oxide 发布技术评审 RFD，聚焦 LLM 代码注释与 AI 评审](https://rfd.shared.oxide.computer/rfd/0801) ⭐️ 7.5/10

Oxide 发布 RFD 0801《技术评审》，梳理代码评审实践并讨论 LLM 在其中的位置，涉及用 LLM 撰写代码注释、用 AI 评审 PR 等做法。这是一份内部流程文档而非产品发布；其中第 4.2 节「LLM 代写代码注释」主张，写叙述本身构成作者对代码的第一道自我审查，交由 LLM 代写会同时丢掉这道自审，并因 LLM 文风仍有明显破绽而让他人更难评审。该 RFD 由 steveklabnik 提交并在 Hacker News 上引发讨论。

hackernews · steveklabnik · 12月14日 19:25 · [社区讨论](https://news.ycombinator.com/item?id=50895419)

**「背景：RFD 机制与评审分工」** RFD（Request for Discussion）是 Oxide 的公开设计文档机制：既用于讨论尚未成形的想法，也作为较成熟方案的长期存档，编号 801 的这份文档即属该系列。据公开摘要，它把技术评审拆分为自评审、RFD 评审、结对评审与异步评审等形式，强调代码、原理图乃至供应链等产出都应接受人的审视——这也正是其中关于 LLM 代写代码注释、代做 PR 评审的章节会引发讨论的原因。

**「对评审流程的实际影响」** 对打算用 AI 评审替代人工评审的团队，这份 RFD 给出的具体约束是：让 LLM 代写代码注释会跳过作者在组织叙述时的自我审查，而模型行文中明显的“痕迹”反而抬高他人评审成本，因此注释环节不宜外包给模型。讨论中已有公司称只在 AI 评审给出满分时才免去人工评审，并对关键模块与 code owner 路径强制保留人工把关——这意味着放宽人工评审的前提，是把门禁规则落实到模块和所有权粒度，而不是全局取消。

**「社区讨论」** 多位工程师分享了相近的落地方式：Manuel\_D 称其公司用 Greptile 评审 PR，评分 5/5 时不再要求人工评审（关键模块仍受 code owners 限制），f3408fh 则用 Claude 评估每个 PR 的风险等级来决定是否需要额外人工评审。评论者 bcantrill 表示，这份 RFD 出自 Oxide 内部的分歧，也是对「从没见过代码」这一流行做法的回应。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://rfd.shared.oxide.computer/rfd/0801">RFD 801 Technical Review at Oxide | Oxide</a></li>
<li><a href="https://rfd.shared.oxide.computer/">RFD | Oxide</a></li>
<li><a href="https://zeli.app/story/50895419">Oxide insists on human review of code · 70 HN comments | Zeli</a></li>
<li><a href="https://rfd.shared.oxide.computer/rfd/0801">RFD 801 Technical Review at Oxide | Oxide</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#code review`, `#LLM-generated code`, `#software engineering practice`, `#developer tools`

---

<a id="item-tech-news-4"></a>
### [MacBook 运动传感器可推断按键，keytremor 项目公开](https://github.com/ds-kimi/keytremor) ⭐️ 7.0/10

GitHub 项目 keytremor 公开展示了从 MacBook 内置运动传感器推断按键，说明无需直接读取键盘事件也可能还原输入内容。该项目属于侧信道演示，现有信息未说明其准确率、适用机型或 macOS 版本，也未被证实为可实际利用的键盘记录工具。它引发了对传感器权限和键盘记录风险的讨论。

hackernews · daRealDodo · 12月14日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=50896804)

**「背景」** 用传感器推断输入并非全新思路：此前已有演示表明手机加速度计可用于猜测触屏点击，而麦克风采集的敲击声也能还原按键，HN 讨论中就有用户以声学键盘记录器作为先例。keytremor 把同样的思路搬到 MacBook 内置运动传感器上，据项目说明与作者报告，它在测试中可还原约 87.9% 的字符，纯传感器模式会漏掉部分按键，且数据不上传、录音只保存在本地 data/ 目录。

**「影响」** 对 MacBook 用户的实际含义是：这条侧信道不经过系统已有的「输入监控」授权入口，而是走通常不弹权限提示的运动传感器，因此靠拒绝输入权限无法阻断。MITRE ATT&amp;CK 将键盘记录列为最常见的输入捕获手法，意味着传感器数据一旦可读就能直接服务于凭据窃取。但仓库演示的只是推断方法，未给出跨机型、跨使用场景的成功率，是否构成现实攻击仍待验证。

**「社区讨论」** 评论者 Cthulhu\_ 质疑为何运动传感器访问无需用户授权，并认为它可用于键盘记录、粗略定位和指纹识别；devdoshi 补充说移动浏览器通常默认启用运动传感器且不弹权限提示。teravor 则认为用麦克风做声学键盘记录效果更好，可先聚类按键声音再用替换密码破解，nikisweeting 还列出了 Mac 硬件传感器的其他玩法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/ds-kimi/keytremor">GitHub - ds-kimi/keytremor: Your MacBook can feel what you ...</a></li>
<li><a href="https://tldr.tech/story/b09d6db8-0333-425e-91b0-4498b98720a9">ds-kimi/keytremor: Reading keystrokes from MacBook… | TLDR</a></li>
<li><a href="https://attack.mitre.org/techniques/T1056/001/">Input Capture: Keylogging , Sub-technique... | MITRE ATT&amp;CK</a></li>

</ul>
</details>

**标签**: `#security`, `#side-channel attacks`, `#privacy`, `#macOS`, `#sensors`

---

<a id="item-tech-news-5"></a>
### [《Principles of Loop Engineering》引发反馈循环与 AI 代理讨论](https://jonathannen.com/principles-of-loop-engineering/) ⭐️ 7.0/10

Hacker News 用户围绕文章《Principles of Loop Engineering》展开讨论，主题是软件开发中的反馈循环，以及它们与 AI 编码代理、TDD 和形式化验证的交集。该条目未提供原文正文，因此无法核实文章的具体主张，讨论价值主要来自评论。

hackernews · goatley · 12月15日 11:35 · [社区讨论](https://news.ycombinator.com/item?id=50903585)

**「背景」** 『Principles of Loop Engineering』一文提出的 Loop Engineering，指设计一种循环流程，让 AI 能自主工作、自行评估结果并据此修正（tool-1-1）。在 Hacker News 的相关讨论中，有评论者认为这套提法与既有做法并无本质区别，更像是在把「像水电一样持续消耗 AI」包装成一种必然趋势（tool-1-2）；也有开发者把测试驱动开发视为反馈驱动开发链条上的第一步。

**「对开发者的实际影响」** 对使用 AI 编码代理的开发者而言，社区经验显示，随着前沿模型在长周期任务上的表现提升，为约束代理而搭建的复杂脚手架可被更详细的指令集取代；同时有评论者主张把 Hoare 逻辑、最弱前置条件等形式化验证方法用作隔离审查 AI 生成代码的补充手段，而这类方法正是以逻辑规则推理程序正确性的形式系统。

**「社区讨论」** Geof25 认为软件开发只是在重新发现制造业自 1950 年代就有的反馈循环与 Kaizen，TDD 是反馈驱动开发的第一步，可防止回归并锚定行为；zumtrotz 对让 AI 代理独立写代码仍有保留，并考虑用最弱前置条件演算、Hoare 逻辑等形式化验证作为兜底。jrflo 称在 Opus 4.5 上让代理稳定运行一两小时已算成功，但如今前沿模型本身擅长长时程任务，复杂脚手架可被详细指令替代；bearinmind 则表示，即使有测试经验，迁移到代理工作流后仍在调整且并不满意。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://jonathannen.com/principles-of-loop-engineering/">Principles of Loop Engineering</a></li>
<li><a href="https://news.ycombinator.com/item?id=50903585">Principles of Loop Engineering | Hacker News</a></li>
<li><a href="https://en.wikipedia.org/wiki/Hoare_logic">Hoare logic - Wikipedia</a></li>
<li><a href="https://tutorials.dodatech.com/formal-verification/weakest-precondition/">Learn Formal: Weakest Precondition — Complete Guide ...</a></li>

</ul>
</details>

**标签**: `#software engineering`, `#AI coding agents`, `#feedback loops`, `#TDD`, `#developer tools`

---

<a id="item-tech-news-6"></a>
### [Sarah Drasner：AI 改变了 WebAssembly 的价值计算](https://simonwillison.net/2026/Dec/14/sarah-drasner/) ⭐️ 7.0/10

Simon Willison 在其 2026 年 12 月 14 日的链接博文中引用了 Sarah Drasner 的文章《Recalculating How We Use WebAssembly》。Drasner 认为，AI 吸收了大量过去阻碍团队编译到 WASM 的工具链与 FFI／绑定摩擦，同时又制造出对快速、可移植沙箱的大量新需求。她提出，构建插件系统、边缘计算、多客户端共享逻辑，或为 agent 生成代码提供沙箱的团队，如今不再需要 Google 规模的平台团队，几年前放弃 WASM 的人值得重新评估。该观点属于论证性判断，原文未给出基准数据或实测结果。

rss · Simon Willison · 12月14日 23:01

**「背景」** WebAssembly 的卖点一直是可移植的高性能沙箱，但过去阻碍它落地的往往不是运行时本身，而是工具链与 FFI/绑定层的摩擦：把已有代码编译到 WASM 要处理跨语言调用、胶水代码和构建配置，投入程度接近养一支平台团队，这也是不少团队在几年前评估后放弃的原因。Sarah Drasner 在原文《Recalculating How We Use WebAssembly》中正是以这一历史包袱为起点，提出现在值得重新算这笔账。

**「影响」** 对曾因工具链成本而放弃 WASM 的团队，这一论证指向一个可执行动作：重新评估用 WASM 沙箱隔离 agent 生成代码的可行性。不过其前提是工具链摩擦确实下降，原文未提供性能、隔离强度或具体实现的对比数据，落地前仍需自行验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://sarah.dev/blog/recalculating-how-we-use-webassembly/">Recalculating How We Use WebAssembly</a></li>

</ul>
</details>

**标签**: `#webassembly`, `#sandboxing`, `#ai-agents`, `#edge-compute`, `#developer-tools`

---

## 全球芯片

<a id="item-chip-news-1"></a>
### [报道：英伟达暂停向中国客户出货多款符合美出口管制的 AI 芯片](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b21692524f642458adcdfde4010f2ec&amp;url=https%3a%2f%2fwww.cnbc.com%2f2026%2f12%2f15%2fnvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-export-rules-sources-say.html&amp;c=10586936087176471915&amp;mkt=en-us) ⭐️ 7.0/10

据路透社报道、CNBC 转载，两名知情人士称英伟达已通知中国客户，暂停出货多款符合美国出口管制规定的 AI 芯片。报道未披露涉及的芯片型号、暂停出货的数量或金额、生效时间，也未说明暂停原因，英伟达方面未予确认。因此，这目前仅为基于两名匿名消息人士的单一媒体报道，既不是已生效的出口管制政策变化，也未被公司证实，实际出货是否中断、范围多大仍属未定。

rss · Bing News - NVIDIA and China · 12月14日 21:25

**「背景」** 路透社的后续报道补充了此次暂停的细节：涉及四款产品，包括 L20、RTX Pro 5000 和 RTX Pro 6000D，并取消了新款 RTX Pro 5500 原计划的小批量出货。这些型号均属于按美国现行出口管制仍可对华销售的 AI 芯片，报道同时将此举置于美国收紧管制、中国先进 AI 芯片短缺加剧的背景下，不过英伟达尚未就此作出公开确认。

**「影响」** 若上述暂停得到确认，其直接影响是：原本依据美国现行出口管制规定可以合法销往中国的 AI 芯片，交付可能出现延迟或中断，中国客户在合规范围内的算力采购与部署计划将受牵连。由于报道未给出产品型号、出货规模与恢复时间，目前无法判断受影响的客户范围、替代供货是否可行，也无法评估持续时间。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.investing.com/news/stock-market-news/nvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-rules-reuters-5086417">Nvidia halts China shipments of AI chips that comply with...</a></li>
<li><a href="https://www.jpost.com/international/article-918221">Nvidia shifts China strategy, pauses delivery of several AI chips to...</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/policy/nvidia-suspends-china-shipments-of-ai-chips-permitted-under-us-export-rules-cancels-planned-rtx-pro-5500-servers-move-comes-amid-heightened-scrutiny-on-firms-china-business">Nvidia suspends China shipments of AI chips permitted under US ...</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#芯片供应链`

---

<a id="item-chip-news-2"></a>
### [海光信息发布深算四号 DCU-4G，中科曙光推全国产 scaleX 超节点](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b216925fb144cbca5e263a205493989&amp;url=https%3a%2f%2fwww.sohu.com%2fa%2f1115269908_115433&amp;c=7046041472485585371&amp;mkt=en-us) ⭐️ 7.0/10

12 月 15 日，光合组织 2026 人工智能创新大会（HAIC2026）在北京举办，海光信息发布新一代加速芯片深算四号（DCU-4G），中科曙光同步推出搭载国产高端算力芯片的 scaleX 系列超节点方案，并称新一代全国产超节点正式对外发布。这是两家厂商在国产高端算力产品线上的集中更新，但目前公开信息仅确认了产品名称与发布动作，未披露制程节点、显存容量与带宽、互联带宽、算力数值或出货规模，因此属于已发布的产品而非可核验的实测性能。同日 A 股二级市场出现分化：算力龙头回调，半导体材料与设备、先进封装等板块走强。

rss · Bing News - China domestic chips · 12月14日 23:26

**「背景」** 在此次发布之前，算力卡资料库在 2026 年 9 月的条目中已将深算四号列为预计 2026 年下半年推出的 GPGPU 架构协处理器，称其性能较上一代提升约 2 倍、支持 FP4，并搭配第二代 Scale up 交换芯片 HySwitch 2.0 实现单芯片 192 卡互联，但算力、显存、带宽与功耗等规格当时均未公布（tool-2-3）。海光信息在 12 月 15 日的自愿披露公告中说明，该产品目前仍处于客户送样及生态适配阶段（tool-2-2），因此本次发布更接近于产品亮相与生态推进，而非已确认的规模量产。

**「影响」** 对国内 AI 算力采购方而言，这次发布的特点在于芯片与系统同步推出：海光信息的加速芯片与中科曙光宣称全国产的 scaleX 超节点方案同台亮相，方向是把单卡竞争转向芯片与超节点的协同。但报道未给出任何性能、互联或产能数字，也没有说明交付时间与客户，因此目前无法判断其对进口高端算力替代的实际进度，需等待后续规格与出货信息。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://static.cninfo.com.cn/finalpage/2026-12-15/1225725460.PDF">海光信息技术股份有限公司 关于自愿披露公司发布新产品的公告</a></li>
<li><a href="https://mirrorfrog.com/docs/cards/others/hygon-dcu-4/">海光 深算四号 DCU (Hygon DCU 4) | AI 算力卡百科 | 252 款 AI 芯片...</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#AI 算力`, `#超节点`, `#海光信息`, `#中科曙光`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [RAD-TFM：自适应合成数据补强表格基础模型](https://huggingface.co/blog/ibm-research/rad-tfm) ⭐️ 8.0/10

rss · Hugging Face Blog · 12月15日 15:13

**「背景」** 表格基础模型（TFM）希望用单个预训练模型替代大量任务专用模型，但其合成预训练分布通常在训练前固定，未必覆盖真实行业差异与模型自身盲点。

**「方案」** 作者在 NeurIPS 2026 提出 RAD-TFM：把合成训练任务分布当作优化对象，用对抗搜索寻找模型最该改进的生成器配置，同时约束其不偏离代表目标领域的参考分布。它不直接最大化预测损失，而是估计“最优性差距”——TFM 相对强基线在同一合成数据上的超额损失，并用分布鲁棒优化平衡对抗重加权与领域相关性；参考分布由真实数据集的元特征、贝叶斯优化和最优传输学习得到。训练时从预训练 TFM 出发，交替搜索高差距配置并采样新合成数据继续训练，无需改动架构或推理。作者报告：在六个基准上，TabPFN V2 的归一化 ROC-AUC 最多提升 10.8 个百分点，新增合成数据少于 10 万套、不到原预训练量的 0.1%；TabICL V2 在 177 个数据集上从 0.837 升至 0.868，高于算力匹配传统微调的 0.850。用于 NVIDIA Kumo 时，作者定位到它对“缺失概率依赖取值本身”较弱；每轮仅用 1.5 万套合成数据适配后，其相对 TabPFN-3.5 的胜率从 12% 升至 92%，平均 log-loss 差从 +0.022 转为 −0.016，且在 206 个真实数据集上无整体退化。作者也指出局限：效果取决于合成生成器族的表达能力，例如非时序生成器无法弥补外汇数据中缺失的时间结构。

**「启示」** 核心结论是：提升表格基础模型未必靠更多数据或固定先验，而可主动设计训练分布，把模型弱点与目标领域同时纳入优化。

**标签**: `#tabular foundation models`, `#synthetic data`, `#domain adaptation`, `#distributionally robust optimization`, `#missing data`

---

<a id="item-tech-blog-2"></a>
### [Ash-Droid 在 8GB Jetson 上驱动真实机械臂](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) ⭐️ 6.0/10

rss · Hugging Face Blog · 12月15日 15:47

**「背景」** 机器人策略常受制于昂贵的人工示教数据，而较大的视觉-语言-动作模型又难以装进机械臂本机的边缘设备。作者团队此前提出面向边缘的 Ash，本文展示其缩小版 Ash-Droid 从仿真学会两项任务后，直接驱动真实的 SO-101 机械臂。

**「方案」** 作者称，Ash-Droid 有 1.51B 参数，比原版 π0.5 的 3.62B 少 58%，因此能跑在 8 GB 的 Jetson Orin Nano Super 上；据此前测量，板端 TensorRT 每步决策 230 ms，整板约 21 W，约合每次决策 5 焦耳。两项任务——把笔放进杯子、把零食棒递给人的手——没有遥操作数据，而来自 MuJoCo 数字孪生、脚本专家和 Cosmos 重渲染：孪生按真实画面校准相机，脚本专家演示抓取及失败重试等恢复行为，Cosmos 把约 60% 的片段风格化为真实桌面、40% 随机化光照纹理背景，最后用原训练目标加抖动惩罚微调。最终检查点每任务见过 160 个仿真片段加 240 个渲染片段；此前还经过含公开 SO-100/101 数据的通用微调以掌握机械臂几何。在 RTX 5080 上用相同 PyTorch bf16 服务代码和输入、三次交替各 340 次计时，Ash-Droid 中位 78 ms、99 分位 80 ms、显存 3.3 GB，π0.5 为 131 ms、135 ms、7.6 GB，即快 1.7 倍、省 2.3 倍显存；此前 TensorRT 下 DROID 版本差距为 25.7 ms 对 53.6 ms。作者承认证据有限：仅两项任务、两次真实运行，尚无成功率，SO-101 检查点未发布，下一步才评测多轮成功率和更稳健抓取。

**「启示」** 作者的核心结论是：若物理引擎、脚本专家和视频模型能为新机械臂和新任务生成训练数据，且策略小到能跑在本机，更多团队就能在自有硬件上部署可用的机器人策略；但这一说法目前仍待成功率评测验证。

**标签**: `#sim-to-real`, `#robot learning`, `#edge AI`, `#vision-language-action models`, `#MuJoCo`

---
{% endraw %}
