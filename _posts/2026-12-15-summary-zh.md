---
layout: default
title: "Horizon Summary: 2026-12-15 (ZH)"
date: 2026-12-15
lang: zh
---

{% raw %}
> 从 94 条内容中筛选出 12 条重要资讯。

---

**科技新闻**
1. [社区报告称 GPT-6.3 Astra 视频与 3D 建模能力大幅提升](#item-tech-news-1) ⭐️ 8.0/10
2. [《Principles of Loop Engineering》：AI 辅助开发的循环工程原则](#item-tech-news-2) ⭐️ 8.0/10
3. [Google 发布 Gemini Agent，Android 端开放特权本地工具调用](#item-tech-news-3) ⭐️ 8.0/10
4. [OpenAI 演示 Skydive：语音免手操作电脑](#item-tech-news-4) ⭐️ 7.5/10

**AI 资本与企业**
1. [英伟达据报暂停向中国出货多款符合美国出口规定的 AI 芯片](#item-finance-news-1) ⭐️ 8.0/10

**全球芯片**
1. [路透：英伟达暂停对华出货多款符合美国出口规则的 AI 芯片](#item-chip-news-1) ⭐️ 7.0/10
2. [报道称被禁英伟达芯片正用于中国部分国防项目](#item-chip-news-2) ⭐️ 6.0/10
3. [报告称中国军方 300 余次寻求英伟达高端芯片](#item-chip-news-3) ⭐️ 6.0/10
4. [DeepSeek 升级主力模型，训练使用英伟达与华为芯片](#item-chip-news-4) ⭐️ 6.0/10

**科技博客**
1. [当 Trace 误判 All-Reduce：vLLM 的 Roofline 排查](#item-tech-blog-1) ⭐️ 9.0/10
2. [RAD-TFM：自适应合成数据适配表格基础模型](#item-tech-blog-2) ⭐️ 8.0/10
3. [Ash 在 8 GB Jetson 上驱动真实机械臂](#item-tech-blog-3) ⭐️ 6.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [社区报告称 GPT-6.3 Astra 视频与 3D 建模能力大幅提升](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) ⭐️ 8.0/10

一条 Hacker News 讨论帖称 GPT-6.3 Astra 在视频生成和 3D 建模上明显强于前代 Astra 6.2 以及 Claude Opus 5.5，并给出成本对比：有用户表示同样的 3D 设计工作从耗尽 Claude 200 美元/月套餐一周的额度，降到仅占该套餐的 20%–30%。但这些说法全部来自社区成员的自述视频、个人项目与订阅额度估算，既没有官方发布说明或版本公告，也没有可复现的第三方基准，帖子所附来源正文缺失、部分评论被截断，因此只能视为未经验证的用户报告而非已确认的能力结论。

hackernews · bigwheels · 12月15日 00:41 · [社区讨论](https://news.ycombinator.com/item?id=50899404)

**「背景」** 按 OpenAI 官方介绍，GPT‑6.3 Astra 是其在创意工作上能力最强的模型，视觉推理与编码上的改进让它能更贴合分镜脚本生成和编辑视频与动画，并且现在可以直接理解音频和视频输入；该模型在 ChatGPT、Codex 和 API 中同步推送，是 6.2 之后的下一代版本。第三方上手文章也把原生音视频输入、多机位音乐视频演示和“用代码做动画”列为这一代的关注点。

**「影响」** 对按 token 计费的开发者而言，结论可能与订阅用户相反：OpenRouter 列出 GPT-6.3 Astra 的价格为每百万输入 token 8 美元、输出 40 美元（tool-3-2），另有测评称其单 token 成本约为 Claude Opus 5.5 的两倍（tool-3-1）。因此在迁移前应按自身实际 token 用量重新估算成本，而不是直接套用月度订阅额度下的节省结论。

**「社区讨论」** 评论者 aenis 与 primitivesuave 以自建基准和真实项目为依据，称 Astra 6.3 相较 Astra 6.2、Claude Opus 5.5 进步明显，后者还称其成本效率提升是选择该模型的主要原因。dabinat 则提出质疑性观察：视频作者先出六张图、再为此专门用 C++ 手写动画引擎，说明当代码变得廉价可弃用时，写代码成了应对一切问题的默认手段。daemonologist 分享了一个据称由 Astra 在 3 小时内连同素材生成的虚拟场景，但同时指出其中存在人类一眼可见的错误。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-6-3-astra/">Introducing GPT‑6.3 Astra | OpenAI</a></li>
<li><a href="https://learn.chatgpt.com/docs/whats-new/gpt-63-astra">GPT-6.3 Astra | ChatGPT Learn</a></li>
<li><a href="https://www.heyeddie.ai/learn/eddie/gpt-6-3-astra-video-editing">GPT-6.3 Astra Video Editing: What It Can Do, What It Can&#x27;t ...</a></li>
<li><a href="https://www.youtube.com/watch?v=exJn2LHEk0I">I Tested GPT - 6 . 3 Astra vs Opus 5 . 5 on Motion Graphics... - YouTube</a></li>
<li><a href="https://openrouter.ai/openai/gpt-6.3-astra">GPT - 6 . 3 Astra - API Pricing &amp; Benchmarks | OpenRouter</a></li>

</ul>
</details>

**标签**: `#GPT-6.3 Astra`, `#video generation`, `#3D modeling`, `#AI cost efficiency`, `#frontier models`

---

<a id="item-tech-news-2"></a>
### [《Principles of Loop Engineering》：AI 辅助开发的循环工程原则](https://jonathannen.com/principles-of-loop-engineering/) ⭐️ 8.0/10

2026 年 12 月 15 日，Hacker News 用户 goatley 提交了题为《Principles of Loop Engineering》的技术文章，讨论 AI 辅助软件开发中的“循环工程”原则。该帖引发约 360 分、234 条评论的讨论，内容涉及代理式软件工厂、反馈循环与开发者工作流；但文章正文未在此提供，因此其具体原则、案例与结论无法核实。

hackernews · goatley · 12月15日 11:35 · [社区讨论](https://news.ycombinator.com/item?id=50903585)

**「背景」** 所谓 loop engineering（循环工程），指的是围绕 AI 编码代理设计“执行—评估—纠偏”的闭环：让代理自主推进任务，再通过自动化的结果验证与纠正把它拉回正轨。这一提法建立在代理已能自主运行较长时间的前提上，因此讨论重心从单次提示的质量，转向如何搭建可反复运行、能自我校验的反馈回路。

**「对开发者的实际影响」** 对正在搭建 agent 编码流水线的团队，投入重点应放在任务粒度与模块衔接，而非不断加厚外层 harness：评论中有开发者称自己为公司搭建的自动编码“工厂”需覆盖 100 多个外部集成，也有人警告任务拆得过细会让 LLM 退化成决策树。这一取舍有基准支撑——Doc2Harness 显示最强模型仍在近半数用例上失败，且失败集中在跨模块的跨切面功能切分处，说明模型能力提升并不能自动消除对循环与接口设计的需求。

**「社区讨论」** 评论者多从个人实践出发：ttul 称其自 10 月起为公司搭建“软件工厂”，目标是把工单式指令转化为上百个外部集成的设计实现；daemonk 警告把任务切得过细交给多个代理会退化成复杂决策树、牺牲 LLM 的表达能力，关键在找到合适粒度；jrflo 则认为 Opus 4.5 等前沿模型已擅长长时程任务，复杂代理约束框架可被详细指令集取代。这些均为评论者个人经验与观点，不代表已验证结论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://jonathannen.com/principles-of-loop-engineering/">Principles of Loop Engineering</a></li>
<li><a href="https://arxiv.org/abs/2610.20344">Doc2Harness: Benchmarking LLMs on Long-Horizon Harness ...</a></li>

</ul>
</details>

**标签**: `#AI coding agents`, `#agentic software development`, `#developer workflows`, `#feedback loops`, `#software engineering`

---

<a id="item-tech-news-3"></a>
### [Google 发布 Gemini Agent，Android 端开放特权本地工具调用](https://gemini.google/overview/agent/) ⭐️ 8.0/10

Google 推出 Gemini Agent，这一定位于 Android 的 AI 助手可在特权模式下进行本地工具调用，其底层技术名为 appfunctions，据 Hacker News 评论者称已内置于大量系统工具与标准应用中。该代理面向 18 岁以上的个人 Google 账号用户免费开放，首发覆盖美国、加拿大、澳大利亚和韩国，支持移动端、网页与桌面端。所附页面目前为营销概览，Google 未提供基准测试数据或主要技术文档，因此其能力上限尚缺乏独立验证。

hackernews · asdfologist · 12月14日 17:12 · [社区讨论](https://news.ycombinator.com/item?id=50893169)

**「背景」** Gemini 在 Android 上的本地工具调用依赖 AppFunctions：这是一套 Android 平台 API，配套 Jetpack 库，使应用能够像设备端 MCP 服务器一样把自身功能注册为工具，供 Gemini 等助手与智能体调用（tool-2-2）。有第三方技术博客将其描述为 Android 16 及更高版本中把应用功能暴露给 AI 智能体的机制（tool-2-3）。Android 开发者文档还提供了在设备端注册与执行本地工具的参考模式（tool-2-1）。

**「影响」** 首发地区以外的用户以及使用企业或 Workspace 账号的用户当前没有可用路径：评论者指出，从非支持地区访问该链接只会被重定向到通用的 Gemini 介绍与订阅页面。

**「社区讨论」** 评论者 Zigurd 称自己在开发的应用中试验了 appfunctions，认为其能带来相当有意思的结果，并指出其他代理无法获得同等的特权访问；tfsh 则表示该代理对其关注点的判断

<details><summary>参考链接</summary>
<ul>
<li><a href="https://developer.android.com/agents/skills/device-ai/mlkit-agent-api/references/tools_and_functions">Local tools and function calling reference - Android Developers</a></li>
<li><a href="https://developer.android.com/ai/appfunctions">Overview of AppFunctions | AI | Android Developers</a></li>
<li><a href="https://smartscope.blog/en/blog/appfunctions-exposing-android-app-features-gemini-ai-agents-2026/">AppFunctions: Exposing Android App Features to Gemini and AI ...</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#Google Gemini`, `#Android platform`, `#developer tools`, `#tool calling`

---

<a id="item-tech-news-4"></a>
### [OpenAI 演示 Skydive：语音免手操作电脑](https://openai.com/index/meet-skydive/) ⭐️ 7.5/10

OpenAI 上线名为 Skydive 的演示，展示用户以语音全程免手操作电脑，而不是依赖键盘和鼠标；该页面在 Hacker News 上获得 1608 分、1374 条评论。据评论中引述的公告描述，Skydive 会把整个桌面的实时视频流持续送入模型（包括动作执行期间），语音则以音频 token 流直接输入，OpenAI 称这些图像、视频和音频不会被存储或保留——这是厂商自述，未经独立验证。除演示页面和论坛讨论外，目前没有可用的技术细节、架构说明或基准数据，因此其真实能力无法核实。

hackernews · OpenAI News · 12月14日 19:02 · [社区讨论](https://news.ycombinator.com/item?id=50895017)

**「背景」** Skydive 建立在 ChatGPT 已有的 computer use 能力之上——模型先看屏幕再执行点击、输入等操作。据 OpenAI 官方发布页与 ChatGPT 文档，这次该能力被放进 macOS 版 ChatGPT 桌面应用，并改为持续接收屏幕视频流与麦克风音频，因此用户可以在它运行过程中实时插话、纠正或改变方向。

**「影响」** 对有精度要求的工作（写代码、做表格、精细设计）而言，第三方评估仍认为语音与手势输入在真实任务中存在明显局限，因此这类无手动流程短期内更可能作为键盘鼠标的补充而非替代；打算试用的人应保留原有输入方式作为回退，并把演示中“全程看屏幕”的交互方式与自身对屏幕内容暴露范围的接受度一并权衡。

**「社区讨论」** 评论中最集中的质疑是语音能否取代键鼠：多位用户称自己在键盘上远比用嘴精确，并认为演示缺少真实创作过程中反复试探、犹豫和改主意的环节。也有用户提到对着 AI 说话会产生“表演焦虑”，部分源于担心使用额度耗尽、或一句话被误解；另有评论者明确表示不愿把信用卡号、密码等机密通过实时流交给 OpenAI。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://openai.com/index/meet-skydive/">Meet Skydive - OpenAI</a></li>
<li><a href="https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315">Meet Skydive: Use your computer at the speed of thought</a></li>
<li><a href="https://learn.chatgpt.com/docs/features/skydive">Skydive | ChatGPT Learn</a></li>
<li><a href="https://techwebtrends.com/blogs/is-ai-ready-to-replace-your-keyboard-and-mouse-not-so-fast">Is AI Ready to Replace Your Keyboard and Mouse? Not So Fast</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#voice interfaces`, `#OpenAI`, `#human-computer interaction`, `#frontier model capabilities`

---

## AI 资本与企业

<a id="item-finance-news-1"></a>
### [英伟达据报暂停向中国出货多款符合美国出口规定的 AI 芯片](https://news.google.com/rss/articles/CBMivwFBVV95cUxOOFNHdi16WDl1Z3Nna1V5dkZ1Nm03RnpoNzJHUTNNbHlBclFaY3NmWDA4MENtQjhyYzhYLUYxY0xIb0hOSFZLaUg4dWhEY2tLejBCY25NVlJKU3doc2pqREVCd1d1X1VXaWRfMzk0WnBkeWx3WGdYVHFLb0tfMXFkMksxaTBGNkRXZE5tQnFNQmtfZU1WQVdkVEdEVEFHa2ZRMWM3TmIzeU5lRTBUQm1PMFBZRVVrVWZZVlZXQmF0b9IBxAFBVV95cUxQUklSd1V0bW9iRWxtTFRWeTdQTW0zNkhCREVZUHJwSkVwWTJBNmQ0bWFCdE9SdW52b3BiMEpPYjUzeGJteURlWF9kRGNuUDdUVmFoZUU5Nk9HVDk5Sml1dkJYRW5qZ1VKUEo0TTNwRWNoRU0yLXpGdGRfU1UtRHk0Q1hKbXlvejlUVl8zODNjLVVPVmd0TkpoT1VJcndieWh4SGtoMjV5RVFKR05hM1RRakhFbHdmbVNIcU1XZXVGNkJIazlr?oc=5) ⭐️ 8.0/10

据路透社报道（CNBC 转引），英伟达已暂停向中国出货多款本已符合美国出口管制规定的 AI 芯片。该消息来自匿名信源报道，英伟达尚未确认，报道也未给出涉及的具体芯片型号、出货规模或时间范围。

google\_news · CNBC · 12月15日 05:26

**「背景」** 据路透社援引两名知情人士报道，英伟达已告知中国客户暂停出货多款符合美国出口管制的 AI 芯片，这与其长期最大化对华销售的战略相比是一次重大转向；路透社还报道称，原计划小规模出货的新款 RTX Pro 5500 也被取消。

**「潜在影响」** 据媒体报道，此举可能使中国依赖这些符合美国出口规定的 AI 芯片开展模型训练的企业面临供货收紧，同时也可能进一步压缩英伟达来自中国市场的相关收入。此前有报道称，涉及芯片被改装的相关视频曝光后，英伟达收紧了在华 GPU 出货。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.investing.com/news/stock-market-news/nvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-rules-reuters-5086417">Nvidia halts China shipments of AI chips that comply with...</a></li>
<li><a href="https://finance.yahoo.com/technology/ai/articles/exclusive-nvidia-halts-china-shipments-050918960.html">Exclusive- Nvidia halts China shipments of AI chips that comply with...</a></li>
<li><a href="https://finance.yahoo.com/technology/ai/articles/exclusive-nvidia-halts-china-shipments-050918960.html">Exclusive- Nvidia halts China shipments of AI chips that comply with...</a></li>
<li><a href="https://wccftech.com/nvidia-reportedly-halts-shipments-of-four-gpus-to-china-that-arent-subject-to-us-export-controls-after-shocking-modification-videos-surfaced-in-october/">NVIDIA Reportedly Halts Shipments Of Four GPUs To China That...</a></li>

</ul>
</details>

**标签**: `#Nvidia`, `#AI chips`, `#export controls`, `#China`, `#semiconductors`

---

## 全球芯片

<a id="item-chip-news-1"></a>
### [路透：英伟达暂停对华出货多款符合美国出口规则的 AI 芯片](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b2171ec5422481c8eb675ba75976ebe&amp;url=https%3a%2f%2fwww.cnbc.com%2f2026%2f12%2f15%2fnvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-export-rules-sources-say.html&amp;c=10586936087176471915&amp;mkt=en-us) ⭐️ 7.0/10

路透社报道，英伟达已告知中国客户，将暂停向中国出货数款符合美国出口管制规定的 AI 芯片，消息来自两名未具名的知情人士。该报道未披露被暂停的具体芯片型号、涉及出货规模与暂停的生效时间，也未给出暂停的原因；英伟达及中国客户方面均未公开确认这一消息。由于上述产品本属于美国现行出口规则下允许对华销售的范围，此次暂停与现行管制规则之间的具体关系目前仍不明确。

rss · Bing News - NVIDIA and China · 12月14日 21:25

**「背景」** 英伟达此前长期奉行尽可能扩大对华销售、并专门设计符合美国出口管制门槛的“合规版”芯片供中国客户采购的策略，路透的报道把此次暂停出货描述为该战略的重大逆转（tool-2-2）。据面向英文读者的汇总报道，被点名的合规型号包括 L20、RTX Pro 5000 和 RTX Pro 6000D，原定 12 月的 RTX Pro 5500 交付计划也一并取消（tool-2-1）；不过这些具体型号尚未出现在本条单句、匿名信源的原始报道中，属于其他渠道的补充信息，其准确性与适用范围仍待确认。

**「影响」** 若暂停属实，中国客户将连本已符合美国出口规则的芯片也买不到：路透报道点名的品类包括 L20 与 RTX Pro 6000D，一名消息人士还称英伟达已取消 RTX Pro 5500（tool-3-1），这意味着合规对华销售的 SKU 通道进一步收窄，已下达订单的交付和后续供货安排都需重新确认（tool-3-2、tool-3-3）。不过该消息来自两名匿名人士、英伟达尚未确认，暂停覆盖的具体型号、持续时间和恢复条件都还不确定，采购方短期内只能转向既有库存或其他替代方案。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://theintelligent.us/international/2026/nvidia-suspends-shipments-compliant-ai-chips-china">Nvidia suspends shipments of compliant AI chips to China</a></li>
<li><a href="https://finance.yahoo.com/technology/ai/articles/exclusive-nvidia-halts-china-shipments-050918960.html">Exclusive- Nvidia halts China shipments of AI chips that comply with...</a></li>
<li><a href="https://alfw.ai/article/nvidia-halts-china-compliant-chip-shipments/">Reuters: Nvidia Pauses China Shipments of Compliant Chips | alfw. ai</a></li>
<li><a href="https://www.usa-pulse-news.online/2026/12/nvidia-halts-china-ai-chip-shipments.html">Nvidia Halts China AI Chip Shipments in Major Reversal</a></li>
<li><a href="https://finance.yahoo.com/technology/ai/articles/exclusive-nvidia-halts-china-shipments-050918960.html">Exclusive- Nvidia halts China shipments of AI chips that comply with...</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#中国市场`, `#供应链`

---

<a id="item-chip-news-2"></a>
### [报道称被禁英伟达芯片正用于中国部分国防项目](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b2171ec5422481c8eb675ba75976ebe&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fbanned-nvidia-chips-now-powering-some-chinese-defense-projects%2far-AA2jAinc&amp;c=8227819771922331788&amp;mkt=en-us) ⭐️ 6.0/10

据 CBS News 获得的一份报告，原本应被禁止对华销售的英伟达芯片，目前正被用于中国的多个国防项目。该消息来源为 Bing News 聚合的一条一句话摘要，未给出涉事芯片的具体型号、数量、涉及的国防项目名称、交付时间，也未说明相关出口管制条款或生效日期。因此，现阶段只能确认存在这样一项经由媒体转述的指控，其真实性与规模均无法从所给材料中核实。

rss · Bing News - NVIDIA and China · 12月15日 06:43

**「背景：受限芯片与既往采购记录」** 此次涉及的芯片属于美方出口管制下本不应售往中国的型号；CBS News 查阅的中国政府采购记录显示，自 2023 年以来，中国军方为 300 多个项目寻求过英伟达芯片，其中包括性能更强、受管制的型号（tool-1-1）。在更近的时点，《纽约邮报》2026 年 11 月 27 日报道称，中文视频广告以每枚约 300 万美元兜售被禁的英伟达服务器，价格超过美国售价的五倍，此前调查发现这些处理器流入市场，华盛顿与英伟达双方随之收紧打击（tool-1-3）。

**「影响」** 由于报道未披露芯片型号、数量与时间节点，无法判断涉事芯片属于管制生效前已交付的存量设备、经由第三地转运的规避出货，还是获得了许可的合规销售；这一区分直接决定事件性质是执法漏洞、违规走私，还是不涉及管制变化的既有使用。在缺少这些要素的情况下，尚不能据此推断英伟达对华销售渠道或中国国产替代进程发生了任何具体变化。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cbsnews.com/news/nvidia-ai-chips-china-military/">As Nvidia chips grew in strength, China &#x27;s military... - CBS News</a></li>
<li><a href="https://nypost.com/2026/11/27/tech/chinese-ads-selling-banned-nvidia-servers-for-3m-as-jensen-huang-scandal-chokes-supply-market-is-crazy/">Exclusive | Chinese ads selling banned Nvidia servers for $3M as...</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#中国国防项目`

---

<a id="item-chip-news-3"></a>
### [报告称中国军方 300 余次寻求英伟达高端芯片](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b2171ec5422481c8eb675ba75976ebe&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2ftechnology%2fhardware-and-devices%2fchina-s-military-tried-to-get-nvidia-s-high-powered-chips-more-than-300-times-report%2far-AA2jBJXN&amp;c=13770933191986534746&amp;mkt=en-us) ⭐️ 6.0/10

一份基于中国政府公开采购记录的新分析称，中国军方曾数百次寻求获得英伟达的高性能芯片，报道给出的数字为 300 余次。这是分析方提出的说法，而非英伟达、美国监管机构或中方的官方确认；报道未披露所涉芯片的具体型号、寻求采购的时间范围，也未说明该分析由谁完成。现有的公开信息中，没有与该报道同步出现的新出口管制规则、许可决定或执法行动。

rss · Bing News - NVIDIA and China · 12月15日 05:28

**「背景」** 此次统计的时间起点可追溯到 2023 年：据 CBS 新闻报道，经重新查阅的中国政府采购记录显示，中国军方自 2023 年以来为 300 多个项目寻求 Nvidia 芯片，其中包含受美国出口限制的更高性能型号（tool-2-1）。提供该项分析的 WireScreen 报告称，其结论建立在 3800 余条中国军方采购记录之上，目的是还原受限 Nvidia GPU 的获取路径（tool-2-3）。也就是说，本次“300 余次”的说法并非新出现的采购行为，而是对 2023 年以来既有采购记录的一次集中梳理。

**「影响」** 由于该报道未附带任何新的许可、执法或规则变动，它本身并不改变英伟达芯片对华出货的现行限制，其作用限于为出口管制合规审查提供采购记录层面的佐证；在缺少具体型号与时间范围的情况下，尚无法判断被寻求的芯片是否属于已被禁止对华出口的类别。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cbsnews.com/news/nvidia-ai-chips-china-military/">As Nvidia chips grew in strength, China&#x27;s military emerged as ...</a></li>
<li><a href="https://wirescreen.ai/press/gpu-procurement">PLA&#x27;s Secret Nvidia GPU Procurement | WireScreen Report</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#中国军方采购`

---

<a id="item-chip-news-4"></a>
### [DeepSeek 升级主力模型，训练使用英伟达与华为芯片](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b2171ec5422481c8eb675ba75976ebe&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fchina-s-deepseek-releases-ai-model-upgrade-trained-on-nvidia-huawei-chips%2far-AA2jzTmK&amp;c=8811323125470108875&amp;mkt=en-us) ⭐️ 6.0/10

中国人工智能初创公司 DeepSeek 已发布其主力模型的升级版本，训练过程同时使用了英伟达和华为的芯片。该报道仅给出一句话描述，未披露模型名称、版本号、所用芯片的具体型号、训练规模或性能数据。报道也未说明英伟达芯片的获取是否经由出口管制下的合规渠道，以及华为芯片承担的算力比例。因此目前可确认的是 DeepSeek 发布了这一升级，而训练细节与性能提升幅度仍缺乏可核查的证据。

rss · Bing News - NVIDIA and China · 12月15日 00:03

**「背景」** DeepSeek 是一家以开源权重（open weights）大模型为核心的杭州 AI 公司，此前已推出多代主模型。据彭博社与《南华早报》报道，此次升级版于周一发布，价格保持不变，并通过 DeepSeek 官网、移动应用和 API 提供，且为开源权重模型，训练同时使用了华为与英伟达的芯片。现有材料未披露模型具体版本号、所用芯片型号及训练规模。

**「影响」** 若该升级确如报道所述在训练中同时采用英伟达与华为芯片，则表明在出口管制限制英伟达高端芯片对华供应的背景下，DeepSeek 仍部分依赖英伟达算力，同时引入华为作为替代来源；但由于报道未给出两类芯片的型号、用量比例与训练规模，尚无法判断国产替代在其训练栈中的实际权重，也无法据此评估对英伟达中国收入的替代程度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/DeepSeek">DeepSeek - Wikipedia</a></li>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-14/deepseek-releases-ai-upgrade-trained-on-nvidia-huawei-chips">DeepSeek Upgrades AI Model Using Nvidia , Huawei Chips Despite...</a></li>
<li><a href="https://www.scmp.com/tech/big-tech/article/3378051/deepseek-reveals-new-ai-model-trained-both-huawei-and-nvidia-chips">DeepSeek reveals new AI model trained on both Huawei and Nvidia ...</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#国产芯片`, `#AI 算力`, `#华为`, `#大模型`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [当 Trace 误判 All-Reduce：vLLM 的 Roofline 排查](https://vllm.ai/blog/2026-12-15-when-the-trace-blamed-all-reduce) ⭐️ 9.0/10

rss · vLLM Blog · 12月15日 00:00

**「背景」** AMD 团队在 MI355X 上用 vLLM 服务 gpt-oss-120b（W4A8、MoE）时，TP8 prefill 的 rocprof trace 显示 QuickReduce/all-reduce 几乎占掉一半时间，看起来像主要瓶颈。作者强调，trace 只能说明时间被归到哪个区间，不能解释原因，于是先用物理上界检验这个归因。

**「方案」** 作者按 4096-token prefill 的 39 MB 两趟 BF16 传输、150–240 GB/s 带宽估算，all-reduce 搬运只需 0.16–0.26 ms，而 trace 的跨 rank stagger 为 7.81 ms，约大 30 倍，因此 collective 大部分在等待。重复运行显示 GPU 计算重复性在 0.7% 内，端到端吞吐却从 53.3 变到 42.9 req/s，慢跑出现 130–160 ms 主机空洞，集中在 \_fused\_add\_rmsnorm\_pad 附近；根因是 HIP graph 覆盖不全使部分 shape 回退 eager 派发，再叠加 CPU 争用。改用 AITER kernel 并扩大 graph capture 后，瓶颈 rank 时间从 6.11 s 降到 3.97 s（1.54x），样本 stagger 从 7.81 ms 降到 0.017 ms（约 460x）；更宽捕获把总时间 3.97 s 微调到 3.94 s，并把跨 rank 不平衡从 22.5% 降到 6–12%。重新 profile 后真正瓶颈是 W4A8 grouped MoE GEMM：decode 约达 76% 显存带宽 roofline，prefill 仅 24% 计算 roofline，同一 kernel 两端需相反优化。作者按 shape 调优 gfx950 W4A8 GEMM，并加 TP 感知的 MX-scale swizzle gate：TP1/TP2 用 swizzled，TP4/TP8 用 strided，因为 TP8 下 K=360 时 swizzled 填充到 512（+42.2%）而 strided 到 384（+6.7%）；28 个 TP4/TP8 配置中 strided 胜 23 个，decode 上最多快 19%。TP 度也有权衡：TP8 的 MoE block 比 TP4 慢约 2.4%，但 256 并发下 1K/1K、8K/1K 单实例吞吐分别达 1.12x、1.28x，代价是每 GPU 仅约 0.56x/0.64x。相比旧基线，32 个可比配置上 decode-heavy 最高提升 63%、prefill-heavy 最高 48%；作者提醒结果限于特定 MI355X/软件栈，且 HBM 流量为建模值而非计数器实测。

**「启示」** 作者的结论是：trace 只给出时间归属，roofline/物理上界判断该归属能否解释运行时，受控实验找出原因，再重新 profile 才能暴露下一个瓶颈；同一 kernel 或同一布局在不同工作负载与 TP 度下可能由赢变输。这个“trace 与应然成本之差”正是真实瓶颈的藏身处。

**标签**: `#profiling`, `#roofline analysis`, `#vLLM`, `#MoE GEMM`, `#tensor parallelism`

---

<a id="item-tech-blog-2"></a>
### [RAD-TFM：自适应合成数据适配表格基础模型](https://huggingface.co/blog/ibm-research/rad-tfm) ⭐️ 8.0/10

rss · Hugging Face Blog · 12月15日 15:13

**「背景」** 表格基础模型（TFM）通过上下文学习，用一个预训练模型对未见表格直接预测，无需逐任务拟合；其预训练依赖结构因果模型生成的合成任务。但传统做法在训练前固定合成数据分布，未必覆盖医疗、金融等真实领域的任务，模型也会存在系统性盲点。

**「方案」** 作者在 NeurIPS 2026 工作 RAD-TFM 中，把合成训练分布本身当作优化对象：引入对抗搜索寻找“最优性间隙”大的任务，即 TFM 相对贝叶斯最优预测器的超额损失——因最优损失难算，改用 XGBoost 或其他基础模型作为强基线来估计下界，从而区分“模型可改进的任务”与“本身不可学的任务”。同时用分布鲁棒优化（DRO）约束对抗分布靠近代表目标真实数据集的参考分布；该参考分布由元特征、贝叶斯优化和最优传输构造，使合成生成器嵌入与真实数据相似。训练在搜索与继续训练间交替，无需改动 TFM 架构或推理流程。作者报告在 TabPFN V2 和 TabICL V2 上，仅用不到 10 万个新增合成数据集（不足原始预训练量 0.1%）即最高提升 10.8 个百分点归一化 AUC；在 70 个数据集的 TabPertNet 上，使 TabPFN V2 在 18 个数据集上超过原先更强的传统算法，而常规微调仅 1 个。扩展到 NVIDIA Kumo 时，诊断出其“缺失概率依赖数值本身”的弱点，用每次 1.5 万个合成数据集继续训练，把该机制下的胜率从 12% 提到 92%，平均 log-loss 差从 +0.022 转为 −0.016；在注入同一缺失机制的 40 个真实数据集上，77% 缺失率下胜率由 30% 翻倍至 60%，AUC 提升 1.7 个百分点，PhysioNet 2019 早期脓毒症预测中也全面超过参考模型。作者也指出局限：效果受合成生成器族表达力约束，非时序生成器再重加权也无法弥补外汇任务中缺失的时间结构。

**「启示」** 作者的结论是，提升表格基础模型未必只能靠更多数据，而可以主动设计数据：先诊断模型弱点，再围绕真实领域分布生成针对性合成任务，从而以极低数据量把通用模型变得更强、更稳健、更专用。

**标签**: `#tabular foundation models`, `#synthetic data generation`, `#distributionally robust optimization`, `#in-context learning`, `#missing data`

---

<a id="item-tech-blog-3"></a>
### [Ash 在 8 GB Jetson 上驱动真实机械臂](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) ⭐️ 6.0/10

rss · Hugging Face Blog · 12月15日 15:47

**「背景」** 机器人策略通常依赖昂贵的人工遥操作数据，而 π0.5 等大模型又难以装进 8 GB 边缘设备。作者想验证：能否让一个更小的策略模型，用仿真中学到的技能，直接在低成本 SO-101 真实机械臂上完成任务。

**「方案」** 作者把 Ash-Droid（1.51B 参数，比 π0.5 的 3.62B 少 58%）微调到 SO-101，任务是把笔放进杯子、把零食条递给人的手。训练数据不来自真机遥操作，而来自自定义 MuJoCo 数字孪生：脚本专家按物体精确位置执行任务，并加入抓取失败重试等恢复片段；再用 NVIDIA Cosmos 把约 60% 画面改成真实桌面风格、40% 随机化光照纹理背景。微调在常规目标外加了抖动惩罚，最终检查点每任务见过 160 个仿真回合加 240 个 Cosmos 渲染回合，之前还用公开社区数据做过通用 SO-101 微调。真实运行时，机械臂旁的 Jetson Orin Nano Super 本地完成推理，输入只有两路相机图像和文本指令；作者引述首篇博文称该板 TensorRT 下每决策 230 ms、约 21 W、约 5 焦耳。在 RTX 5080 上，同一检查点中位决策 78 ms 对 π0.5 的 131 ms，显存 3.3 GB 对 7.6 GB，快 1.7 倍、小 2.3 倍。不过作者只展示两个任务片段，没有成功率，基准也不衡量任务成败，Jetson 数字来自前作，检查点尚未发布。

**「启示」** 作者的核心论点是：若物理引擎、脚本专家和视频模型能为新机械臂与新任务生成训练数据，且模型小到可部署在机械臂自带计算机上，更多团队就能在自有硬件上运行有能力的机器人策略。但这仍是早期验证，真实成功率、更平滑运动和更稳健抓取尚待测量。

**标签**: `#sim-to-real transfer`, `#robot learning`, `#vision-language-action models`, `#edge inference`, `#Jetson Orin`

---
{% endraw %}
