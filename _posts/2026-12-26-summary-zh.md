---
layout: default
title: "Horizon Summary: 2026-12-26 (ZH)"
date: 2026-12-26
lang: zh
---

{% raw %}
> 从 66 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [vLLM 0.36.0 发布](#item-tech-news-1) ⭐️ 8.0/10
2. [英伟达开源 nano-code2video 智能体，可将代码转化为可编辑 3D 场景](#item-tech-news-2) ⭐️ 7.5/10
3. [Anthropic 开源扫描工具在前两个月促成逾 2.1 万次代码修复](#item-tech-news-3) ⭐️ 7.5/10

**AI 资本与企业**
1. [中国警告美国芯片出口管制将冲击全球供应链](#item-finance-news-1) ⭐️ 7.5/10

**全球芯片**
1. [特朗普表态将签署法案，进一步限制中国获取美国先进 AI 算力芯片](#item-chip-news-1) ⭐️ 8.0/10
2. [源杰科技不到两个月内斩获近 60 亿元大功率激光器芯片订单](#item-chip-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [vLLM 0.36.0 发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 8.0/10

开源 LLM 推理框架 vLLM 发布 0.36.0 版本，包含来自 427 位贡献者的 1,055 项提交。新版本增加了对 Qwen4 MoE 和 Amazon-FMR Ergo 等新模型的架构支持，并在 NVIDIA Hopper 架构（SM90）上集成了 FlashAttention 4 的原生 FP8 KV cache 特性。此外，新版引入了 FlashInfer Cake FMHA（\`--attention-backend CAKE\`）等新型注意力后端，并提供低精度的 NVFP4 KV cache 优化支持。

github · khluu · 12月25日 10:21

**「项目背景」** vLLM 是用于大语言模型高效推理与服务部署的开源框架，以 PagedAttention 技术为核心。框架通过高频迭代持续扩充主流大模型架构支持，并深入整合英伟达与 AMD 等硬件厂商的新算子库和低精度量化方案。

**「主要影响」** 面向 Hopper 架构及 AMD ROCm 平台部署新一代 MoE 模型的开发者，可通过内置的 FlashAttention 4、NVFP4/MXFP4 融合算子与硬件专属优化，在不修改核心部署流程的前提下获得更高的推理吞吐量与内存利用率。

**标签**: `#AI Inference`, `#Open Source`, `#vLLM`, `#LLM Infrastructure`, `#GPU Optimization`

---

<a id="item-tech-news-2"></a>
### [英伟达开源 nano-code2video 智能体，可将代码转化为可编辑 3D 场景](https://news.google.com/rss/articles/CBMiowFBVV95cUxQWGFaXzRMRzBGYVNQY2tMWTliZHlvZkdnVEdwWERaTmM2UlFuRFU1UzhtRnFFSGVCUXZiR0g4YURUXzZqcWdHbngxa0FuQmszSVBmYTV5M0JTTTIyR19jX3lmNkVhNmwzTEt6bi1RZXRFZEdDZTJTMDJYOWtkejdrWFJ5VUIycHRkaFdLRUloUmlhNUM5cUR3ZW9BdjZhdDdWZG5R?oc=5) ⭐️ 7.5/10

英伟达（Nvidia）开源了一款名为 nano-code2video 的 AI 智能体，能够直接根据代码生成可编辑的 3D 场景。该工具将 AI 代码生成能力与 3D 渲染相结合，为开发者提供了从代码表达直接构建和调整三维动态视觉内容的新途径。

google\_news · The Decoder · 12月25日 18:45

**「背景介绍」** 在传统的 3D 内容创作流程中，制作高质量的三维动画与视觉特效通常依赖于美术人员手动建模、绑定骨骼与设定物理参数，或者使用神经网络扩散模型直接生成难以二次编辑的像素视频。英伟达开源的 Nanolize 项目旨在改变这一流程，通过让 AI 智能体直接编写 Blender 脚本语言生成底层代码，实现具备物理属性且完全可交互调整的 3D 场景与动画渲染。

**「影响与应用场景」** 开发者和 3D 创作者能够直接修改由模型生成的 Blender 或 Three.js 代码来精准调整 3D 场景与动画，无需像传统视频生成模型那样依赖随机提示词重新渲染整个画面。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://the-decoder.com/nvidias-open-source-nano-code2video-agent-turns-code-into-editable-3d-scenes/">Nvidia&#x27;s open-source nano-code2video agent turns code into ...</a></li>
<li><a href="https://github.com/NVlabs/nanolize">GitHub - NVlabs/nanolize: Start nano. Stay nano. https ...</a></li>
<li><a href="https://vc.ru/id132674/3351135-nvidia-vypustila-nano-code2video-dlya-sozdaniya-3d-animatsiy">NVIDIA выпустила открытый Skill для... — Ринат Шакиров на vc.ru</a></li>

</ul>
</details>

**标签**: `#Artificial Intelligence`, `#Open Source`, `#3D Generation`, `#AI Agents`, `#Nvidia`

---

<a id="item-tech-news-3"></a>
### [Anthropic 开源扫描工具在前两个月促成逾 2.1 万次代码修复](https://news.google.com/rss/articles/CBMijAFBVV95cUxPU2o4b3lIZ3hoSVlvTVlGZThBOFJBb1Zqa0E1c2RfOEk0Y2o0Q3lEUno2WFhmUW1mUDhHcVBySDlRM0ZuMGUtUlVRakZPMDhsdUw0U096WDRob2htMG9URGZvcDJ3NjN2d2dTU0dsTUR0cVBCMDFGU2RTSEdRR290aFNUdktoMGFtNFNoOA?oc=5) ⭐️ 7.5/10

Anthropic 推出的一款开源项目安全扫描工具在上线后的两个月内，已成功协助开源社区完成 21,337 次安全漏洞与代码质量修复。该工具利用 AI 技术协助开发者识别并自动修复代码库中的潜在风险，有效提升了开源生态的整体安全性。

google\_news · The Next Web · 12月25日 17:12

**「背景」** 开源软件供应链长期面临维护者人手不足、漏洞响应滞后的困境，自动化静态扫描工具虽能识别潜在缺陷，但也常因高误报率增加审查负担。Anthropic 于 2026 年 10 月推出了这项免费且需主动订阅（opt-in）的 OSS Scanner 审查服务，旨在利用高能力 AI 模型辅助定位漏洞并自动生成修复建议。

**「影响」** 开源项目维护者可通过主动申请该免费服务，利用大模型自动化排查代码库潜在的安全漏洞，并在提交修复申请（PR）前获取自动生成的修复补丁与依赖项预警信息。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thehackernews.com/2026/12/anthropic-says-open-source-maintainers.html">Anthropic Says Open-Source Maintainers Patched 21,337 Flaws ...</a></li>
<li><a href="https://www.anthropic.com/research/oss-scanner-dec-2026">OSS Scanner: Early results and updates \ Anthropic</a></li>
<li><a href="https://www.anthropic.com/research/oss-scanner-dec-2026">OSS Scanner: Early results and updates \ Anthropic</a></li>
<li><a href="https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source">An opt-in vulnerability-finding service for open-source ...</a></li>

</ul>
</details>

**标签**: `#AI Security`, `#Open Source`, `#Anthropic`, `#Developer Tools`

---

## AI 资本与企业

<a id="item-finance-news-1"></a>
### [中国警告美国芯片出口管制将冲击全球供应链](https://news.google.com/rss/articles/CBMihAFBVV95cUxORGNOb253V05wTjdCek1DMHVQRzVwQTJ3SmVPZlpoMXA3dWRlcjJTVUxjaTR6NnIyd1FRSHhaWU1ZbE0zVF9VS2FVb1BNcTZxWkpVakpXRWEwTVVjcFBBT18tbWI3R3V5Zm9nTnF4RXFacENMemg1Qi13YXZtcjVPRUE1cTQ?oc=5) ⭐️ 7.5/10

中国政府公开警告称，美国提议的半导体出口限制政策将对全球芯片供应链造成巨大冲击。

google\_news · Financial Times · 12月25日 18:18

**「背景」** 美国政府近年来持续通过出口管制法案限制高科技芯片及制造设备对华出口，以阻断高端人工智能技术的获取；此次警告源于美方拟出台的新一轮芯片限制措施，该措施将进一步扩大受控产品范围与供应链审查强度。

**「影响」** 若相关限制政策正式实施，依赖高端芯片的全球科技企业和跨国制造供应链可能面临零部件短缺及成本上升的风险。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.ft.com/content/a1c420b6-a0a0-48f5-8b28-5b22ade35aa2?syn-25a6b1a6=1">US chip controls would cause ‘ massive shocks ’ to supply chains ...</a></li>
<li><a href="https://www.aljazeera.com/economy/2026/12/25/supply-chain-chaos-china-warns-us-against-signing-export-bill">Supply chain ‘chaos’: China warns US against signing... | Al Jazeera</a></li>

</ul>
</details>

**标签**: `#semiconductors`, `#US-China trade`, `#export controls`, `#supply chains`, `#tech policy`

---

## 全球芯片

<a id="item-chip-news-1"></a>
### [特朗普表态将签署法案，进一步限制中国获取美国先进 AI 算力芯片](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b2f04c394a2406d9054745bee6af7c0&amp;url=https%3a%2f%2fapnews.com%2farticle%2ftrump-china-ai-chip-controls-congress-315ba62255081296ea4ecfecb404d7b1&amp;c=5967660807732256864&amp;mkt=en-us) ⭐️ 8.0/10

美国总统唐纳德·特朗普（Donald Trump）公开表态，尽管业界对其潜在影响存在担忧，但他仍计划签署一项旨在限制中国获取美国先进计算与 AI 芯片的新立法。面对这一政策动向，中国官方已针对美国拟出台的 AI 芯片限制法案表达了报复与反制意向。

rss · Bing News - NVIDIA and China · 12月25日 00:08

**「背景情况」** 美国国会此前一致表决通过了这项旨在限制中国获取先进人工智能芯片的法案，但该法案因引发芯片行业的担忧以及北京方面的强烈抗议，曾使特朗普对是否签署该法案存有顾虑。

**「行业与供应链影响」** 如果该法案正式签署生效，不仅将进一步削弱英伟达等美国芯片厂商在中国的商业与市场准入，还将面临来自中方的反制措施，并引发欧盟和日本等国际盟友的反对。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://apnews.com/article/trump-china-ai-chip-controls-congress-315ba62255081296ea4ecfecb404d7b1">Trump says he will sign a bill curbing China’s access to ...</a></li>
<li><a href="https://www.nytimes.com/2026/12/22/business/ai-chips-export-us-china-eu-japan.html">U.S. Restrictions on A.I. Chips Draws Backlash From China ...</a></li>
<li><a href="https://www.forbes.com/sites/siladityaray/2026/12/22/china-threatens-retaliation-after-congress-passes-sweeping-ai-chip-export-curbs/">China Threatens Retaliation After Congress Passes Sweeping AI ...</a></li>

</ul>
</details>

**标签**: `#对华出口管制`, `#中美芯片合作`, `#AI 算力`, `#美国政策`

---

<a id="item-chip-news-2"></a>
### [源杰科技不到两个月内斩获近 60 亿元大功率激光器芯片订单](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b2f04c31ef74ccd9bea1df5a86529c5&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20261225A0BS2V00&amp;c=15204614249257920131&amp;mkt=en-us) ⭐️ 7.0/10

国产光芯片厂商源杰科技在不到两个月的时间内连续斩获三笔大额订单，总金额接近 60 亿元人民币，数额接近其 2025 年全年营收的 10 倍。具体包括 11 月 13 日公告获 B 客户 17.44 亿元大功率激光器芯片订单，12 月 15 日公告获 A 客户 17.80 亿元订单，以及 12 月 22 日公告获 C 客户 24.60 亿元订单。这些订单主要集中用于突破 AI 算力互连瓶颈的关键光器件大功率激光器芯片。

rss · Bing News - China domestic chips · 12月25日 06:59

**「背景」** 在 AI 数据中心高带宽光互连的需求驱动下，光芯片行业逐步由光通信向高功率光源与高速光调制芯片演进，其中 CW（连续波）光源和高速率 EML（电吸收调制激光器）芯片成为解决算力集群“互连墙”的关键器件。

**「行业影响」** 这表明国产高算力 AI 互连所需的高端大功率激光器芯片已通过下游客户的严苛认证并进入大规模商业化采购阶段，加速了 AI 数据中心关键光芯片组件的国产化替代进程。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lanfucaijing.com/read/234042">源 杰 科 技 ：半年报净利暴涨12...</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#光芯片`, `#AI 算力`, `#源杰科技`

---
{% endraw %}
