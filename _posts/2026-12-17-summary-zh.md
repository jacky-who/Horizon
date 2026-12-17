---
layout: default
title: "Horizon Summary: 2026-12-17 (ZH)"
date: 2026-12-17
lang: zh
---

{% raw %}
> 从 98 条内容中筛选出 9 条重要资讯。

---

**科技新闻**
1. [Google 发布 Gemini Live 1 与 Gemini Live Duplex 1 实时语音模型](#item-tech-news-1) ⭐️ 8.0/10
2. [美国拟议法案要求下载部分 AI 模型须身份验证](#item-tech-news-2) ⭐️ 7.5/10
3. [路透独家：SpaceX 据称携手博通研发自研 AI 芯片](#item-tech-news-3) ⭐️ 7.5/10

**AI 资本与企业**
1. [谷歌拟付 10 亿美元并允许学校关闭 AI 模式，以了结 FTC 指控](#item-finance-news-1) ⭐️ 7.5/10

**全球芯片**
1. [美国务院电文据称发现至少 12 亿美元英伟达芯片被系统性转运至中国](#item-chip-news-1) ⭐️ 7.0/10
2. [习近平称特朗普在 G20 表示美方愿扩大对华算力芯片出口](#item-chip-news-2) ⭐️ 6.0/10
3. [被切断英伟达供应，中国 AI 企业担忧沦为“炮灰”](#item-chip-news-3) ⭐️ 6.0/10
4. [海光推出深算四号与 HSL 互联总线、HySwitch 2.0 交换芯片](#item-chip-news-4) ⭐️ 6.0/10

**科技博客**
1. [构建首个 Kiro Crew 应用：从分诊到人工合并](#item-tech-blog-1) ⭐️ 5.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Google 发布 Gemini Live 1 与 Gemini Live Duplex 1 实时语音模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) ⭐️ 8.0/10

Google 发布 Gemini Live 1 与 Gemini Live Duplex 1：前者面向生产环境的语音代理，后者通过 Live Interactions API（模型名 gemini-live-duplex-1）在 WebRTC 与 WebSocket 上提供双工多模态交互，支持异步工具调用与 Google Search 接地，可在 Google AI Studio 和 Gemini API 中试用，官方同时给出开发者文档、模型对比与定价。上述能力与可用范围均来自 Google 自己的发布说明，在手材料中没有独立基准或第三方验证。

hackernews · acossta · 12月16日 20:07 · [社区讨论](https://news.ycombinator.com/item?id=50925298)

**「背景」** 传统实时语音助手（包括 Gemini 应用中已有的 Gemini Live 语音功能）基本是半双工、轮流说话：等用户说完模型再回应，工具调用通常也同步阻塞。据 Google DeepMind 的模型卡，Gemini Live Duplex 1 主要基于 Gemini 3 Pro，其关键区别在于以全双工方式同时处理音频与视觉输入，而不必把各路信息切分后依次送入。

**「影响」** 对开发者而言，实际后果是实时语音代理出现两条并行路径：升级现有生产语音代理用 gemini-live-1，而通过 WebRTC/WebSocket 接入 Live Interactions API 的 gemini-live-duplex-1 目前仍只在 AI Studio 供试用。已有测试者反映 Duplex 版本通话数分钟后音频延迟、屏幕转录领先于所听内容，因此团队在替换现有语音管线前，应先在自己的网络环境下测量端到端延迟，并留意异步工具调用与 Search 接地的计费方式。评估时还需注意：Google 此次发布距 OpenAI 于 2026 年 12 月 11 日推出可原生读取音频与视频的 GPT-6.3 Astra 仅数日，两套 API 的形态与定价需要分别比较。

**「社区讨论」** HN 上有用户报告在 AI Studio 试用 gemini-live-duplex-1 几分钟后音频开始滞后，屏幕转录始终最新，于是出现“读到的领先于听到的”的错位感，其本人怀疑是 AI Studio 的界面问题；另一名用户称试用的 gemini-live-1 体验尚可。还有评论者提到 OpenAI 一周前才发布 Astra 的全双工音视频文本编码，对 Google 迅速跟进感到意外——这属于评论者的主观判断，非已验证事实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/">Gemini Live 1 and Gemini Live Duplex 1</a></li>
<li><a href="https://deepmind.google/models/model-cards/gemini-live-duplex-1/">Gemini Live Duplex 1 - Model Card — Google DeepMind</a></li>
<li><a href="https://www.unite.ai/openai-launches-gpt-6-3-astra-with-native-audio-and-video-perception/">OpenAI Launches GPT-6.3 Astra With Native Audio and Video ...</a></li>

</ul>
</details>

**标签**: `#Gemini`, `#realtime voice AI`, `#multimodal LLMs`, `#developer APIs`, `#Google`

---

<a id="item-tech-news-2"></a>
### [美国拟议法案要求下载部分 AI 模型须身份验证](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b2327417bd94faca87844cfc883af3a&amp;url=https%3a%2f%2fwww.yahoo.com%2fnews%2fpolitics%2farticles%2fbill-could-require-americans-show-172428482.html&amp;c=10075743957423922104&amp;mkt=en-us) ⭐️ 7.5/10

美国一项拟议中的法案要求民众在下载某些 AI 模型前出示身份证明，Hugging Face 的 CEO 与 Yann LeCun 等人已在一份请愿书上签名反对。请愿方由开放源代码 AI 支持者组成，他们认为身份核验会阻碍模型的公开获取与开发者使用。需要注意的是，该法案目前仍属提案，尚未成为法律，受管制的模型范围、核验方式与生效时间均未确定，上述内容仅来自简短的新闻提要，缺少法案原文细节。

rss · Bing News - AI Security &amp; Governance · 12月16日 09:24

**「背景」** 该提案（TRACE Act）延续了美国 AI 出口管制的思路转变：从此前主要限制芯片等硬件出口，转向追踪具体是谁下载了哪些模型与工具。据 Dealroom 报道，法案把中国开源模型列为重点对象，并要求 Hugging Face、GitHub 这类托管平台核实并登记上传或下载受覆盖模型、智能体及网络工具的人员身份；作为参照，Hugging Face 曾称 Qwen 系列模型在 2026 年前七个月被下载约 20 亿次，但下载量本身无法反映使用者身份与用途。

**「影响」** 若法案通过，受影响的不只是托管平台：Hugging Face、GitHub 一类站点需建立身份核验流程，而依赖这些渠道获取受范围限制的开放权重模型的开发者与企业，将不得不在下载或上传前完成实名/KYC 验证，为本地部署、离线使用等既有工作流增加合规步骤。需要注意的是，它目前仍只是提案，尚未生效，现阶段无需调整下载或分发操作；且据报道其范围针对来自中国等特定国家的模型，并非覆盖全部开源权重模型。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.androidheadlines.com/2026/12/open-source-ai-models-real-name-id-checks-bill.html">US Bill Requires Real-Name ID Checks for AI Downloads</a></li>
<li><a href="https://dealroom.co/news/181090-trace-act-would-require-id-checks-to-download-chinese-ai-models/">TRACE Act would require ID checks to download Chinese AI models</a></li>
<li><a href="https://www.yahoo.com/news/politics/articles/trace-act-put-kyc-open-140724835.html?fr=sycsrp_catchall">TRACE Act Would Put KYC on Open-Weight AI Downloads - Yahoo</a></li>
<li><a href="https://opentools.ai/news/trace-act-open-source-ai-model-registration-hugging-face-github-explained">TRACE Act explained: the bill that would make Hugging Face ...</a></li>

</ul>
</details>

**标签**: `#AI regulation`, `#AI governance`, `#open-source AI`, `#AI policy`

---

<a id="item-tech-news-3"></a>
### [路透独家：SpaceX 据称携手博通研发自研 AI 芯片](https://news.google.com/rss/articles/CBMiuwFBVV95cUxQdFFINHVCZm4zcDFHbHc1UjQ5a1lrNDRVLXZXbHlzc0RQaXhNMWxVV3k2TVZIMFdWRi15aXl2dkNKa0V4U21heEZCZUpXNjg5MS1LdE1RTm5nVDVycENWY196N0NEUkcxVzhTVXlIMHZ4RlZvaWQwdmdOVl90Q0JxZGlGQTlTLWR3SW5mdFhEVzVJWndjaGkwdnFNMHAxYm1SQkdSYXJhcDdZR0ZSbVdwRWpUb0tfRVdPZ1Aw?oc=5) ⭐️ 7.5/10

路透社独家报道称，据知情人士透露，SpaceX 正在与博通（Broadcom）合作开发一款自研 AI 芯片。该报道未披露芯片的用途、制程、性能指标、投产时间或部署范围等具体信息，SpaceX 与博通也未公开确认此事。由于消息来源为匿名人士，目前只能视为尚未经官方或第三方证实的报道，而非已交付产品或已公布的合作协议。

google\_news · Reuters · 12月16日 22:28

**「背景」** SpaceX 成立于 2002 年，主业是设计、制造并发射火箭与航天器，此前并无公开的芯片设计业务。Broadcom 则是 AI 芯片供应链中的主要厂商之一，其 CEO Hock Tan 近期就 AI 客户前景释放了积极信号。

**「影响」** 若消息属实，SpaceX 将加入 Broadcom 定制 AI 芯片（XPU）的客户行列，此前该产品线服务的客户包括 Google、OpenAI 与 Anthropic，这意味着其 AI 算力会绑定定制 ASIC 路线，而非直接采购 Nvidia、AMD 的通用 GPU。不过报道仅依据匿名消息源，SpaceX 与 Broadcom 均未确认，芯片规格、量产时间与合作范围均未披露，采购与兼容性层面的具体影响暂无法评估。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.spacex.com/">SpaceX</a></li>
<li><a href="https://finance.yahoo.com/technology/ai/articles/broadcom-ceo-expects-ai-customers-023005871.html">Broadcom CEO Expects AI Customers to Outgrow Its Financial...</a></li>
<li><a href="https://www.fool.com/investing/2026/12/10/broadcom-ceo-hock-tan-just-delivered-great-news-for-ai-investors/">Broadcom CEO Hock Tan Just Delivered Great News for AI Investors</a></li>
<li><a href="https://www.fool.com/investing/2026/11/29/not-nvidia-not-amd-this-is-the-artificial-intelligence-ai-chip-stock-id-buy-before-2027/">Not Nvidia. Not AMD. This Is the Artificial Intelligence ( AI ) Chip Stock...</a></li>

</ul>
</details>

**标签**: `#AI chips`, `#semiconductors`, `#Broadcom`, `#SpaceX`, `#compute infrastructure`

---

## AI 资本与企业

<a id="item-finance-news-1"></a>
### [谷歌拟付 10 亿美元并允许学校关闭 AI 模式，以了结 FTC 指控](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b232741ec654dd3afdd13729345ca0c&amp;url=https%3a%2f%2fwww.detroitnews.com%2fstory%2ftech%2f2026%2f12%2f16%2fgoogle-schools-ai-ftc-settlement%2f93270651007%2f&amp;c=6020017694042658371&amp;mkt=en-us) ⭐️ 7.5/10

据法庭文件，谷歌母公司 Alphabet 同意支付 10 亿美元，并允许家长和学校在使用其搜索引擎时选择不使用 AI 模式，以了结美国联邦贸易委员会（FTC）的指控。目前公开信息仅为法庭文件披露的内容，和解的具体条款尚未完整公布。

rss · Bing News - AI Capital &amp; Enterprise · 12月16日 15:53

**「背景」** 据《财富》报道，FTC 的指控称谷歌在未取得家长同意的情况下向 13 岁以下儿童推出 Gemini 聊天机器人（这属于美国《儿童在线隐私保护法》监管范围）。作为和解内容，谷歌表示将允许全球 K-12 学校管理员选用不含 AI 概览、AI 模式和 Lens 的搜索版本，该版本仍保留网页、图片、视频、新闻和 Google 图书搜索。

**「影响」** 直接受影响的是美国中小学和学生家长：按和解条款，学校可选用不含 Gemini 人工智能功能的 Google 搜索版本，家长和学生也能避开 AI 功能，从而自行决定是否在课堂和学习中使用 AI。该案还被报道为联邦儿童隐私法规下迄今记录到的最高罚款。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://nypost.com/2026/12/16/business/google-to-pay-1b-let-schools-opt-out-of-ai-mode-in-ftc-settlement/">Google to pay $ 1 B, let schools opt out of AI mode in FTC settlement</a></li>
<li><a href="https://fortune.com/2026/12/16/what-is-the-google-ftc-1-billion-settlement-coppa-gemini-ai-mode-schools/">Google will pay $ 1 billion in a record FTC settlement and let schools ...</a></li>
<li><a href="https://www.theguardian.com/technology/2026/dec/16/google-ai-settlement-schools">Google to pay $ 1 bn and allow US schools to turn off AI mode as part...</a></li>
<li><a href="https://variety.com/2026/digital/news/google-to-pay-1-billion-ftc-child-privacy-ai-gemini-1236976882/">Google to Pay $ 1 Billion to Settle FTC Child-Privacy Case Over Gemini</a></li>
<li><a href="https://www.nytimes.com/2026/12/16/technology/google-search-ai-schools.html">Google Agrees to Pay $ 1 Billion and Let Students Search Online...</a></li>

</ul>
</details>

**标签**: `#AI regulation`, `#Alphabet/Google`, `#FTC settlement`, `#AI in education`, `#search AI`

---

## 全球芯片

<a id="item-chip-news-1"></a>
### [美国务院电文据称发现至少 12 亿美元英伟达芯片被系统性转运至中国](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b23273f22bc493db0cfbd8a67a20c9f&amp;url=https%3a%2f%2fwww.cbsnews.com%2fnews%2fstate-department-warning-nvidia-chips-industrial-scale-diversion%2f&amp;c=13375541165453116145&amp;mkt=en-us) ⭐️ 7.0/10

据哥伦比亚广播公司新闻（CBS News）报道，一份美国国务院电文称，有证据显示至少 12 亿美元的英伟达芯片和硬件被“系统性地、工业规模地”转运至中国。该报道出现之际，美国商务部长霍华德·卢特尼克正准备出席参议院听证会。目前可获得的仅是这份电文的简要概述，完整电文细节以及英伟达或其他相关公司的回应均未公布，因此上述金额与定性仍属美方指控性表述，既非新出台的出口管制规则，也不是已生效的裁决。

rss · Bing News - NVIDIA and China · 12月16日 15:18

**「背景」** 这并非美方首次就英伟达芯片流向中国提出执法指控：据《纽约时报》2026 年 12 月 1 日报道，美国国务院官员曾多次对相关企业表达担忧，而英伟达获得的出口许可中仍包含两家负责将其芯片组装为服务器的中国公司 New Matrix 与 Maginfra；据 CNBC 2026 年 12 月 8 日报道，美国司法部已就此起诉包括一家中国导弹与雷达零部件企业负责人 Shuwei &quot;Sam&quot; Shao 在内的三名被告，指控其合谋将使用英伟达技术的服务器转运至中国。此次国务院电报所称至少 12 亿美元芯片及硬件被转移，是在上述许可审查争议与刑事起诉之后出现的规模更大的指控。

**「影响」** 这份国务院电报对外披露的内容，将出口执法推到了国会听证的直接压力之下：商务部长卢特尼克预计将独自面对 24 名参议员，成为特朗普政府首位就英伟达相关事件公开宣誓作证的官员（tool-3-1）；而在 12 月 3 日，英伟达 CEO 黄仁勋已就 AI 芯片出口管制与中国相关问题接受了三个多小时的参议院质询，两党参议员均就国家安全关切提问（tool-3-2、tool-3-3）。由此产生的实际约束在于：在至少 12 亿美元芯片及硬件被指流向中国的背景下，商务部对华出口许可与合规审查预计将在听证会前后承受更严格的国会监督，而黄仁勋此前表示 AI 芯片可能被走私进入中国（tool-3-2），意味着经由第三地转运、渠道合规核查等环节的审查强度可能上升。具体是否会转化为新的许可条件或出口管制条款，目前尚无证据支持。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/01/technology/nvidia-huang-china-warning-signs.html">Nvidia Ignored Warning Signs as Chinese Chip Smuggling Fears Rose</a></li>
<li><a href="https://www.cnbc.com/2026/12/08/nvidia-china-chips-ceo-doj.html">Chinese CEO charged with conspiracy to divert Nvidia tech to China</a></li>
<li><a href="https://www.cnn.com/2026/12/16/politics/lutnick-senate-nvidia">Lutnick faces Senate over Nvidia scandal with few... | CNN Politics</a></li>
<li><a href="https://www.yahoo.com/news/politics/live/nvidia-ceo-jensen-huang-says-he-did-not-give-sensitive-or-confidential-information-to-alleged-chinese-spy-as-he-faces-questions-from-congress--follow-live-updates-143451891.html">Nvidia CEO Jensen Huang says AI chips were likely smuggled into...</a></li>
<li><a href="https://www.cnbc.com/2026/12/03/nvidia-ceo-jensen-huang-testimony-live-updates.html">Nvidia CEO Jensen Huang Senate testimony recap</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#出口执法`, `#中美芯片合作`

---

<a id="item-chip-news-2"></a>
### [习近平称特朗普在 G20 表示美方愿扩大对华算力芯片出口](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b23273f22bc493db0cfbd8a67a20c9f&amp;url=https%3a%2f%2fwww.ocregister.com%2f2026%2f12%2f16%2fchina-more-chips-nvidia-trump%2f&amp;c=6665223690756466763&amp;mkt=en-us) ⭐️ 6.0/10

据一份声明，中国国家主席习近平表示，美国总统唐纳德·特朗普在二十国集团（G20）峰会期间告诉他，美国愿意向中国出口更多计算芯片。该表态目前仅停留在口头意向层面，声明及已披露的报道均未给出具体芯片型号、厂商名称、数量、带宽或算力指标，也未给出实施时间表。现有信息未说明这一意向是否涉及英伟达等具体供应商，或是否伴随任何正式的出口管制规则修订。由于所提供的内容被截断，尚无法确认该说法是双方达成的安排，还是尚未落地的政策信号。

rss · Bing News - NVIDIA and China · 12月16日 08:43

**「背景」** 这一说法出现在两国领导人今年第四次会晤之后，且并非正式政策文件：中国官媒央视在两人周二晚宴后报道了相关内容，美联社指出特朗普表示美国愿意向中国出口更多芯片，但没有给出时间表或具体细节。与此同时，彭博社报道提到，美国国会当时正推动通过新的出口管制措施，这与“愿意出口更多芯片”的表述构成对照，意味着该表态尚未转化为已实施的规则或具体许可安排。

**「对华出货的实际影响」** 这一表态本身并未附带任何正式的出口许可或管制条文调整，因此在具体规则出台前，对华算力芯片出货仍受现行管制约束。美国自 2022 年起就对向中国出售先进半导体实施出口管制，英伟达正是为符合这些限制而专门设计了 H20 芯片，这意味着即便释放放宽信号，相关产品要扩大对华出口仍须等待许可条款的实质变化。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://apnews.com/article/g20-trump-xi-china-chips-lutnick-6a3237aa5d5662e831e13795d972e7eb">Xi says Trump told him US could export more computing chips to ...</a></li>
<li><a href="https://finance.yahoo.com/technology/articles/china-says-trump-vowed-cooperate-055940542.html">China Says Trump Vowed to ‘Cooperate’ on Chips At Xi Dinner</a></li>
<li><a href="https://www.bbc.com/news/articles/cedy6gl99eno">Nvidia , the chip giant caught between the US and China</a></li>

</ul>
</details>

**标签**: `#对华出口管制`, `#中美芯片合作`, `#英伟达`, `#AI 算力`

---

<a id="item-chip-news-3"></a>
### [被切断英伟达供应，中国 AI 企业担忧沦为“炮灰”](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b23273f22bc493db0cfbd8a67a20c9f&amp;url=https%3a%2f%2fwww.nytimes.com%2f2026%2f12%2f16%2fbusiness%2fchina-nvidia-ai-chips.html&amp;c=4219668956073861602&amp;mkt=en-us) ⭐️ 6.0/10

《纽约时报》12 月 16 日的一篇报道称，新一轮美国芯片出口限制使中国人工智能企业无法继续获得英伟达芯片，而中国本土的芯片设计与制造能力仍不足以填补这一缺口，受访的中国业内人士对此表示忧虑。报道以“炮灰”形容这些企业的处境，反映的是企业层面的担忧，而非已公布的出货数据或已落地的规则文本。该报道未列出具体的管制条款、生效日期、受影响企业名单，也未提供算力、带宽、产能等任何数字，因此无法判断此番限制是全新措施还是既有规则的进一步收紧。

rss · Bing News - NVIDIA and China · 12月16日 08:54

**「背景」** 美国对中国获取最先进美国设计 AI 芯片的限制可追溯至 2022 年，此后管制范围与执行一直处于拉扯之中（tool-2-2）。在此次中国 AI 企业表达担忧之前，英伟达首席执行官黄仁勋原定于 2026 年 12 月初出席美国参议院听证会，当时讨论的焦点之一就是美国是否会进一步收紧现行出口管制，包括对英伟达可向中国销售的高级芯片类型追加限制（tool-2-1）。

**「实际影响」** 报道所述新一轮限制的直接效果，是进一步压缩中国 AI 企业获取英伟达高端加速器的渠道，而国产芯片在设计与制造两端仍不足以补位，采购方只能转向既有库存、降规格替代或在许可框架下等待。外部行业梳理显示，截至 2026 年 12 月的相关管制安排涉及 Blackwell 对华禁售、H200 的对华许可与关税措施（tool-3-3），这意味着能否继续拿货取决于具体 SKU 是否在许可范围内；但本报道未给出此次限制的具体条款、生效时间与受影响的具名企业，上述对照仅供定位，不能视为对该报道内容的独立确认。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/3/nvidias-jensen-huang-to-face-the-us-senate-what-to-know-whats-at-stake">Nvidia ’s Jensen Huang to face the US Senate: What to... | Al Jazeera</a></li>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-16/nvidia-chip-smuggling-into-china-how-it-works">Nvidia Chip Smuggling Into China : How It Works - Bloomberg</a></li>
<li><a href="https://gpusmith.com/articles/en/nvidia-gpu-export-restrictions">NVIDIA Export Controls 2026: H200, H20 &amp; China Rules</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#国产芯片`, `#AI 算力`

---

<a id="item-chip-news-4"></a>
### [海光推出深算四号与 HSL 互联总线、HySwitch 2.0 交换芯片](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b232740e6b24f0183e4bdf61a6415d1&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20261216A0D3FP00&amp;c=8583287027038977826&amp;mkt=en-us) ⭐️ 6.0/10

在国产算力的新一轮升级中，海光推出深算四号 DCU，并配套推出自研系统互联总线 HSL 与高速互连交换芯片 HySwitch 2.0，用于支持 CPU 与 DCU 之间的数据交换和协同计算。公司称此次深算四号及 HySwitch 2.0 等产品“多项关键指标达到国际领先水平”，但披露内容未给出制程节点、互连带宽或算力等可核验数据，因此该表述属于厂商说法而非可验证的实测结果。在产业生态方面，海光依托光合组织连接服务器整机、操作系统、数据库、中间件及应用软件厂商，该组织目前拥有 6000 余家合作伙伴，覆盖国产算力产业链多个环节。

rss · Bing News - China domestic chips · 12月16日 09:55

**「背景」** 此前海光的系统互联方案以 HSL 总线及配套互连芯片为核心，而此次发布的 HySwitch 2.0 是把 HSL 系统互连总线升级至 2.0 版本的一代产品，支持计算单元高速互连与显存语义访问、减少协议转换开销，并可实现万卡级互联扩展。据公开报道，海光是在光合组织 2026 人工智能创新大会上同步发布深算四号 DCU-4G 与 HySwitch 2.0 的，组合瞄准大模型训练、高通量推理与多智能体等大规模 AI 算力场景。

**「影响」** 海光把这次升级的重点放在芯片间互联而非单颗芯片的峰值性能上：其自研 HSL 系统互联总线与配套的 HySwitch 2.0 高速互连交换芯片，用于支撑 CPU 与 DCU 之间的数据交换和协同计算。对国产算力供应链而言，这指向一条在先进制程受限条件下、靠互联与整机生态提升集群可用算力的路径——光合组织已聚集 6000 余家合作伙伴，覆盖服务器整机、操作系统、数据库、中间件及应用软件等环节。不过公司未披露制程节点、互连带宽或算力数值，“多项关键指标达到国际领先水平”目前仍属厂商表述，尚无可核验的性能数据支撑。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://baike.baidu.com/item/HySwitch+2.0/70116599">HySwitch 2.0_百度百科</a></li>
<li><a href="https://www.geekfan.net/news/1215426234.html">海光信息推出深算四号 + HySwitch 2.0，冲击 AI 算力新高地</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#AI 算力`, `#海光`, `#互联总线`, `#国产算力生态`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [构建首个 Kiro Crew 应用：从分诊到人工合并](https://www.youtube.com/watch?v=5jxA7FRxFso) ⭐️ 5.0/10

rss · YouTube - AI Engineer · 12月16日 14:00

**「背景」** 聊天并不总是代理工作的合适界面。AWS 的 Arundeep Nagaraj 和 Dan Kiuna 在 AI Engineer Code Summit 的实践工作坊中，提出把待办事项转成看板，以组织问题分诊、Bug 复现、修复和评审。

**「方案」** 他们构建了一个 Kiro Crew 应用，把自定义界面连接到并行代理，并保留一个人工合并决定。演示流程从看板上的 issue 分诊开始，加入 Bug reproducer 和 reviewer agent，再查看 diff 与并行代理的工作，最终将工作流打包成队友可安装、可扩展的应用。工作坊还涉及获取仓库、安装并启用应用、进入引导式实验，以及从 issue 到已评审修复的完整回顾。由于现有材料仅有摘要和章节时间点，技术深度、原创性、权衡讨论与实证结果无法核实。

**「启示」** 作者的核心主张是：代理工作流需要超越聊天的结构化界面，用看板协调并行代理，同时把最终合并决定留给人。该工作坊展示了如何把这种流程产品化并分享给团队。

**标签**: `#AI agents`, `#Kiro Crew`, `#developer workflow`, `#human-in-the-loop`, `#parallel agents`

---
{% endraw %}
