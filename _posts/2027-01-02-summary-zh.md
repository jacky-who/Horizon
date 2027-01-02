---
layout: default
title: "Horizon Summary: 2027-01-02 (ZH)"
date: 2027-01-02
lang: zh
---

{% raw %}
> 从 66 条内容中筛选出 3 条重要资讯。

---

**科技新闻**
1. [微软推出 TRELLIS.3 3D 资产生成模型研究项目](#item-tech-news-1) ⭐️ 8.0/10

**全球芯片**
1. [地平线 2026 年 11 月高阶智驾域控芯片装机量超越英伟达跃居中国第一](#item-chip-news-1) ⭐️ 7.0/10
2. [中国电信开源星辰 Xing4.1-Flash 大模型：基于 8192 张升腾 910C 全程训练](#item-chip-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [微软推出 TRELLIS.3 3D 资产生成模型研究项目](https://microsoft.github.io/TRELLIS.3/) ⭐️ 8.0/10

微软（Microsoft）推出了 TRELLIS.3 3D 资产生成模型研究项目，旨在从文本提示词或单张图像中生成高品质的 3D 模型。该项目延续了微软在 3D 视觉生成领域的架构研究，不过目前项目页面尚未开放模型权重（Weights）下载。

hackernews · lasajar · 1月1日 17:06 · [社区讨论](https://news.ycombinator.com/item?id=51148915)

**「背景介绍」** 微软研究院此前推出了 TRELLIS 3D 生成模型，该架构利用结构化 3D 隐空间（Structured 3D Latents）实现了从文本或单张图像到高质量 3D 资产的转换，并支持灵活输出多种 3D 表示格式。

**「社区讨论」** 开发者反馈上一代 TRELLIS 2 在定制游戏角色生成等非人型骨骼动画流程中已展现出实用价值；但也有开发者指出，现有 3D 生成模型直接输出的文件通常多边形数量偏高且细节存在偏差，仍需经过网格优化等后续工作流处理才能达到游戏即用的标准。

<details><summary>参考链接</summary>
<ul>
<li>GitHub - microsoft/TRELLIS: Official repo for paper &quot;Structured 3D Latents for Scalable and Versatile 3D Generation&quot; (CVPR&#x27;25 Spotlight). · GitHub</li>

</ul>
</details>

**标签**: `#AI`, `#Generative AI`, `#3D Reconstruction`, `#Computer Vision`, `#Machine Learning`

---

## 全球芯片

<a id="item-chip-news-1"></a>
### [地平线 2026 年 11 月高阶智驾域控芯片装机量超越英伟达跃居中国第一](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b383f43b6e74c5f966b994fd1b2bb8a&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20270101A0EIJT00&amp;c=3909917870961933997&amp;mkt=en-us) ⭐️ 7.0/10

2026 年 11 月国内高阶智能驾驶域控制器芯片数据显示，中国本土厂商地平线单月装机量达到 28.2 万颗，占据 29.65%的市场份额，超越英伟达跃居中国市场第一。同期英伟达装机量为 17.9 万颗，市场份额约 18.8%，较上月领先地平线 3.4 万颗的态势在一个月内实现逆转；华为、特斯拉和高通则分别占据 13.6%、12%和 6%的市场份额。

rss · Bing News - China domestic chips · 1月1日 10:55

**「背景」** 在此前的高阶自动驾驶域控制器芯片市场中，英伟达长期占据主导地位，并在 2026 年 10 月的月度装机量中仍领先地平线约 3.4 万颗。

**「行业影响」** 地平线在单月装机量上领先英伟达超过 10 万颗，表明中国本土智驾芯片厂商在高阶自动驾驶域控市场的替代与渗透进程正在显著加快。

**标签**: `#英伟达`, `#国产芯片`, `#地平线`, `#自动驾驶芯片`, `#市场份额`

---

<a id="item-chip-news-2"></a>
### [中国电信开源星辰 Xing4.1-Flash 大模型：基于 8192 张升腾 910C 全程训练](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b383f43b6e74c5f966b994fd1b2bb8a&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20270102A04HB900&amp;c=14781972555655369778&amp;mkt=en-us) ⭐️ 7.0/10

中国电信人工智能科技有限公司星辰 AGI 实验室开源了星辰语义大模型 Xing4.1-Flash。该模型总参数量为 285B、单次激活 17B，采用 MoE 架构并原生支持 1M Token 上下文，主打智能体编程与长程复杂 Agent 任务。官方声明该模型全程基于 8192 张华为升腾 910C 芯片及国产训练框架升思 MindSpore 完成训练。

rss · Bing News - China domestic chips · 1月1日 08:29

**「前代背景」** 中国电信星辰通用人工智能实验室在此前持续推进星辰（Xing）系列大模型的迭代与开源，并于 2026 年 9 月开源了端侧模型 Xing 4.0-29B-A4B。

**「行业影响」** 该进展展示了中国本土算力集群在百亿级激活参数 MoE 超大模型训练上的可行性，验证了升腾 910C 硬件与 MindSpore 全栈国产软硬件生态在万卡级（近 8k 卡）集群协同训练中的技术落地能力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.163.com/dy/article/LCT8AT2V0556PYLN.html">中 国 电 信 开源 Xing 4 . 1 -Preview 模 型 ，8192 张 升 腾 910 C 完成 2850...</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#升腾`, `#AI 算力`, `#大模型训练`

---
{% endraw %}
