---
layout: default
title: "Horizon Summary: 2026-12-16 (ZH)"
date: 2026-12-16
lang: zh
---

{% raw %}
> 从 103 条内容中筛选出 12 条重要资讯。

---

**科技新闻**
1. [谷歌发布 Gemini Decision 2 决策模型](#item-tech-news-1) ⭐️ 8.0/10
2. [AI 攻击工具被指放大攻击面，防御仍靠人工](#item-tech-news-2) ⭐️ 7.5/10
3. [Anthropic 与 OpenAI Go SDK 使二进制增大 75 MB](#item-tech-news-3) ⭐️ 7.5/10

**AI 资本与企业**
1. [路透：英伟达据称暂停对华出货多款符合美国出口规定的 AI 芯片](#item-finance-news-1) ⭐️ 8.0/10
2. [Semafor：英伟达据报为甲骨文提供 157 亿美元设备融资](#item-finance-news-2) ⭐️ 8.0/10

**全球芯片**
1. [英伟达据报暂停对华出货部分未受限 AI 芯片及 RTX Pro 5500](#item-chip-news-1) ⭐️ 8.0/10
2. [海光信息发布深算四号（DCU-4G）加速芯片，主攻大模型训练与推理](#item-chip-news-2) ⭐️ 7.0/10
3. [报道称中国军方在 304 笔交易中寻求英伟达芯片](#item-chip-news-3) ⭐️ 6.0/10

**科技博客**
1. [MI355X 上 Kimi K3.1 Pro 多节点分离式推理](#item-tech-blog-1) ⭐️ 8.0/10
2. [RAD-TFM：自适应合成数据适配表格基础模型](#item-tech-blog-2) ⭐️ 8.0/10
3. [NVIDIA Kumo-Labs TLP 把表格接入大语言模型](#item-tech-blog-3) ⭐️ 7.0/10
4. [Ash：8GB Jetson 驱动真实机械臂的仿真技能](#item-tech-blog-4) ⭐️ 5.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [谷歌发布 Gemini Decision 2 决策模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) ⭐️ 8.0/10

谷歌研究博客发布了名为 Gemini Decision 2 的新模型，相关条目于 2026 年 12 月 15 日出现在 Hacker News，讨论帖约 420 分、120 条评论。但可供核对的材料中只有指向 artificialanalysis 评测页的链接，没有公告正文所附的基准表、定价、版本号或能力说明，因此该模型的具体规格与官方主张目前无法验证。以下内容均为社区评论者的个人实测与推测，不代表官方数据。

hackernews · ravenical · 12月15日 22:07 · [社区讨论](https://news.ycombinator.com/item?id=50911482)

**「背景」** Gemini Decision 2 是 Google 决策模型产品线的新版本，接替 Gemini Decision 1，定位为面向 Decisions API 的专用模型，而非通用聊天模型。按 Google 发布页和第三方模型页的描述，它提供更快的多模态路由、更低延迟与 256K 上下文，并面向推理、工具路由、聚类、排序和长上下文评估等任务；另有介绍称其可分析多模态数据并在毫秒级返回概率分数，且不产生输出 token 成本。上述能力细节主要来自厂商与聚合页面自述，尚未见独立基准验证。

**「对调用方的影响」** 对做决策类调用的开发者而言，关键变化在计费与延迟结构：按谷歌官方说法，Gemini Decision 2 可毫秒级对文本、图像、音频和视频打分，且不收取输出 token 费用，这意味着高吞吐的打分或分类管线成本主要由输入量与调用次数决定，而非输出长度。不过有开发者在评论中对比称，其实际开销仍约为 gemini-2.5-flash-lite 的两倍，也高于 Jev，因此批量任务在迁移前最好先按自身调用量核算成本。

**「社区讨论」** 一位评论者称，在自己用于识别硬币类型与年份的图像抽取任务上，该模型对更大数据集取得了约 93% 的年份与类型准确率，但仍比 gemini-2.5-flash-lite 贵约两倍，并承认自己可能用法不当（一次性给出 130 个候选年份让其从中选择）。另一位评论者认为分数尚可，但价格是 Jev 的两倍以上，对常见的快速一次性决策流水线来说难以接受；也有人推测 Jev 实为 Qwen 3.5 且存在针对基准的过拟合，这属于未经证实的个人判断。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/">Gemini Decision 2 : A frontier decision model</a></li>
<li><a href="https://openrouter.ai/google/gemini-decision-2">Gemini Decision 2 - API Pricing &amp; Benchmarks | OpenRouter</a></li>
<li><a href="https://reymer.ai/news/gemini-decision-2-release">Релиз Gemini Decision 2 : специализированная модель Google ...</a></li>
<li><a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/">Gemini Decision 2 : A frontier decision model</a></li>

</ul>
</details>

**标签**: `#Gemini`, `#Google`, `#frontier-models`, `#LLM-benchmarks`, `#model-release`

---

<a id="item-tech-news-2"></a>
### [AI 攻击工具被指放大攻击面，防御仍靠人工](https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/) ⭐️ 7.5/10

安全媒体 Krebs on Security 于 12 月 16 日刊文，把 AI 攻击工具形容为对技术债发出的“追加保证金通知”：攻击侧可自动化并依据上一次反馈继续寻找漏洞，持续扩大攻击面，而防守侧响应仍以人工为主。由于该条目只有标题与评论区转述、没有正文内容，文中并未给出具体工具名称、版本、实测数据或量化指标，因此“攻击自动化领先于防御自动化”目前属于文章观点与从业者转述，而非可独立核实的披露。

hackernews · notfried · 12月16日 03:26 · [社区讨论](https://news.ycombinator.com/item?id=50914441)

**「背景」** ARTEX 是一款基于 AI 的自主渗透测试工具，据 Krebs on Security 报道，它于 2026 年 7 月首次在 GitHub 上发布。近期此类易用的 AI 攻击平台大量涌现，FBI 也随之加入多家安全公司的行列，警告自动化攻击出现激增。报道指出，这类工具之所以频频得手，主要靠发现陈旧的配置错误，而非利用新型「零日」漏洞。

**「对防守方的影响」** 对防守方而言，直接后果是响应环节成为瓶颈：CISA 已将 ARTEX、Cairn、PentAGI、HexStrike 等由大模型驱动的“智能体攻击框架”列为攻击者使用的工具 \[tool-3-3\]，而据 AI Threat Watch 报道，开源框架 ARTEX 已被用于针对韩国金融机构的真实入侵 \[tool-3-2\]。这意味着暴露面较大的机构需要优先把告警分诊、隔离等处置步骤自动化，并清理长期暴露在公网的旧系统，否则人工逐案排查的速度难以匹配攻击节奏。

**「社区讨论」** 评论者 achristenson 质疑在保持互联网开放互联的前提下是否还有长期解，并提出减少暴露面、敏感系统离线部署等方向；damowangcy 追问为何缺少与攻击工具对应的自动化防御，推测前沿安全模型多为闭源限制了在其之上开展研究，同时指出攻击次数比技术债更容易量化；ashu1461 则称其所在组织已为几起此类事件投入大量应急时间。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/">AI Attack Tools are Making Margin Calls on Tech Debt</a></li>
<li><a href="https://www.explainx.ai/blog/krebs-ai-attack-tools-margin-calls-tech-debt-artex-hunt-12000-hosts-december-2026">Krebs: AI Attack Tools Are &quot;Making Margin Calls&quot; on Tech Debt ...</a></li>
<li><a href="https://cybersecuritynews.us/news/ai-attack-tools-are-making-margin-calls-on-tech-debt">AI Attack Tools are Making Margin Calls on Tech Debt</a></li>
<li><a href="https://ai-threat.watch/aof/artex/">ARTEX : agentic offensive framework | AI Threat Watch</a></li>
<li><a href="https://www.bleepingcomputer.com/news/security/cisa-warns-of-hackers-using-ai-tools-to-target-federal-agencies/">CISA warns of hackers using AI tools to target federal agencies</a></li>

</ul>
</details>

**标签**: `#AI security`, `#cybersecurity`, `#automated attacks`, `#tech debt`, `#AI governance`

---

<a id="item-tech-news-3"></a>
### [Anthropic 与 OpenAI Go SDK 使二进制增大 75 MB](https://jo3-l.dev/posts/chonky-sdk/) ⭐️ 7.5/10

一篇 Hacker News 讨论所链接的技术博文指出，Anthropic 与 OpenAI 的 Go SDK 会给二进制文件增加约 75 MB，并分析了方法裁剪失效与传递依赖膨胀的原因。一位自称在 OpenAI API 团队工作的评论者确认了该问题，称已提交将体积减少约 20% 的 commit，并正在评估进一步优化，甚至可能推出只含 Responses API 端点的轻量包；这些说法来自其评论和链接提交，未经独立验证。多位开发者则主张直接用 HTTP 调用 REST API 以避开 SDK 开销。

hackernews · jo3\_l · 12月15日 16:19 · [社区讨论](https://news.ycombinator.com/item?id=50906767)

**「背景」** Go 链接器的死代码消除只做到函数粒度，被接口、反射或注册表间接引用的方法会被视为可能被调用而保留下来，这使依赖链中的此类包无法被裁掉。作者在原文中解释的正是这种“方法裁剪”（method pruning）失效的机制，而后续分析也把 SDK 体积归因于此，而非单纯的依赖数量。

**「对 Go 开发者的实际影响」** 体积膨胀的根源并非依赖数量：包级别的 go-cmp 比较器会调用 reflect.Type.Method，导致只要导入 genai，就足以让两家 SDK 中大量未被调用的方法无法被裁剪掉。有开发者在讨论中报告，正是 html/template、gRPC 经 x/net/trace 引入的依赖等因素共同阻断了方法裁剪，逐一清除后其应用从超过 120 MB 降到 80 MB——这意味着同时使用两家 SDK 的 Go 项目，值得在升级依赖前先排查哪些导入关闭了方法裁剪，再决定是保留 SDK 还是改用直连 REST 的轻量客户端。

**「社区讨论」** 评论区意见分歧明显：有开发者称在自家的 Go 桌面应用中同时集成多个厂商 SDK，仍把各平台下载体积控制在约 30 MB，并指出 html/template 只是阻止方法裁剪的四个因素之一，gRPC 的 x/net/trace 等依赖也会拖累体积；另有人建议完全不用 SDK，改为直接调用 API，称支持七个提供方仅增加约 0.2 MB。这些均为个人经验与主张，未经第三方验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://jo3-l.dev/posts/chonky-sdk/">The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB</a></li>
<li><a href="https://explainx.ai/blog/anthropic-openai-go-sdks-75-mb-binary-bloat-reflection-dead-code-hn-december-2026">Anthropic and OpenAI Go SDKs: 75 MB Binary Bloat Explained ...</a></li>
<li><a href="https://news.ycombinator.com/item?id=50906767">The Anthropic and OpenAI SDKs blew up my Go binary size by 75 MB</a></li>

</ul>
</details>

**标签**: `#Go`, `#AI SDKs`, `#developer tooling`, `#binary size`, `#dependency bloat`

---

## AI 资本与企业

<a id="item-finance-news-1"></a>
### [路透：英伟达据称暂停对华出货多款符合美国出口规定的 AI 芯片](https://news.google.com/rss/articles/CBMixAFBVV95cUxNNmRoMWVWS1JkVGpidHRvV2FVclBnbktER1FTdUJkMXZGNlI0bDdFWExqRkZoSmUxR3RkNEJwaTEzUkNKenZzbEk4eTA1LTNFbUZSYTlLcHZkS2ZoLWhDbG1WSzE2QnVEeXNTb1ltXzdhOEZxRUNJRENkMTZnbGJiZ01icjZlR0dDdmhXeTgwRDUzWmwxc1I0ZjJsTmtZMVhHTm1WWDEzUkRSaTUwcThrME5aSEh1MVFfQlhwVTF0dmNPb3lr?oc=5) ⭐️ 8.0/10

路透社援引知情人士的独家报道称，英伟达已停止向中国出货数款符合美国出口管制规定的 AI 芯片。该报道未披露具体芯片型号、出货规模或暂停的起止时间，英伟达方面也尚无公开确认。

google\_news · Reuters · 12月16日 03:13

**「背景」** 美国对先进人工智能芯片实施出口管制，限制哪些芯片可销往中国；英伟达此前仍获准向中国客户销售几款符合这些规定的芯片。

**「影响」** 若路透社援引知情人士的报道属实，依赖英伟达芯片的中国数据中心和人工智能企业将被迫转向华为等本土供应商；路透社 2026 年 10 月援引一份报告称，受美国出口管制影响，英伟达在中国数据中心 AI 芯片市场的份额已在 2026 年上半年降至 34%。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://money.usnews.com/investing/news/articles/2026-12-15/exclusive-nvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-export-rules-sources-say">Exclusive-Nvidia Halts China Shipments of Several AI Chips ...</a></li>
<li><a href="https://www.cnbc.com/2026/12/15/nvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-export-rules-sources-say.html">Nvidia halts China shipments of several AI chips that meet U ...</a></li>
<li><a href="https://www.reuters.com/business/retail-consumer/nvidias-china-ai-chip-share-falls-huawei-closes-gap-report-finds-2026-10-13/">Nvidia&#x27;s China AI-chip share falls as Huawei closes gap ...</a></li>

</ul>
</details>

**标签**: `#Nvidia`, `#AI chips`, `#export controls`, `#China`, `#semiconductors`

---

<a id="item-finance-news-2"></a>
### [Semafor：英伟达据报为甲骨文提供 157 亿美元设备融资](https://news.google.com/rss/articles/CBMizAFBVV95cUxQNGlRcDc1aXNlVk93SVdWeGFJZkxpSmg1ZXBOYzgtN0VUTlZ1cEpmcTB0OUZvSXBpcGVXWkxiV1lVcGhMMWh1NEFyaXVyS2pac2JYZ3ZpVkprMHFHeW04dTI2TGY4TC1vOTFUZXpvWTk1YTRRM1cwX1pkTVpfclM5QlE3OW85a2UzTlhKdGs5TTFzOFlDMUMxc1NUQkk0RDhBQjhfVm1Va2YwbG1EWDdseVV4Y3hUZktfTmdlR3RIWmJNZ2Zib0g5Q2kyR0Y?oc=5) ⭐️ 8.0/10

据路透社援引 Semafor 的报道，英伟达据称为甲骨文提供了 157 亿美元的设备融资；该消息来自二手报道，尚未获得相关公司确认，具体条款和融资形式未披露。

google\_news · Reuters · 12月15日 22:05

**「背景」** 这种安排被称为“供应商融资”，即芯片供应商出钱帮客户购买设备；据 Semafor 记者 Rohan Goswami 报道，Nvidia 正以更优惠的融资条件和更宽松的交付要求争取美国关键客户，以支撑自身订单量，而 Oracle 是采购其芯片建设数据中心的云计算厂商之一。

**「影响」** 据 Semafor 报道，这笔 157 亿美元为有担保的供应商贷款、利率 5.5%，意味着 Oracle 用于 AI 数据中心的设备采购有相当部分由供应商 Nvidia 自己出资，Nvidia 既是卖方也是债权人，其相关收入因此与 Oracle 后续的还款能力挂钩。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://stockanalysis.com/stocks/nvda/">NVIDIA (NVDA) Stock Price, Chart &amp; News</a></li>
<li><a href="https://www.kommersant.ru/doc/9186034">Semafor : Nvidia предоставила Oracle финансирование на $ 15 ...</a></li>
<li><a href="https://cryptobriefing.com/nvidia-oracle-supplier-loan-data-center/">Nvidia reportedly believed to be behind Oracle’s $15.7 ...</a></li>

</ul>
</details>

**标签**: `#AI datacenter financing`, `#Nvidia`, `#Oracle`, `#supplier financing`, `#AI infrastructure capital`

---

## 全球芯片

<a id="item-chip-news-1"></a>
### [英伟达据报暂停对华出货部分未受限 AI 芯片及 RTX Pro 5500](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b225eb81dda4b309adf03c61351fcde&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fnvidia-spent-years-fighting-to-keep-china-sales-alive-now-its-halting-shipments-of-ai-chips-washington-hasnt-banned%2far-AA2jCbC9&amp;c=9168546250130543244&amp;mkt=en-us) ⭐️ 8.0/10

据该报道，英伟达（Nvidia）正在暂停向中国出货数款现有 AI 芯片，以及尚在计划中的 RTX Pro 5500，尽管这些产品并未被华盛顿列入禁止出口的范围。报道称，计划中的 RTX Pro 5500 从中国科技企业获得的订单据称超过 350 亿美元，该数字为报道中的说法，未经英伟达或买方确认。这是一则单句、以“据报道”为来源的更新，未披露涉及的具体型号清单、暂停出货的生效时间或是否属于长期安排，英伟达方面也没有公开确认。因此，此举目前应视为报道中的企业出货决定，而非美国政府新出台的出口管制规则。

rss · Bing News - NVIDIA and China · 12月15日 11:10

**「背景」** 此次涉及的并非全新产品：据 CNBC 引述路透社报道，中国科技企业字节跳动、阿里巴巴和腾讯此前合计下单超过 300 万块 RTX Pro 5500，按标价计算总额超过 350 亿美元，而这一订单信息最早于 10 月由路透社披露。TechPowerUp 引述路透社的报道则把此次停供的产品范围列为 L20、RTX PRO 5000、RTX PRO 5500 和 RTX PRO 6000D 四款，均属英伟达面向专业可视化与工作站的高端产品线。这些型号此前正是为符合美国出口管制要求而设计并获准对华销售的，因此本轮停供发生在管制清单之外，而非新一轮禁令的直接结果。

**「影响：合规型号停供，中国客户需另寻替代」** 此次被暂停发货的 L20、RTX Pro 5000、RTX Pro 6000D 本身仍处于美国出口管制允许销售的范围内，因此断供并非监管强制，而是英伟达自行决定，结果是已下单的中国客户在这些合规型号上短期内无法再通过原有渠道提货，只能转向替代供应方案。对英伟达而言，这等于主动放弃其长期设法维持的对华合规销售收入，也与其此前“尽量扩大对华销售”的策略相反；被寄予厚望、据称获得逾 350 亿美元中国订单的 RTX Pro 5500 也在停供之列，但具体停供范围与持续时间尚未公布。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/15/nvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-export-rules-sources-say.html">Nvidia halts China shipments of several AI chips that meet U ...</a></li>
<li><a href="https://www.techpowerup.com/355841/nvidia-halts-rtx-pro-5500-and-rtx-pro-6000d-shipments-to-china">NVIDIA Halts RTX PRO 5500 and RTX PRO 6000D Shipments to China</a></li>
<li><a href="https://wire.fusion-42.com/stories/6efa4b06-3c1b-4831-b592-55557bd0bb65">Nvidia halts China shipments of AI chips that comply… | Fusion42</a></li>
<li><a href="https://www.taipeitimes.com/News/biz/archives/2026/12/16/2003869526">Nvidia halts some China AI shipments - Taipei Times</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#RTX Pro 5500`, `#中国市场`

---

<a id="item-chip-news-2"></a>
### [海光信息发布深算四号（DCU-4G）加速芯片，主攻大模型训练与推理](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b225eb99fe24b8ab97d7d9c5b07cb23&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20261216A06P6U00&amp;c=14966101931518111230&amp;mkt=en-us) ⭐️ 7.0/10

12 月 15 日，海光信息在北京举行的光合组织 2026 人工智能创新大会（HAIC 2026）上发布新一代加速芯片深算四号（DCU-4G），面向大模型训练、高通量推理及多智能体应用。海光信息称该产品在芯片架构、计算性能、显存及互连能力上取得新突破，并将其定位为面向高端 GPU 市场的国产旗舰产品。海光信息董事长历军在会上表示，未来算力的竞争并不只是单颗芯片峰值性能的竞争。需注意，报道未给出制程节点、显存容量与带宽、算力数值，也未披露量产或出货安排，因此这属于厂商发布，而非经实测或已规模交付的产品里程碑。

rss · Bing News - China domestic chips · 12月15日 11:53

**「背景」** 深算四号（DCU-4G）沿用海光信息深算系列 DCU 的编号序列，来源报道以“新一代”与“四号”的表述将其描述为该公司在自有 AI 加速芯片线上的又一次代际更新，而非其首次进入 AI 加速芯片领域。不过该报道并未给出可与此前产品对比的制程、显存容量/带宽或算力指标，本次发布相对上一代产品的具体提升幅度尚无法核实。

**「影响」** 海光信息在 12 月 14 日的公告中称，深算四号（DCU-4G）已完成内部功能测试与性能摸底、结果符合设计预期，并已送样（tool-2-1）。也就是说该产品目前处于客户送样验证阶段而非量产出货，国产大模型训练算力能否在高端 GPU 市场实际补位，取决于后续验证与量产节奏；由于发布报道与公告均未给出制程、显存容量与带宽、算力及出货数据，采购方暂时无法据此完成容量与兼容性规划。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://finance.sina.com.cn/tech/digi/2026-12-14/doc-inkecckn7834869.shtml">海光信息：新一代 DCU 深算四号已送样，满足大规模参数的模型训练及高...</a></li>
<li><a href="https://news.sciencenet.cn/htmlnews/2026/12/576413.shtm">海光信息发布新一代国产高端GPU“深算四号”—新闻—科学网</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#AI 算力`, `#海光信息`, `#加速芯片`, `#大模型训练`

---

<a id="item-chip-news-3"></a>
### [报道称中国军方在 304 笔交易中寻求英伟达芯片](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b225eb81dda4b309adf03c61351fcde&amp;url=https%3a%2f%2fwww.outlookindia.com%2finternational%2fchinas-military-sought-nvidia-chips-in-304-deals-despite-us-export-curbs-report&amp;c=6775120539415923107&amp;mkt=en-us) ⭐️ 6.0/10

有媒体报道称，2023 年 6 月至 2026 年 9 月期间，中国军方单位及相关机构在 304 笔交易中尝试获取英伟达（Nvidia）芯片，尽管美国对华实施出口管制。该报道属于媒体消息，目前流出的内容被截断，未披露涉及的具体芯片型号、交易金额、采购渠道或是否实际成交，因此这 304 笔“交易”究竟是询价、意向还是已交付订单尚无法确认。报道同时强调，美国可以限制英伟达向中国销售什么，但未能阻止中方相关机构提出采购需求。由于缺少可核实的细节和官方回应，上述数字应视为未经证实的报道说法，而非已执行的出口许可或已完成的交易记录。

rss · Bing News - NVIDIA and China · 12月15日 16:55

**「背景：管制在先，采购窗口横跨三年」** 这一调查覆盖的时间窗口自 2023 年 6 月起算，即美国对华先进 AI 芯片出口管制已经生效之后；报道指出，304 项涉及英伟达芯片的采购中，有 64 项涉及已被美国出口限制覆盖的硬件，说明相关受限品类并非新增，而是既有管制清单内的产品仍出现在中国军方的采购记录中（tool-2-1、tool-2-3）。CBS 新闻获分享的同一份报告称，这些本应被禁止对华出售的英伟达芯片被用于中国若干国防项目（tool-2-2）。需要注意的是，上述数字与定性均出自同一份调查报道的多个转述版本，目前尚无美方或英伟达方面的官方确认。

**「影响」** 由于美国出口管制禁止英伟达直接向中国军方相关实体出售受控芯片，报告所述 304 笔采购需求无法通过正规许可渠道满足，实际效果是把交易推向第三国转运等规避路径：据公开报道，台湾方面已于 2026 年 8 月就 130 台英伟达 B300 服务器走私案起诉 9 人，其中包括英伟达与美超微（Supermicro）员工，其中 74 台经印度尼西亚和日本流向中国买家（tool-3-2）。在供应端，有报道称英伟达已要求云合作伙伴将中国相关业务控制在新业务的 49% 以内，即中国训练负载在新增加容量中的占比受限，该规则的作用在于抬高东南亚新增算力被中国订单填满的难度（tool-3-1）。需要说明的是，上述均为媒体报道，尚无监管机构或公司的正式决定予以确认。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.hindustantimes.com/world-news/chinese-military-sought-nvidia-chips-304-times-in-past-3-years-64-for-restricted-hardware-report-101797402522160.html">Chinese military sought Nvidia chips 304 times in past 3 ...</a></li>
<li><a href="https://www.cbsnews.com/news/nvidia-ai-chips-china-military/">As Nvidia chips grew in strength, China&#x27;s military emerged as ...</a></li>
<li><a href="https://www.yahoo.com/news/us/articles/records-chinas-military-sought-nvidia-124047316.html?fr=sycsrp_catchall">Records: China&#x27;s Military Sought Nvidia Chips for 304 Projects</a></li>
<li><a href="https://abhs.in/blog/nvidia-cloud-partners-51-percent-non-china-rule-ft-export-controls-2026">Nvidia Tells Clouds: Keep China Under 49% of New Business</a></li>
<li><a href="https://geniustechlab.com/posts/2026-08-26-nvidia-supermicro-b300-smuggling-taiwan-china-export-controls-2026">Taiwan Indicts 9: The Nvidia B300 Server Smuggling... | GeniusTechLab</a></li>

</ul>
</details>

**标签**: `#对华出口管制`, `#英伟达`, `#中国军方`, `#芯片出口`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [MI355X 上 Kimi K3.1 Pro 多节点分离式推理](https://vllm.ai/blog/2026-12-16-kimi-k31-pro-di-mi355x) ⭐️ 8.0/10

rss · vLLM Blog · 12月16日 00:00

**「背景」** 面向多轮智能体负载，Kimi K3.1 Pro 这类 2.8T 参数、1M 上下文的混合 MoE 模型把服务成本压到每 GPU 小时产出多少可用 token。作者指出，单节点方案让 prefill 与 decode 共享同一并行布局和 HBM 池，低并发下算力闲置，高并发多轮对话又耗尽 KV 容量。

**「方案」** 作者在 vLLM 中用多节点分离式推理拆开两阶段：prefill 保持 TP8/DCP8 与 MegaMoE EP8 以承载长上下文，decode 按交互性切换——低 ITL 用 DCP1、草稿 K=7，通过同轨 MoRI-IO 把 DCP8 分片转换为 DCP1；吞吐场景用 DCP8、K=4，并靠 SPF 准入和负载感知路由调度。约 1.8 TB/节点主机 DRAM 经 MoRI-UMBP 作为共享 KV 层，在 c264 供应 62.2% 的 prefill token，避免重算 100K+ 历史。作者还记录了一段先变慢再反转的调优：单独启用 MegaMoE EP8 使 128K 1P1D 基准慢 11%，原因是共享专家与 latent 上投影仍走 TP 集合通信、且大 batch 核默认 a8w4；将这两条分支本地复制并换用 Large-M 4-bit MXFP4 后，中位墙钟时间降低 14.7%。同时通过缓冲/权重去重、限制瞬时工作区和启动分配器整理，追回约 20.1 GiB/GPU 本地复制开销，在 0.95 显存利用率下保留 44.73 GiB prefill、72.60 GiB decode KV/GPU；分页表按 2 的幂分桶缓解 32 项内核缓存抖动，孤立 prefill 吞吐提升 25.7%。最终 2P3D c264 达 63.08M token/$、55.2 tok/s/用户，1P2D c64 为 38.01M、104.5 tok/s/用户，1P1D c8 流式速度 335.3 tok/s/用户但 P90 TTFT 为 27.6 s；相比单节点 MI355X，重叠交互点上每 GPU 吞吐与 token/$ 提升 21.9%–48.4%。吞吐扫描用校准合成接受曲线，真实权重 GSM8K 严格匹配为 97.88%–98.33%。

**「启示」** 作者的核心结论是：在 MI355X 上把 prefill/decode 拆分、按场景配置并行度与 P:D 比例，并将被驱逐的 KV 历史下沉到主机 DRAM，可同时抬高每 GPU token 产出和交互速度。不过这些端到端数字来自单次 3,600 秒基准与部分受控 A/B，作者也提醒参考价格和合成接受曲线不等同于独立复现。

**标签**: `#disaggregated inference`, `#vLLM`, `#AMD Instinct MI355X`, `#MoE serving`, `#KV cache offload`

---

<a id="item-tech-blog-2"></a>
### [RAD-TFM：自适应合成数据适配表格基础模型](https://huggingface.co/blog/ibm-research/rad-tfm) ⭐️ 8.0/10

rss · Hugging Face Blog · 12月15日 15:13

**「背景」** 表格基础模型（TFM）用结构因果模型生成的合成任务预训练，再以上下文学习（ICL）直接预测新表格；但固定的预训练分布未必覆盖医疗、金融等真实领域，也难针对不同模型的盲点。

**「方案」** 作者提出 RAD-TFM，把合成训练分布本身当作优化对象：用对抗搜索寻找“最优性差距”——TFM 相对 XGBoost 等强基线或其他 TFM 的额外损失——最大的 SCM 配置，再用分布鲁棒优化把重加权约束在由真实数据元特征和最优传输构建的参考分布附近，以兼顾可改进性与领域相关性。训练从预训练模型出发，交替搜索高差距配置并采样新合成数据继续训练，分布随模型演化，无需改动架构或推理。作者报告，用不到原预训练量 0.1% 的合成数据，TabPFN V2 在六个基准上归一化 ROC-AUC 最多提升 10.8 个百分点。在 NVIDIA Kumo 上，搜索定位到它不擅长“缺失概率依赖取值本身”的机制；每轮仅用 1.5 万个合成数据集适配后，相关新配置胜率从 12% 升至 92%，平均对数损失差由 +0.022 转为 −0.016，且未在 206 个真实数据集基准上整体退化。在注入 77% 此类缺失的真实数据上，Kumo 胜出比例由 30% 翻倍到 60%，AUC 提升 1.7 个百分点；随机缺失 60% 则几乎无总体变化。作者也指出局限：效果依赖合成生成器族的表达能力，非时序生成器无法补足外汇任务中缺失的时序结构。

**「启示」** 作者的核心结论是，提升表格基础模型不必只靠扩大数据，而应针对模型薄弱点和目标领域主动设计合成训练分布；这为把通用 TFM 稳健适配到具体行业提供了路径。

**标签**: `#tabular foundation models`, `#synthetic data`, `#domain adaptation`, `#distributionally robust optimization`, `#missing data`

---

<a id="item-tech-blog-3"></a>
### [NVIDIA Kumo-Labs TLP 把表格接入大语言模型](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model) ⭐️ 7.0/10

rss · Hugging Face Blog · 12月15日 18:00

**「背景」** 支付、理赔、订单和病历等大量运营数据以表格形式存在，而表格上的预测往往依赖表格之外的知识。大语言模型（LLM）处理表格通常要把行转成文本，这会丢失结构并迅速耗尽上下文窗口；表格基础模型（TFM）虽能开箱完成表格预测，却不擅长利用文本知识。作者因此提出：能否把 TFM 的表征能力与 LLM 的上下文学习能力结合起来？

**「方案」** NVIDIA Kumo-Labs TLP 借鉴 LLaVA 等视觉语言模型，把表格当作 LLM 的一种新输入模态。它用 Kumo Tabular 作为 TFM 读取带标签行和查询行，再由一个小型投影器把查询行的表征映射为 LLM 词嵌入空间中的少量 token；这些 token 占用的上下文与行数无关，因此 71,000 行的表格仍只需固定长度，而转成文本会超过 2100 万 token，远超 Nemotron 3 Nano 的 262K 上下文。提示的其余部分是普通文本，包括表描述、列名与注释、查询值以及类别到答案字母的映射，LLM 输出字母的概率即类别概率。训练时 TFM 和 LLM 用 LoRA 微调、投影器全量训练，并在表描述后和每列后各加入四个可学习的软提示 token。作者用基于世界知识结构化因果模型（WorldSCM）生成的合成表格与 LLM 撰写的富描述构建对齐语料，训练了 10,000 步、超过 100 万个合成样本。在 31 个来自 TabArena、BeyondArena 和 STRABLE 的分类数据集上，作者报告低标签行场景下 TLP 优于两个组件：二元分类 AUROC 相对 TFM 最高提升 22%、相对 LLM 提升 12%，且 TFM 需要 64 至 256 行才达到 TLP 仅用 2 行的效果。行数增多后 LLM 因上下文耗尽而明显退化，TLP 仍领先或与 TFM 相当，差距随行数缩小；在 LLM 仍可运行的最大上下文下，TLP 推理快 15 倍。

**「启示」** 作者认为，把表格基础模型的表征经投影器接入 LLM，能让文本描述在标注稀少时替代样本量，并使表格规模不再受 LLM 上下文窗口限制。但该研究模型只支持最多 10 类的分类任务，依赖表格与列的文本描述，且上述性能均为厂商自报结果。

**标签**: `#tabular-data`, `#in-context-learning`, `#multimodal-LLM`, `#foundation-models`, `#model-evaluation`

---

<a id="item-tech-blog-4"></a>
### [Ash：8GB Jetson 驱动真实机械臂的仿真技能](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) ⭐️ 5.0/10

rss · Hugging Face Blog · 12月15日 15:47

**「背景」** 机器人策略通常依赖真实遥操作采集数据，成本高昂；同时，大型视觉-语言-动作模型很难装进机械臂本地的低功耗计算设备。作者所在团队要验证 Ash-Droid 能否在 8 GB 的 Jetson Orin Nano Super 上，端到端控制低成本的 SO-101 机械臂。

**「方案」** 作者用 MuJoCo 搭建数字孪生，复现机械臂、垫子、物体和前摄像头，并校准模拟相机与真实画面；再由知道物体精确位置的脚本专家完成抓笔入杯、递能量棒等任务，同时覆盖抓取失败后重放、等待等恢复动作。约 60% 的仿真片段用 NVIDIA Cosmos 重渲染成贴近实际桌面的外观，40% 随机化光照、纹理和背景；最终每个任务约 160 条仿真加 240 条 Cosmos 渲染数据，共几百条，并加入动作抖动惩罚进行微调。作者称，没有在真实臂上录制任何演示。模型为 1.51B 参数，比原 π0.5 的 3.62B 少 58%，可在 8 GB Jetson 上运行；TensorRT 下每次决策 230 ms，整板约 21 W，约 5 J/决策。在 RTX 5080 上，相同服务器代码和输入、交替三次各 340 次决策，Ash-Droid 中位 78 ms，原 π0.5 为 131 ms，快 1.7 倍；显存 3.3 GB 对 7.6 GB，小 2.3 倍。演示只覆盖两个任务、一条臂和一张桌，且未给出真实成功率；SO-101 检查点尚未发布。

**「启示」** 作者的核心论点是：若物理引擎、脚本专家和视频模型能替代手工采数据，且策略模型小到可放在机械臂本地，更多团队就能用自己的硬件部署机器人策略。不过目前证据仍限于两个演示任务，成功率验证和更平滑、更稳健的抓取是下一步。

**标签**: `#robotics`, `#sim-to-real transfer`, `#edge AI inference`, `#vision-language-action models`, `#Jetson`

---
{% endraw %}
