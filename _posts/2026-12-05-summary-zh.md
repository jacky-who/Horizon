---
layout: default
title: "Horizon Summary: 2026-12-05 (ZH)"
date: 2026-12-05
lang: zh
---

> 从 61 条内容中筛选出 34 条重要资讯。

---

**科技新闻**
1. [SGLang 发布 v1.0.0：统一路由与实验性 Rust 服务前端](#item-tech-news-1) ⭐️ 8.0/10
2. [AI 是否独立重现了 NSA 自 2015 年已知的椭圆曲线攻击？](#item-tech-news-2) ⭐️ 8.0/10
3. [生成式 AI 与“智力债”：谁来偿还未来的维护成本](#item-tech-news-3) ⭐️ 8.0/10
4. [美国银行被指将社保号哈希共享给 Reddit 与 X](#item-tech-news-4) ⭐️ 8.0/10
5. [Weavon：9.3 MB 的 Rust 版 Pandoc，宣称兼容 99.93% 且快 15–50 倍](#item-tech-news-5) ⭐️ 8.0/10
6. [千问开源 Qwen4-35B-A3B 多模态 MoE 模型](#item-tech-news-6) ⭐️ 8.0/10
7. [Chrome 将于 2027 年 3 月 15 日起停止信任 ECDSA P-256 证书](#item-tech-news-7) ⭐️ 8.0/10
8. [Wax：为 WebAssembly 提供更易读的高层语法](#item-tech-news-8) ⭐️ 7.0/10
9. [I pen plotted secp256k1 \(Bitcoin&\#x27;s elliptic curve\)](#item-tech-news-9) ⭐️ 7.0/10
10. [用 Actor 模型取代线程的业余操作系统设计](#item-tech-news-10) ⭐️ 7.0/10
11. [HN 招聘帖趋势可视化项目](#item-tech-news-11) ⭐️ 7.0/10
12. [How I almost found the eMudhra d=4 Private Key](#item-tech-news-12) ⭐️ 7.0/10
13. [SemiAnalysis：亚马逊 Trainium3 性价比超越 GB300](#item-tech-news-13) ⭐️ 7.0/10
14. [Anthropic 公测 Terraform provider，代码管理 Claude 智能体与工作区](#item-tech-news-14) ⭐️ 7.0/10
15. [谷歌搜索 AI 模式全球推送 Gemini 4 Neon](#item-tech-news-15) ⭐️ 7.0/10
16. [盖茨吁国会约束 Anthropic 与 OpenAI 等 AI 公司权力](#item-tech-news-16) ⭐️ 7.0/10

**全球芯片**
1. [SemiAnalysis 估算逾 1.5 吉瓦受限英伟达芯片流入中国](#item-chip-news-1) ⭐️ 8.0/10
2. [美两党参议员质询黄仁勋：英伟达芯片流向与中国业务](#item-chip-news-2) ⭐️ 7.0/10
3. [Senate Chip Probe Widens With Nvidia Records Order](#item-chip-news-3) ⭐️ 7.0/10
4. [腾讯、阿里、字节调整 2027 算力预算转向国产方案](#item-chip-news-4) ⭐️ 7.0/10
5. [国产端侧 AI 芯片进入影石 Insta360 旗舰运动相机主控](#item-chip-news-5) ⭐️ 7.0/10
6. [中国电信发布星辰 Xing4.1-Preview，称基于国产芯片与框架完成训练](#item-chip-news-6) ⭐️ 7.0/10
7. [黄仁勋向美国议员称不了解 Megaspeed，260 次回答“不知道”](#item-chip-news-7) ⭐️ 6.0/10
8. [中芯国际称 2026 年三季度末月产能约 112 万片（折合 8 英寸）](#item-chip-news-8) ⭐️ 6.0/10
9. [MiniMax 新模型适配国产芯片，宣称效率提升三倍](#item-chip-news-9) ⭐️ 5.0/10
10. [MiniMax M4 深化国产芯片适配，国产算力潜在需求进一步打开](#item-chip-news-10) ⭐️ 5.0/10
11. [Nvidia CEO Jensen Huang faces congressional grilling over China security](#item-chip-news-11) ⭐️ 4.0/10
12. [Pressure mounts on Lutnick ahead of US hearing on Nvidia, China chips](#item-chip-news-12) ⭐️ 4.0/10
13. [报道称中国疑似入侵 FBI 系统，专家用英伟达芯片驱动 AI 黑客工具](#item-chip-news-13) ⭐️ 4.0/10
14. [MiniMax M4 传部署升腾 950DT，芯片股走强](#item-chip-news-14) ⭐️ 4.0/10
15. [默克称 AI 芯片与先进封装推动其材料战略调整](#item-chip-news-15) ⭐️ 4.0/10

**财经新闻**
1. [美国签署法案放宽电力设施建设审批](#item-finance-news-1) ⭐️ 8.0/10
2. [OpenAI 第四季度营收增长落后内部目标](#item-finance-news-2) ⭐️ 8.0/10
3. [金山软件：雷军与求伯君终止投票同意协议](#item-finance-news-3) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [SGLang 发布 v1.0.0：统一路由与实验性 Rust 服务前端](https://github.com/sgl-project/sglang/releases/tag/v1.0.0) ⭐️ 8.0/10

SGLang 发布 v1.0.0，开始 1.x 版本线并制定更明确的兼容与升级规则：0.5 中仅告警或忽略的无法支持的设置，在此次修复覆盖的范围内改为启动失败或返回 4xx；0.5 期间弃用的选项被移除，管理路由必须使用独立的 \`--admin-api-key\`。新版本将 sgl-router 0.1.0 作为 Rust 路由器的首个版本化发布，取代并移除旧的 sgl-model-gateway，已在 PyPI 和 Docker Hub 提供；实验性的 Rust 前端服务 \`sglang-server\` 默认关闭，需设置 \`SGLANG\_RUST\_SERVER=1\` 启用，据称覆盖几乎所有 HTTP API。发布说明还给出未复现的厂商性能数据，例如 DeepSeek-V4.1-Flash PD 在 GB300 上每 GPU 吞吐最多提升 59%，长共享前缀下首 token 最多快 49%。

github · Fridge003 · 12月4日 22:25

**「背景」** SGLang 是面向大语言模型、视觉语言模型和扩散模型的开源推理框架，主要优化智能体负载、大规模服务与强化学习 rollout。1.0 版本把此前 0.5 系列逐步积累的能力合并，并首次为 1.x 系列确立兼容与升级规则。

**「影响」** 从 0.5 升级的部署需要检查启动命令和环境变量，因为已弃用项现在会直接阻止启动；依赖旧 sgl-model-gateway 的部署也必须迁移到 sgl-router，管理员调用还需单独配置 \`--admin-api-key\`。另外，FA3 与 FlashMLA 改为独立 wheel、\`flash-attn-4\` 不再默认安装，现有镜像或依赖清单可能需要相应调整。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/sgl-project/sglang">GitHub - sgl-project/ sglang : SGLang is a high-performance serving...</a></li>

</ul>
</details>

**标签**: `#LLM serving`, `#open source`, `#release`, `#inference infrastructure`, `#Rust`

---

<a id="item-tech-news-2"></a>
### [AI 是否独立重现了 NSA 自 2015 年已知的椭圆曲线攻击？](https://an.dywa.ng/ecc.html) ⭐️ 8.0/10

一篇博客文章讨论了 AI 是否独立重现了 NSA 可能早在 2015 年就已掌握的椭圆曲线密码分析攻击。由于底层页面细节未提供，核心主张仍不确定，目前只能确认存在这一讨论，无法确认 AI 独立发现攻击这一事实。文中链接了 Alfred Menezes、DJ Bernstein 与 Lange 等专家的评论，社区讨论则对前提是否成立提出了质疑。

hackernews · cbeuw · 12月4日 16:00 · [社区讨论](https://news.ycombinator.com/item?id=50762585)

**「背景」** 椭圆曲线密码（ECC）的安全性建立在有限域离散对数问题难以求解之上，因此任何能显著降低求解复杂度的算法，影响的都是具体曲线位数，而非整个密码学体系。社区讨论中，Alfred Menezes 提出一种可能解释：若某类算法把破解 256 位曲线的代价降到约 \(2^N\)^\(1/3\)，则 256 位曲线可能被资源充足的国家破解，而 384 位曲线仍可安全；评论者还提到 DJ Bernstein 与 Tanja Lange 此前发表过具有该复杂度的算法。

**「对曲线选型讨论的影响」** 对使用 P-256 等 256 位曲线的系统来说，这篇讨论带来的实际提示不是“曲线已被攻破”，而是其安全余量假设可能建立在 NSA 早在 2015 年就掌握、公开文献尚未确认的分析能力上。Menezes 提出的 \(2^N\)^\(1/3\) 量级假设若成立，意味着 256 位曲线对资源充足的国家级攻击者余量不足，而 384 位及以上曲线仍相对安全；但这只是解释性推测，不能作为迁移或降级现有部署的依据。

**「社区讨论」** adrian\_b 指出，文中链接的椭圆曲线专家 Alfred Menezes 提出了一个合理解释：NSA 或许找到了工作量与 \(2^N\)^\(1/3\) 成正比的破解算法，这样 256 位曲线可能被美国或中国等资源丰富的国家攻破，而 384 位曲线仍然安全；他提到 Bernstein 和 Lange 此前已发表过此类算法。dathinab 则表示怀疑，认为 NSA 将“机密”标准设为当前行业建议（如 AES-128、P256），将“绝密”标准设为比行业共识高一级，看起来是很自然的做法，不足以支撑该前提。

**标签**: `#cryptography`, `#elliptic curves`, `#AI research`, `#NSA`, `#security`

---

<a id="item-tech-news-3"></a>
### [生成式 AI 与“智力债”：谁来偿还未来的维护成本](https://www.noemamag.com/intellectual-debt-after-generative-ai/) ⭐️ 8.0/10

Noema 杂志刊发的一篇哲学性长文提出“智力债”概念，用以描述人们依赖生成式 AI 后所积累的隐性负担：当下借助模型快速产出结果，却把理解、判断与维护的责任推给未来。文章并非技术发布或研究成果，而是概念性论述，因此文中没有给出具体的模型版本、量化数据或可验证的测量结果。Hacker News 上的讨论围绕两个问题展开：这种债务最终由人类还是由 AI 代理来偿还，以及长期依赖大语言模型是否会侵蚀专业知识与品味。

hackernews · theanonymousone · 12月4日 07:24 · [社区讨论](https://news.ycombinator.com/item?id=50757517)

**「背景」** “技术债”是软件工程中的既有概念，指为求快速交付而做出的设计取舍，会在后续修改与维护时产生额外成本。这篇文章把类似的逻辑从代码扩展到认知层面，主张使用生成式 AI 完成写作、设计与编程时，跳过亲手推演的过程，也就跳过了发现想法边界与后果的环节。文中引用了 Joan Didion 1976 年在《纽约时报书评》发表的《我为什么写作》中“我写作完全是为了弄清自己在想什么”一句，作为写作即思考的例证。

**「实际影响」** 对开发者而言，文章与讨论指向一个可操作的问题：如果团队用 LLM 生成了自己无法完整解释的代码或设计，那么日后调试、演进和交接的成本就落到了未必具备相应理解的人身上。评论者 pton\_xd 描述了自己的具体体验——越是依赖 LLM，对功能与交互“应该是什么样”的个人判断就越模糊，因为他不再通过直接迭代来打磨自己的构想。

**「社区讨论」** 评论者 randcraw 称赞这是多年来关于 AI 最有洞见、资料最扎实的哲学文章，但提出一个反向观点：AI 带来的技术债未必需要由人类偿还，如果未来的维护与演进由 AI 代理协调完成，偿债主体就会转移。评论者 yodsanklai 则表示不认同这种担忧，称自己已不再写代码，这与 pton\_xd 关于品味退化的自述形成对照；bentt 则把话题类比到体力在百年间失去经济效用，用以讨论能力贬值。以上均为个人观点与经验，不构成共识或实证结论。

**标签**: `#generative-ai`, `#intellectual-debt`, `#ai-and-society`, `#human-expertise`, `#software-maintenance`

---

<a id="item-tech-news-4"></a>
### [美国银行被指将社保号哈希共享给 Reddit 与 X](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) ⭐️ 8.0/10

一篇由 Melurna 发布的研究报告称，多家美国银行通过网页追踪系统，在用户点击提交之前就把社会保障号（SSN）以哈希形式传给 Reddit 和 X 的广告平台。评论者指出，美国 SSN 的可能取值约十亿种，用预计算查找表或现代 CPU 在约两分钟内生成全部 SHA-256 哈希即可反推真实号码，而无随机盐会让这种反推更容易；文章未说明是否加盐。报告点名 CIT Bank 和 Northwest Bank 为涉事机构之一，但整体范围与具体银行名单仍不完整。

hackernews · DeepLogin · 12月4日 12:37 · [社区讨论](https://news.ycombinator.com/item?id=50759957)

**「背景」** 隐私与广告追踪领域此前已有类似问题：网页表单可能在用户点击提交前就通过追踪脚本收集输入内容，而美国社会安全号码（SSN）的取值空间约有十亿种，这让哈希值容易被预计算表反推。此次报道正是把这一机制与银行在线开户表单以及 Reddit 和 X 的广告追踪系统联系起来。

**「实际影响」** 对使用这些银行在线表单的用户来说，SSN 哈希一旦进入广告平台的追踪链路，就可能与 Cookie 标识关联并被还原为明文号码，因此应把此类表单填写视为高风险操作。对开发者和数据治理团队而言，这意味着在表单提交前由第三方脚本触发的字段采集必须在同意管理和脚本审计中单独检查，不能只依赖“已哈希”作为脱敏保证。

**「社区讨论」** 评论者 rkagerer 质疑银行为何会在用户点击提交前就发送数据，并指出文章未说明是否使用随机盐；andrew\_eu 补充说，在现代 CPU 上生成十亿个 SSN 的 SHA-256 哈希只需约两分钟。kragen 则批评报告未公开全部涉事银行名单，希望知道自己是否受影响；thisislife2 追问银行共享这些数据究竟能获得什么好处，以及 X 或 Reddit 是否会为此付费。

<details><summary>参考链接</summary>
<ul>
<li>Bank Forms Sent Hashed SSNs to Reddit and X Trackers - Ecommerce Paradise</li>

</ul>
</details>

**标签**: `#privacy`, `#web tracking`, `#security`, `#data leakage`, `#financial services`

---

<a id="item-tech-news-5"></a>
### [Weavon：9.3 MB 的 Rust 版 Pandoc，宣称兼容 99.93% 且快 15–50 倍](https://github.com/weavon/weavon) ⭐️ 8.0/10

开发者 deyvium 在 Show HN 发布了 Weavon v0.2.0，自称是 Pandoc 3.13 的“直接替换”实现，用安全 Rust 编写，在 macOS ARM64 上是单个 9.3 MB 的 strip 后二进制，除 libSystem 外无运行时依赖。作者称其支持 Pandoc 3.13 的全部 52 种输入格式与 77 种输出格式（含 Lua 5.4.8、LPeg、citeproc 和 194 种语法高亮语言），在 65,937 个 Pandoc 基线测试中匹配 65,891 个单元，即 99.93%，其余 46 个为有意差异；在 Apple Silicon 的 1 MB 基准上比 Pandoc 3.13 快 15.3 至 49.7 倍，峰值内存低 5.6 至 19.2 倍。v0.2.0 还附带纯 Rust 内嵌 PDF 引擎，支持 Unicode 字体子集化、TeX 数学、SVG 渲染以及 PDF/A 与 PDF/UA 标签，因此生成 PDF 不再需要 TeX Live；此外提供 DOCX/PPTX 无损往返、沙箱化 WebAssembly 过滤器、内置 LSP 与 MCP 服务器、实时预览、面向 Office 与 PDF 的 git diff 驱动，以及 Python 和 Node 绑定。上述性能与兼容性数字均为作者自述、尚无独立验证，项目也仅处于 0.2.0 阶段。

hackernews · deyvium · 12月4日 16:03 · [社区讨论](https://news.ycombinator.com/item?id=50762625)

**「背景」** Pandoc 是 John MacFarlane 用 Haskell 编写的文档转换工具，采用 GPL 授权，广泛用于 Markdown、LaTeX、DOCX 等格式互转；但其二进制体积较大，生成 PDF 通常还需另行安装数 GB 的 TeX Live。Weavon 以 0.2.0 版本自称是 Pandoc 3.13 的兼容替代实现，所引测试通过率与基准成绩均由作者自行公布，尚待独立验证。

**「实际影响」** 对于需要在 CI 或容器中批量转换文档的团队，Weavon 声称的 9.3 MB 单二进制和无需 TeX Live 的 PDF 输出，可显著缩小部署镜像并减少外部依赖；但它目前是 0.2.0，基准测试由作者自测且未经独立验证，且评论者质疑其在 GPL 代码上的“净室”重写。实际替换前，应先用自有文档集做回归比对，而不只依赖 65,937 项基线中 99.93% 的通过率。

**「社区讨论」** 评论者普遍认可其工程价值，但争论集中在许可与伦理上：zmmmmm 和 riedel 认为对 GPL 软件做如此规模的“净室”重写近乎绕开许可证约束，riedel 称其“在伦理上处于灰色地带”；loufe 则盛赞作者个人网站的实现质量。hmokiguess 表示更愿意继续支持 Pandoc 原作者和这个少见的优秀 Haskell 项目；tmoertel 追问直接生成 PDF 时是否采用与 TeX 相同的 Knuth-Plass 段落排版算法，该问题在给出的评论中尚未得到回答。

<details><summary>参考链接</summary>
<ul>
<li>GNU General Public License v3.0 or later | Software Package Data Exchange (SPDX)</li>

</ul>
</details>

**标签**: `#Rust`, `#Pandoc`, `#document-conversion`, `#PDF-generation`, `#open-source`

---

<a id="item-tech-news-6"></a>
### [千问开源 Qwen4-35B-A3B 多模态 MoE 模型](https://mp.weixin.qq.com/s/Mbuj_B5_cB-M-ZEtW_3_Ug) ⭐️ 8.0/10

12 月 4 日，千问团队在魔搭社区和 Hugging Face 开源了 Qwen4-35B-A3B 的模型权重，开发者可按 Apache 2.0 协议免费下载、部署和商用。该模型是原生多模态混合专家架构，支持百万词元上下文，每次推理激活 30 亿个参数。千问团队称量化版本可在单张显卡上运行，但未公布基准测试结果与具体架构细节。

telegram · zaihuapd · 12月4日 02:50

**「背景」** Qwen4 系列此前已推出旗舰模型 Qwen4-Max，其骨干网络规模达 2.4 万亿参数，具备原生视觉能力和百万词元上下文窗口；据 QwenLM 在 GitHub 上的说明，开源版 Qwen4 系列共享 Qwen4-Max 的架构与训练技术，并建立在 Qwen3.8-Flash-Next 之上。此次开源的 Qwen4-35B-A3B 是该系列中面向本地部署的小规模混合专家版本，权重以 Apache 2.0 协议发布。

**「影响」** 对开发者而言，Apache 2.0 协议允许直接商用和修改权重，且每次推理仅激活 30 亿参数、量化后可单卡运行，自部署的硬件门槛相对较低；但团队未提供量化后的精度损失和显存占用数据，实际部署前需自行验证量化版本在目标显卡上的可用性。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://qwen.ai/blog?id=qwen4-max">Qwen4 -Max: Your New Teammate Has Arrived</a></li>
<li><a href="https://github.com/QwenLM/qwen4">GitHub - QwenLM/ Qwen4 : Qwen4 is the foundation model developed by...</a></li>

</ul>
</details>

**标签**: `#multimodal models`, `#open source`, `#mixture-of-experts`, `#LLM release`, `#long context`

---

<a id="item-tech-news-7"></a>
### [Chrome 将于 2027 年 3 月 15 日起停止信任 ECDSA P-256 证书](https://blog.google/security/keeping-https-connections-safe-in-chrome/) ⭐️ 8.0/10

Chrome 安全团队于 12 月 3 日宣布，自 2027 年 3 月 15 日起，Chrome 将不再信任使用 ECDSA P-256 密钥的 CA；证书链挂在这类 CA 下的网站需要更换证书，否则会显示全屏警告页。同日 Mozilla 表示，因美国国安局建议立即迁移至后量子密码，Firefox 将调整密钥共享配置：在无法使用混合后量子方案时优先采用 P-384，而非 P-256。

telegram · zaihuapd · 12月4日 06:27

**「背景：P-256、P-384 与后量子密钥交换」** P-256 是 NIST 标准化的一类椭圆曲线，长期被广泛用于网站 TLS 证书签名和密钥交换；P-384 则是同族中安全强度更高、计算开销更大的曲线选项。据搜索结果，美国国家安全局 12 月 2 日发布建议，敦促尽快迁移到后量子密码，并在无法部署混合后量子方案时以 P-384 或更强曲线作为传统回退；Mozilla 的相关调整正是据此提出，在无法启用 X25519MLKEM768 时推荐使用 P-384。这一背景解释了为何 Chrome 的证书信任变更与 Mozilla 的密钥交换配置调整在同一时间点出现。

**「对站点运维的影响」** 受影响站点须在 2027 年 3 月 15 日前完成证书重签，改用不被停止信任的 CA 或密钥类型，否则 Chrome 用户将看到全屏拦截警告；运维方宜尽早盘点现有证书链，确认其根 CA 是否使用 ECDSA P-256。

<details><summary>参考链接</summary>
<ul>
<li>Accelerating Mozilla&#x27;s post-quantum cryptography transition</li>
<li>No Fire Yet (as of This Writing), but Plenty of Smoke Around NIST&#x27;s P-256 Elliptic Curve</li>

</ul>
</details>

**标签**: `#TLS certificates`, `#post-quantum cryptography`, `#Chrome security policy`, `#browser trust stores`, `#certificate migration`

---

<a id="item-tech-news-8"></a>
### [Wax：为 WebAssembly 提供更易读的高层语法](https://tarides.com/blog/2026-11-26-wax/) ⭐️ 7.0/10

Tarides 博客介绍了 Wax，一种面向 WebAssembly 文本格式（WAT）的更易读的高层语法，目标是让 wasm 更便于人工编写，并且能反向转译回高层语言。Wax 采用可读的 SSA 风格设计，作者特别强调其“反向箭头”——从 WAT 回到高层语言——是工程上最有意思的部分。目前这是博客层面介绍的工具设计，尚未提供独立测量或正式发布信息。

hackernews · theanonymousone · 12月4日 15:12 · [社区讨论](https://news.ycombinator.com/item?id=50761885)

**「背景」** WebAssembly 的文本格式 WAT 采用扁平的 S 表达式结构，主要充当工具与编译器使用的中间表示，而非供人直接编写。Tarides 此前曾发布关于 Wasm\_of\_ocaml 优化工作的文章，介绍两个编译器上的性能计划。Wax 在此基础上尝试提供一种更接近高层语言的语法，并特别关注从 WAT 反向转译回高层语言的能力。

**「影响」** 对需要阅读或修改 wasm 文本的编译器开发者而言，Wax 的价值主要在于反向转译路径：它可能让从 WAT 恢复高层语言代码的流程更可行，而不只是另一种手写 wasm 的方式。不过其实际可用性仍取决于工具实现与对现有 WAT 的兼容程度，博客并未给出这些细节。

**「社区讨论」** 评论者 pcwalton 将 Wax 的可读 SSA 风格类比为 GCC 的 GIMPLE——后者被设计成 C 的子集，而 LLVM IR 的语法与常规语言差异很大；他认为 wasm 因具备高层控制流，可以更接近高层语言。gavinray 则质疑 WAT 本就不是为人工编写而设计，它更像 LLVM IR 这类中间表示，并认为 Wax 唯一真正的用途是反向从 WAT 转回高层语言；pyrolistical 则设想用 Wax 转译回 Zig。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Understanding_the_text_format">Understanding WebAssembly text format - WebAssembly | MDN</a></li>
<li><a href="https://www.teapawt.org/tarides_">Tarides (@ tarides _) | teapawt</a></li>

</ul>
</details>

**标签**: `#WebAssembly`, `#WAT`, `#compiler-tooling`, `#programming-languages`, `#IR-syntax`

---

<a id="item-tech-news-9"></a>
### [I pen plotted secp256k1 \(Bitcoin&\#x27;s elliptic curve\)](https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve) ⭐️ 7.0/10

The author describes pen-plotting Bitcoin&\#x27;s secp256k1 elliptic curve, blending cryptographic mathematics with generative art, with Hacker News commenters providing technical context and correcting misconceptions about curve backdoors.

hackernews · futurecat · 12月4日 16:47 · [社区讨论](https://news.ycombinator.com/item?id=50763308)

**标签**: `#cryptography`, `#secp256k1`, `#bitcoin`, `#generative-art`, `#technical-deep-dive`

---

<a id="item-tech-news-10"></a>
### [用 Actor 模型取代线程的业余操作系统设计](https://www.timdbg.com/posts/dbgos-actor-model/) ⭐️ 7.0/10

开发者 Tim 在一篇技术博文中介绍了自己用 Actor 模型而非线程构建的业余操作系统 DbgOS。该系统以消息传递的 Actor 作为并发的基本单位，而不是依靠线程和共享内存。博文随后在 Hacker News 上引发讨论，获得约 286 分和 141 条评论。作者在文中论证了这种架构在隔离性和并发处理上的取舍，但文章本身并未给出可独立验证的性能数据。

hackernews · ingve · 12月4日 09:34 · [社区讨论](https://news.ycombinator.com/item?id=50758542)

**「背景」** Actor Model 由 Carl Hewitt 在 1970 年代提出，是一种把并发计算组织为互相独立、只能通过消息通信的“actor”的模型，与线程共享内存、加锁同步的思路相对。社区讨论中有人指出，COBOL 标准中的队列机制在 1970 年代已让程序从队列读取数据、处理后再写入下游队列，形成有向无环的数据与事务流，并按队列负载和背压增开读取进程来扩展，这可视为早期类似实践。另一位评论者则提醒，最简 Actor 系统通常只支持单向发送消息，要实现请求—响应就得在其上叠加远程过程调用，因而所谓“非阻塞”在实际系统中存在取舍。

**「影响」** 对关注并发模型的操作系统开发者而言，这一设计的核心约束在于：Actor 系统最简形式只支持单向消息发送，因而天然非阻塞，但表达力有限，实际使用中往往要在其上叠加远程过程调用（RPC）等机制来补足请求-响应交互，这又会重新引入阻塞问题。因此评估此类设计时，需要分清哪些非阻塞特性来自模型本身，哪些只是通过额外机制绕开。

**「社区讨论」** 有评论者指出，COBOL 标准中的队列机制在 20 世纪 70 年代就已形成类似的 Actor 式数据流：程序从指定队列读取输入、处理后写入数据存储和下游队列，构成 DAG 式的事务处理环境，并通过监控队列负载与背压来扩容。另一些评论者对“非阻塞”的说法持怀疑态度，认为经典 Actor 系统的单向消息虽非阻塞，但通常会引入 RPC 来获得更强的交互能力，从而带来新的阻塞权衡。还有评论者推荐了 Hoare、Armstrong 与 Hewitt 同台的讨论视频，以及 Hewitt、Meijer、Szyperski 讲解 Actor 模型的演讲；并有人提出用线性类型实现消息传递中的所有权转移，以避免内存拷贝并保持单写者约束。

**标签**: `#actor model`, `#operating systems`, `#concurrency`, `#os design`, `#hobby os`

---

<a id="item-tech-news-11"></a>
### [HN 招聘帖趋势可视化项目](https://hnjobs.mathieularose.com/) ⭐️ 7.0/10

一个名为 HN Jobs Trends 的数据可视化项目开始追踪 Hacker News 招聘主题帖中的趋势，作者是 Mathieularose，项目由 Hacker News 用户 rzk 发布。该项目汇总并展示 HN 招聘线程的数据走势，但未提供数据源、统计口径或更新方式等具体技术细节，因此目前只能确认它是一个分析工具，而非正式发布的产品或经独立验证的就业指标。

hackernews · rzk · 12月4日 15:57 · [社区讨论](https://news.ycombinator.com/item?id=50762554)

**「背景」** Hacker News 长期每月发布“Who is Hiring”（谁在招聘）和“Who wants to be hired”（谁想被雇佣）两个主题帖，求职者和招聘方在帖内以评论形式发布职位或求职信息，因此这些帖子的评论数量常被当作科技行业招聘热度的粗略代理指标。Horizon 此前汇总的讨论曾指出，这两个帖子的评论数还存在季节性波动，例如“Who is Hiring”的评论数在 1 月低约 13%、5 月高约 14%，而“Who wants to be hired”则呈现相反的走势。该可视化项目正是在这类按月积累的公开数据上做趋势追踪。

**「对使用者的影响」** 把 HN 招聘帖评论数当作实时就业指标的使用者需要留意：当月数据会明显偏低，因为评论在最初几天后仍持续涌入，而新帖往往才发布数天；评论者建议将它与 FRED 的 Indeed 软件岗位发布数等外部指标交叉验证，并注意该数据仅覆盖约 15 年，无法反映 2008–2009 年降温和 DotCom 泡沫破裂。

**「社区讨论」** 评论者指出该数据源存在明显缺陷：seizethecheese 称自己分析过同类帖子，10 月帖显示的 660 条评论中只有 449 条出现在前 3 天，而 12 月帖发布仅 2.5 天，统计被严重低估；他还提到评论分布随时间变化，2015 年 81% 的评论集中在最初 24 小时。sixhobbits 推荐参考圣路易斯联储 FRED 的 Indeed 软件岗位发布指数，认为它虽不完美但比 HN 招聘帖更接近科技行业冷热感受，而 ryandrake 认为 HN 的 Who&\#x27;s Hiring 时间跨度太短，看不到 2008-2009 年降温和互联网泡沫破裂。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=50762554">HN Jobs Trends | Hacker News</a></li>

</ul>
</details>

**标签**: `#tech-industry`, `#job-market`, `#data-analysis`, `#hacker-news`, `#visualization`

---

<a id="item-tech-news-12"></a>
### [How I almost found the eMudhra d=4 Private Key](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) ⭐️ 7.0/10

A security researcher&\#x27;s write-up about nearly recovering a weak ECDSA private key with a trivially small d value, prompting substantive HN discussion on key weakness and brute-force approaches.

hackernews · hannob · 12月4日 09:15 · [社区讨论](https://news.ycombinator.com/item?id=50758376)

**标签**: `#cryptography`, `#security`, `#ECDSA`, `#private-key`, `#vulnerability`

---

<a id="item-tech-news-13"></a>
### [SemiAnalysis：亚马逊 Trainium3 性价比超越 GB300](https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna) ⭐️ 7.0/10

SemiAnalysis 报道称，亚马逊在 re:Invent 2026 后发布的 Trainium3 定制 AI 芯片已进入 InferenceX 评测，并在每美元性能上优于 GB300。该机构表示，其微基准测试验证了 Annapurna 围绕机器学习负载从零设计 Trainium 微架构的思路，但公开摘要未给出具体基准方法、数值或独立验证结果。亚马逊正推动将 Trainium 以商用芯片形式对外销售，CEO Andy Jassy 在 2026 年第三季度财报电话会上称外部销售将在明年进行；这一安排源于 2025 年 12 月重组后将 Annapurna 置于 Peter DeSantis 领导、直接向 Jassy 汇报的独立组织之下。文章还提到新公布的 SRAM 低延迟解码芯片 Trainium3SR，以及 Trainium4 和 Graviton5 的更多细节。

rss · Semianalysis · 12月4日 04:01

**「背景」** SemiAnalysis 此前在 Trainium2 深度分析中判断，亚马逊正沿着“芯片、系统与编译器/框架层面都能提供有竞争力自研芯片”的路径前进；一年后又将 Trainium3 形容为“Amazon Basics 版 TPU”。2025 年 12 月的重组把负责自研芯片的 Annapurna 划入由 Peter DeSantis 领导、直接向 CEO Andy Jassy 汇报的独立组织，拥有独立于 AWS 的损益表；亚马逊 CEO Andy Jassy 在 2026 年第三季度财报电话会上确认，Trainium3 将在次年对外销售，而不只通过 AWS 出租。

**「对外销售芯片的影响」** 对潜在的外部采购方而言，关键变化在于 Trainium3 可能不再只能通过 AWS 租用：SemiAnalysis 提到，Andy Jassy 在 2026 年第三季度财报电话会上已确认，Trainium3 将从明年开始对外销售；Annapurna 也已作为独立组织运营，拥有独立损益。不过，SemiAnalysis 所称“每美元性能优于 GB300”目前只有其自有微基准支持，文中未给出方法、具体数字或第三方复现，因此采购方在评估替代方案时应把这当作待验证的厂商/分析机构主张，而不是已独立确认的结论。

**标签**: `#custom silicon`, `#AI hardware`, `#Trainium3`, `#AWS`, `#benchmarking`

---

<a id="item-tech-news-14"></a>
### [Anthropic 公测 Terraform provider，代码管理 Claude 智能体与工作区](https://x.com/ClaudeDevs/status/2128621163396088106) ⭐️ 7.0/10

Anthropic 宣布其 Terraform provider 进入公开测试阶段，开发者只需编写一份配置代码，即可创建和管理 Claude 托管智能体、工作区与成员。配置可与其他基础设施一并纳入版本管理，改动生效前可先预览和审查；官方演示中，执行一次命令就完成了工作区、成员和智能体的创建。使用时需将 provider 设为 anthropics/anthropic。该工具目前处于公开测试阶段，而非正式发布版本。

telegram · zaihuapd · 12月4日 04:35

**「背景」** Terraform 是 HashiCorp 主导的开源基础设施即代码工具，通过 provider 插件对接各平台 API，把资源写入配置文件后统一进行版本管理和变更审批。Anthropic 此次把 Claude 托管智能体、工作区和成员纳入同一套机制，意味着 AI 资源的创建与调整可以复用团队既有的 Terraform 工作流，而不必在控制台手工操作。

<details><summary>参考链接</summary>
<ul>
<li>Anthropic Provider - Terraform Registry</li>

</ul>
</details>

**标签**: `#Terraform`, `#Anthropic`, `#Claude`, `#infrastructure-as-code`, `#AI agents`

---

<a id="item-tech-news-15"></a>
### [谷歌搜索 AI 模式全球推送 Gemini 4 Neon](https://x.com/Google/status/2128672364518887798) ⭐️ 7.0/10

12 月 4 日，谷歌宣布在搜索的 AI 模式中开始向全球 Google AI Pro 和 Ultra 订阅用户推送名为 Gemini 4 Neon 的模型。订阅用户可在模型下拉菜单中选择该模型，用于处理较复杂、需要多步分析的问题。该消息源自一条 Telegram 摘要所引用的谷歌 X 帖子，未提供模型版本号、技术细节、基准测试或独立验证，具体能力与推送进度仍待确认。

telegram · zaihuapd · 12月4日 05:52

**「背景」** Google 搜索的 AI 模式此前默认使用 Gemini 4 Hydrogen，这是谷歌成本最低的模型。据 9to5Google 报道，随着本次推送，AI Pro 和 AI Ultra 订阅用户除 Hydrogen 外，还可以在模型下拉菜单中选择 Neon 与 Carbon；选定模型后，搜索会自动切换到 AI 模式。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://9to5google.com/2026/12/04/gemini-4-neon-now-available-for-ai-mode-in-google-search/">Gemini 4 Neon now available for AI Mode in Google Search</a></li>

</ul>
</details>

**标签**: `#Google`, `#Gemini`, `#AI Mode`, `#search`, `#subscription`

---

<a id="item-tech-news-16"></a>
### [盖茨吁国会约束 Anthropic 与 OpenAI 等 AI 公司权力](https://www.forbes.com/sites/maryroeloffs/2026/12/03/bill-gates-warns-of-anthropic-openai-and-elon-musks-unprecedented-power/) ⭐️ 7.0/10

比尔·盖茨在 12 月 3 日《经济学人》发布的访谈中表示，Anthropic、OpenAI 以及马斯克旗下 AI 公司的领导者掌握了“前所未有”的权力，主张应由政府加以约束。他说这些企业已无法自行调控 AI，并呼吁美国国会“做好准备、变得更懂”。盖茨把网络安全、生物安全和就业列为最担心的三类影响，同时认为 AI 有望推动全球儿童死亡率趋近于零。

telegram · zaihuapd · 12月4日 12:19

**「背景」** 盖茨此前长期主张对人工智能设定安全底线，但这次表态的指向更为具体：他把 Anthropic、OpenAI 和马斯克旗下 AI 公司的负责人单列为权力过度集中的对象，并明确要求国会介入，而非仅靠企业自律。这一呼吁出现在各国政府正加快讨论 AI 监管规则的阶段，但他本人在访谈中并未提出具体的立法条款或监管机制。

**「影响」** 对 AI 开发者而言，这一表态把监管压力指向头部模型公司的决策权，并暗示国会需要提升技术理解能力来设计约束机制；但访谈摘要只给出了方向性呼吁，没有提出具体立法工具或执行条件。

**标签**: `#AI governance`, `#AI regulation`, `#OpenAI`, `#Anthropic`, `#Bill Gates`

---

## 全球芯片

<a id="item-chip-news-1"></a>
### [SemiAnalysis 估算逾 1.5 吉瓦受限英伟达芯片流入中国](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45951741119501db9e7cd004c9&amp;url=https%3a%2f%2fcryptobriefing.com%2fnvidia-restricted-chips-china-semianalysis%2f&amp;c=8101778290850389554&amp;mkt=en-us) ⭐️ 8.0/10

研究机构 SemiAnalysis 估算，已有超过 1.5 吉瓦（GW）的受出口管制英伟达芯片进入中国。该数字属于分析机构的估算，而非海关或企业确认的出货数据；报道未披露涉及的具体芯片型号、统计时间区间与测算方法。报道同时提到美国正在收紧对第三国转运的管制规则，但未说明新规的具体条款内容与生效日期。

rss · Bing News - China chip policy · 12月4日 14:26

**「背景」** 据《纽约时报》2025 年 4 月 16 日报道，特朗普政府当时正是援引 SemiAnalysis 的估算——DeepSeek 可获取约 6 万块英伟达芯片、其中 2 万块属于被限制对华出口的型号——来推动收紧英伟达对华 AI 芯片销售。此次 SemiAnalysis 给出的 1.5 GW 以上受限芯片流入估算，把关注点从单一客户的可获得数量扩展到以功率规模计量的整体流入量，但目前尚无芯片型号、统计区间与测算方法的公开说明，该数字仍属分析机构估算而非官方确认的出货数据。

**「实际影响」** 若 SemiAnalysis 的估算成立，超过 1.5 GW 的受限英伟达芯片已流入中国，说明美国现行出口管制——包括针对第三国转运的收紧规则——在执法环节仍有明显缺口，后续核查与许可审查可能进一步向东南亚等中转地集中。英伟达 CEO 黄仁勋在参议院听证会上承认其 AI 芯片被走私进入中国，使这一缺口从分析师估算上升为公司层面的公开确认，也加大了对相关采购方（如被调查的 Megaspeed）追责的压力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2025/04/16/technology/nvidia-deepseek-china-ai-trump.html">US Officials Target Nvidia and DeepSeek Amid Fears of...</a></li>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-02/jensen-huang-admits-nvidia-ai-chips-were-diverted-to-china">Huang Says Nvidia Chips Diverted to China , Reversing... - Bloomberg</a></li>
<li><a href="https://www.bbc.com/news/articles/cmrrgn7k29wdo">Nvidia &#x27;s Huang says chips were smuggled to China in Senate...</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#中美芯片合作`

---

<a id="item-chip-news-2"></a>
### [美两党参议员质询黄仁勋：英伟达芯片流向与中国业务](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.yahoo.com%2fnews%2fpolitics%2farticles%2fsenators-press-nvidia-ceo-where-205735015.html&amp;c=12054519559148007370&amp;mkt=en-us) ⭐️ 7.0/10

美国两党参议员就英伟达（NVIDIA）芯片可能被转售或流向受限目的地、首席执行官黄仁勋与某技术采购方的关系，以及英伟达对华业务提出质询。目前公开的信息仅有这一概述，未披露参与质询的参议员姓名、所属委员会、质询或听证的日期，也未说明具体指控内容与该采购方的身份。英伟达方面的回应、以及此事是否牵涉具体出口管制条款，均无细节可供核实。

rss · Bing News - NVIDIA and China · 12月4日 12:57

**「背景」** 该报道未提供可核查的直接前情：既未指明涉事参议员姓名、所属委员会、听证或质询日期，也未说明所指“芯片流向转移”的具体指控或涉及的技术采购方身份，因此无法据现有材料确认此前的相关调查、规则或裁决。可确认的仅是，黄仁勋此次面对的是两党参议员就英伟达对华业务提出的质询，而具体许可安排与政策条款在源内容中并未交代。

**「影响」** 黄仁勋在宣誓作证时承认英伟达 AI 芯片曾被转运至中国，逆转了公司多年来的否认，使参议员的质询从政策立场之争转向具体的合规问题（tool-3-2）。这一承认对英伟达对华出货构成直接约束：公司此前一直积极游说反对芯片出口管制，而支持管制的参议员如今掌握其自认发生过转运的证据，后续对华销售与出口许可将面临更严格的审查（tool-3-1）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/03/technology/jensen-huang-nvidia-senate-hearing.html">Senators Rebuke Nvidia CEO Jensen Huang in Combative 3-Hour...</a></li>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-02/jensen-huang-admits-nvidia-ai-chips-were-diverted-to-china">Huang Says Nvidia Chips Diverted to China , Reversing... - Bloomberg</a></li>

</ul>
</details>

**标签**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-3"></a>
### [Senate Chip Probe Widens With Nvidia Records Order](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fsenate-chip-probe-widens-with-nvidia-records-order%2far-AA2iTtvn&amp;c=4231072854025767181&amp;mkt=en-us) ⭐️ 7.0/10

A US Senate chip probe has widened with a records order involving Nvidia, signaling continued congressional scrutiny of semiconductor policy and Nvidia&\#x27;s China-related business.

rss · Bing News - NVIDIA and China · 12月4日 13:43

**标签**: `#英伟达`, `#对华出口管制`, `#美国芯片政策`, `#中美芯片合作`

---

<a id="item-chip-news-4"></a>
### [腾讯、阿里、字节调整 2027 算力预算转向国产方案](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20261204A0BC6700&amp;c=8551101656189185315&amp;mkt=en-us) ⭐️ 7.0/10

2026 年 12 月 2 日路透社援引四位知情人士的消息称，腾讯、阿里巴巴、字节跳动正在重新安排 2027 年的算力预算，把原本投向英伟达芯片和海外算力服务的资金转向国产芯片方案。报道提到，腾讯原计划 2027 年投入不少于 300 亿元人民币采购英伟达芯片，这一数字成为预算调整前的参照。报道同时明确，三家公司都没有宣布已经完成采购转向，国产芯片也还没有被证明能够全面替代英伟达。至于这些钱为何重新分配、国产供应商能承接多少需求，报道均未给出确切结论。

rss · Bing News - China domestic chips · 12月4日 08:44

**「背景」** 路透社 2026 年 12 月 2 日援引四名知情人士称，腾讯原计划 2027 年投入不少于 300 亿元购买英伟达芯片，如今这笔预算的投向正在调整。此前美国对华芯片出口管制已限制英伟达高端 AI 芯片对华销售，使中国互联网企业获取先进算力面临不确定性；但本报道未说明具体管制条款，也未给出国产替代方案的交付时间表。

**「对英伟达中国订单与国产替代的实际影响」** 若腾讯按知情人士所述，把原计划 2027 年不少于 300 亿元人民币的英伟达芯片采购预算转向国产方案，最直接的影响是英伟达在华大客户订单面临下调风险，而国产 AI 芯片供应商可能获得原本流向海外算力服务的预算份额。但报道明确指出，采购转向尚未完成，国产芯片也未证明能全面替代英伟达，因此这目前只是 2027 年的预算规划意向，实际出货量和替代比例仍待观察。

**标签**: `#英伟达`, `#国产芯片`, `#AI 算力`, `#对华出口管制`, `#中美芯片合作`

---

<a id="item-chip-news-5"></a>
### [国产端侧 AI 芯片进入影石 Insta360 旗舰运动相机主控](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fwww.msn.cn%2fzh-cn%2f%25E6%258A%2580%25E6%259C%25AF%2f%25E6%258A%2580%25E6%259C%25AF%25E5%2585%25AC%25E5%258F%25B8%2f%25E5%259B%25BD%25E4%25BA%25A7%25E7%25AB%25AF%25E4%25BE%25A7ai%25E8%258A%25AF%25E7%2589%2587%25E8%25BF%259B%25E5%2585%25A5%25E5%2585%25A8%25E7%2590%2583%25E5%25A4%25B4%25E9%2583%25A8%25E5%2593%2581%25E7%2589%258C%25E6%2597%2597%25E8%2588%25B0%25E4%25BA%25A7%25E5%2593%2581%25E7%25BA%25BF%2far-AA2iTcoP&amp;c=6789772132307701084&amp;mkt=en-us) ⭐️ 7.0/10

12 月 1 日，全球智能影像品牌影石 Insta360 发布新一代旗舰运动相机 AcePro3，主打 8K 视频、AI 高光精选与智能主体追踪。据无锡日报报道，该机核心主控并非来自海外厂商，而是一颗国产端侧 AI 芯片，意味着国产端侧 AI 芯片进入全球头部品牌的旗舰产品线。报道同时称新机上市首日拿下抖音、京东、天猫运动相机品类单品销量第一，这属于宣传口径，尚待第三方数据验证。报道未披露芯片供应商名称、制程节点、算力或内存带宽参数、出货量及设计导入条款。

rss · Bing News - China domestic chips · 12月4日 15:36

**「背景」** 影石 Insta360 的 Ace Pro 系列此前已推出 Ace Pro 2，该机型为带翻折屏的运动相机；12 月 1 日发布的 Ace Pro 3 是该系列的新一代旗舰，将 8K 视频、AI 高光精选和智能主体追踪等功能集成到小型机身中。信源未披露这款核心主控国产端侧 AI 芯片的厂商、制程或性能参数，因此无法核实其与此前产品所用主控的具体差异。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://rutube.ru/video/1e7c6ade7d02332904854f4a10910d01/">Insta 360 Ace Pro 2 - экшн камера с откидным дисплеем. Что???</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#端侧AI芯片`, `#AI 算力`, `#芯片供应链`

---

<a id="item-chip-news-6"></a>
### [中国电信发布星辰 Xing4.1-Preview，称基于国产芯片与框架完成训练](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2ffinance.sina.com.cn%2ftech%2fdigi%2f2026-12-04%2fdoc-inkayizm5736336.shtml&amp;c=10053731476404863521&amp;mkt=en-us) ⭐️ 7.0/10

中国电信于 12 月 4 日正式发布星辰大模型系列新成员 Xing4.1-Preview，该模型此前已在多个平台开源。中国电信称，这是一款采用 MoE 混合专家架构的新一代基础大模型，基于国产芯片和国产框架完成训练，实现芯片、框架、训练全流程国产化，并宣称数据、模型、推理全链路自主研发。该模型由中国电信人工智能科技（北京）有限公司开发。报道未披露所用芯片型号、算力规模、训练数据量或性能基准等可核查细节。

rss · Bing News - China domestic chips · 12月4日 09:00

**「背景」** 星辰系列原名 TeleChat，Xing4.1-Preview 是该系列采用稀疏 MoE 架构的最新一代模型。据 Hugging Face 上的模型页面，该模型已于 11 月 17 日前后在平台开源，并另有一个标注 MindSpore（国产深度学习框架）的版本。中国电信此次正式发布，重点强调芯片、框架、训练全流程国产化；相较早前的开源动作，此次新增的是对国产算力全栈训练路径的明确表述，但报道仍未披露所用芯片型号、算力规模与训练数据量。

**「影响」** 若上述说法成立，这意味着国产芯片与国产训练框架的组合已在基础大模型训练环节实际落地，为国产算力生态提供了可参照的案例；但由于芯片型号、集群规模和基准测试数据均未公开，目前无法判断该方案在训练吞吐、互联带宽等关键指标上与主流方案的可比性，也难以量化其对国产芯片出货的拉动作用。

<details><summary>参考链接</summary>
<ul>
<li>XingChen-AGI/Xing4.1-Preview - Hugging Face</li>
<li>XingChen-AGI/Xing4.1-Preview-MindSpore - Hugging Face</li>

</ul>
</details>

**标签**: `#国产芯片`, `#AI 算力`, `#大模型训练`, `#国产框架`, `#自主可控`

---

<a id="item-chip-news-7"></a>
### [黄仁勋向美国议员称不了解 Megaspeed，260 次回答“不知道”](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.bloomberg.com%2fnews%2farticles%2f2026-12-05%2fnvidia-s-huang-asserted-lack-of-knowledge-about-megaspeed-chips&amp;c=1236183202857573276&amp;mkt=en-us) ⭐️ 6.0/10

据彭博社报道，英伟达首席执行官黄仁勋在一次马拉松式的私下简报中，向美国议员表示自己对一家关键企业客户及其芯片情况缺乏了解，并反复以“我不知道”或“我不记得”作答，累计达 260 次。报道点出了该客户为 Megaspeed，但没有说明所涉芯片的具体型号，也没有交代 Megaspeed 在英伟达业务中的具体角色。报道未显示美国国会或监管机构已就此采取任何具体的立法或监管行动，相关追问仍停留在议员质询层面。

rss · Bing News - NVIDIA and China · 12月4日 16:00

**「背景」** Megaspeed 此前已被置于美国对华芯片出口监管的审视之下，外界关注其是否作为中转渠道获取英伟达受控产品。此次黄仁勋面对议员追问时以“不知道”“不记得”作答，延续的是国会围绕英伟达对华销售与客户尽职调查的质询脉络，而非一项新的出口管制规则或产品变动。

**「影响」** 这一表态的实际后果，是把举证压力推回英伟达：若国会后续要求公司就 Megaspeed 的采购用途和最终流向提交书面说明，英伟达对华客户的合规审查与出货节奏可能面临更严格的追溯要求；目前报道尚未显示任何许可被吊销或出货被叫停。

**标签**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`, `#美国政策`

---

<a id="item-chip-news-8"></a>
### [中芯国际称 2026 年三季度末月产能约 112 万片（折合 8 英寸）](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b46b4124328b61c9ed12f2b7d8f&amp;url=https%3a%2f%2fwww.msn.cn%2fzh-cn%2fmoney%2fother%2f%25E4%25B8%25AD%25E8%258A%25AF%25E5%259B%25BD%25E9%2599%2585-%25E6%2588%25AA%25E8%2587%25B32026%25E5%25B9%25B4%25E7%25AC%25AC%25E4%25B8%2589%25E5%25AD%25A3%25E5%25BA%25A6%25E6%259C%25AB-%25E5%2585%25AC%25E5%258F%25B8%25E7%259A%2584%25E6%259C%2588%25E4%25BA%25A7%25E8%2583%25BD%25E7%25BA%25A6%25E4%25B8%25BA112%25E4%25B8%2587%25E7%2589%2587-%25E6%258A%2598%25E5%2590%25888%25E8%258B%25B1%25E5%25AF%25B8%25E6%25A0%2587%25E5%2587%2586%25E9%2580%25BB%25E8%25BE%2591%2far-AA2iR3r4&amp;c=1745517803770404876&amp;mkt=en-us) ⭐️ 6.0/10

中芯国际（688981）12 月 4 日在投资者关系平台答复提问时称，截至 2026 年第三季度末，公司月产能约为 112 万片，折合 8 英寸标准逻辑。该数字由公司董秘在问答中给出，属公司自行披露的期末产能口径，未说明各制程节点的产能构成。对于投资者同一提问中“今年全年产能增量目标是否不变”，回复未作直接确认。

rss · Bing News - SMIC and Chinese vendors · 12月4日 03:00

**「产能爬坡背景」** 中芯国际的折合 8 英寸月产能此前已跨过百万片门槛：据 TrendForce 数据，截至 2025 年第三季度，公司折合 8 英寸月产能突破 100 万片，此次披露的 2026 年第三季度末 112 万片意味着产能继续抬升。同期公开报道显示，中芯国际 2026 年第三季度产能利用率升至 97.3%，当季折合 8 英寸标准逻辑晶圆销量为 303.37 万片，期末月产能为 111.68 万片，与董秘回复的数字基本吻合。

**「影响」** 这一口径为中芯国际的成熟制程产能规模提供了最新的公司数据，可用作观察其扩产节奏的基准；但披露未拆分制程节点、未给出资本开支，也没有与上一季度或上年同期的对比，因此尚不足以判断新增产能具体投向哪些节点或产品线。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wallstreetcn.com/articles/3763241">8 英 寸 晶圆代工集体涨价！ 涨幅最高20%</a></li>
<li><a href="https://news.ifeng.com/c/8yPqPIGc42z">海外代工受限，谁来承接 国 产 芯 片 转回订单？_ 凤凰网</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#晶圆产能`, `#中芯国际`, `#成熟制程`

---

<a id="item-chip-news-9"></a>
### [MiniMax 新模型适配国产芯片，宣称效率提升三倍](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20261204A06J6K00&amp;c=8279717242439607728&amp;mkt=en-us) ⭐️ 5.0/10

以 12 月 4 日 A 股行情为主的报道称，MiniMax 的新模型已适配国产芯片，并宣称效率提升三倍；但报道没有披露芯片厂商、架构、制程节点、基准测试方法或已确认的部署细节，因此这一说法目前是没有佐证的宣称，并非可验证的实测结果。报道同时记录当日芯片板块冲高：截至 9:53，科创芯片 ETF 汇添富（588750）标的指数涨超 2%，前一日资金净流入超 560 万元；成分股源杰科技涨超 7%，澜起科技涨超 4%，中微公司涨近 4%，拓荆科技、华海清科涨超 2%。这些价格与资金数据只反映市场情绪，不能用于确认上述适配与效率说法。

rss · Bing News - China domestic chips · 12月4日 02:08

**「背景」** 该报道把 MiniMax 的适配说法放在隔夜美股芯片股走强的背景下呈现：费城半导体指数当日收涨 3.9%，随后 A 股芯片板块在 12 月 4 日早盘冲高。所提供的文本没有交代 MiniMax 此前使用的算力平台、本次适配的国产芯片型号，或双方是否存在既有合作，因此无法判断这次适配是首次落地还是既有工作的延续。

**「影响」** 如果 MiniMax 的“三倍效率”说法日后能公开芯片型号、推理配置与测试方法，最直接的影响将是国产 AI 芯片在大模型推理方面多一个可引用的适配案例；而在此之前，该消息只能体现为 12 月 4 日早盘芯片板块与 588750 ETF 的价格和资金波动，尚不足以证明国产芯片实际承接了 MiniMax 的推理负载，也不足以证明它带来了可量化的替代进展。

**标签**: `#国产芯片`, `#AI 算力`, `#模型适配`, `#芯片板块行情`

---

<a id="item-chip-news-10"></a>
### [MiniMax M4 深化国产芯片适配，国产算力潜在需求进一步打开](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fwww.sohu.com%2fa%2f1110228750_121157270&amp;c=4960309837624453454&amp;mkt=en-us) ⭐️ 5.0/10

MiniMax released its native multimodal M4 model with efficient long-context inference on domestic hardware, a signal of China&\#x27;s model-chip commercial loop progress, though the report is mixed with routine market commentary.

rss · Bing News - China domestic chips · 12月4日 03:10

**标签**: `#国产芯片`, `#AI 算力`, `#国模国芯`, `#多模态模型`, `#半导体设备`

---

<a id="item-chip-news-11"></a>
### [Nvidia CEO Jensen Huang faces congressional grilling over China security](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fnvidia-ceo-jensen-huang-faces-congressional-grilling-over-china-security%2far-AA2iBqsS&amp;c=12706493378428524419&amp;mkt=en-us) ⭐️ 4.0/10

据报道，英伟达 CEO 黄仁勋因一项未经证实的涉华间谍指控在国会面临国家安全质询，但内容未提供实质性政策或产业细节。

rss · Bing News - NVIDIA and China · 12月4日 11:39

**标签**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#国家安全审查`

---

<a id="item-chip-news-12"></a>
### [Pressure mounts on Lutnick ahead of US hearing on Nvidia, China chips](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fpressure-mounts-on-lutnick-ahead-of-us-hearing-on-nvidia-china-chips%2far-AA2iSAhv&amp;c=17344551435388942828&amp;mkt=en-us) ⭐️ 4.0/10

A short Reuters preview says US Commerce Secretary Howard Lutnick will face lawmakers on December 17 over his relationship with Nvidia and China chip issues, without additional concrete details in the excerpt.

rss · Bing News - NVIDIA and China · 12月4日 12:25

**标签**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-13"></a>
### [报道称中国疑似入侵 FBI 系统，专家用英伟达芯片驱动 AI 黑客工具](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45951741119501db9e7cd004c9&amp;url=https%3a%2f%2fwww.msn.com%2fen-nz%2fnews%2fother%2fchina-likely-breached-fbi-as-expert-fuels-hacking-tool-with-nvidia-chips-reports%2far-AA2iTQGY&amp;c=6110413525561799562&amp;mkt=en-us) ⭐️ 4.0/10

必应新闻聚合的一条简短报道称，美国官员表示中国很可能入侵了联邦调查局（FBI）和中央情报局（CIA）的系统，并称此事发生在一位网络安全专家成功用同一品牌芯片驱动疑似人工智能黑客工具的数周之后。该报道只以“有报道称”“美国官员说”等模糊表述作为来源，未给出芯片型号、数量、攻击时间或任何政策条款，也没有说明所涉英伟达芯片的出口合规状态。相关入侵指控与芯片用途均属未经证实的说法。

rss · Bing News - China chip policy · 12月4日 16:03

**「背景」** 该报道把两件事并列陈述：一是美国官员所称的中国对 FBI 和 CIA 系统的疑似入侵，二是某网络安全专家据称使用与前者“同一品牌”的芯片驱动一个疑似 AI 黑客工具。报道没有说明这属于哪一代产品、受哪项出口管制规则约束，也没有交代该专家获取芯片的渠道，因此无法判断其与现行对华 AI 芯片出口限制之间是否存在直接关联。

**「影响」** 由于报道未指明芯片型号、算力或带宽参数、采购数量与时间，目前无法据此评估其对英伟达对华出货、许可审批或中国本土算力供应链的具体影响；在获得可核实的型号与合规信息之前，这一说法不宜被视为出口管制执行层面出现新变化的证据。

**标签**: `#英伟达`, `#AI 算力`, `#对华出口管制`, `#网络安全`

---

<a id="item-chip-news-14"></a>
### [MiniMax M4 传部署升腾 950DT，芯片股走强](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fwww.sohu.com%2fa%2f1110182740_223785&amp;c=2273870317034382389&amp;mkt=en-us) ⭐️ 4.0/10

搜狐一篇行情稿的标题称，MiniMax M4 已部署在升腾 950DT 上，但正文没有给出部署规模、时间、性能参数或信息来源，无法核实这一说法。可核实的内容是股价与指数表现：12 月 4 日 A 股高开，截至 9:54，中证芯片产业指数涨近 3%，兆易创新涨近 7%，佰维存储涨近 5%，澜起科技涨超 4%，中微公司涨近 4%。文章把这轮上涨放在隔夜费城半导体指数涨近 4%、存储芯片股大涨的背景下叙述，闪迪涨超 12%，美光涨近 6%。因此标题所说的国产 AI 芯片部署突破目前只是未经证实的标题表述，而 ETF 与个股涨幅是当日盘中数据。

rss · Bing News - China domestic chips · 12月4日 02:17

**「背景」** MiniMax 于 2026 年 12 月 3 日发布 M4，官方博客称其为原生多模态模型，总参数 2.74 万亿、每 token 激活 660 亿参数、上下文窗口达 100 万 token，并给出 M4 在华为升腾 950DT 与 NVIDIA GB300 上的吞吐对比；《环球时报》亦报道该模型已适配升腾 950DT 及阿里平头哥镇武 M890 等国产芯片用于推理。此前国产模型与国产算力对接已有先例：DeepSeek 开源了在升腾平台上的生产级推理代码 DeepInfer，华为升腾超节点（如单台 8 卡的 Atlas 850E、可扩展至更大规模的 Atlas 950）则为升腾 950DT 提供互联与部署基础。

**「国产推理部署的另一面：降低对单一芯片生态依赖」** 据《科创板日报》报道，MiniMax M4 在华为升腾 950DT 与阿里平头哥真武 M890 两类国产超节点上完成推理部署与优化；公司方面称通过模型与系统的协同设计压榨不同芯片算力，以降低对单一芯片生态的依赖。这意味着国产 AI 芯片首次被列为该级别原生多模态旗舰模型的部署载体之一，对国内算力采购方而言多了一条不依赖单一境外生态的推理路径。但需注意：现有报道只说明“已部署”，未给出吞吐、时延、集群规模或可用上线时间，实际承载能力仍待验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.minimax.io/blog/m4">MiniMax M 4 : The Intelligence Frontier Under Compute Constraints...</a></li>
<li><a href="https://www.techjuice.pk/minimax-m4-huawei-ascend-950dt-largest-chinese-ai-model/">MiniMax Launches M 4 , Largest Chinese AI Model on Huawei Chips</a></li>
<li><a href="https://www.globaltimes.cn/page/202612/1375619.shtml">MiniMax unveils AI model for Chinese chips as... - Global Times</a></li>
<li><a href="https://www.cls.cn/detail/2552266">国模+国芯再突破：DeepSeek 升 腾 推理开源 国产算力生态进展几何</a></li>
<li><a href="https://www.tfcaijing.com/article/page/6b6668507a384b78442f66306e47536369727a454d413d3d">比英伟达 规 模还大？ 砍掉边缘业务的 华 为 云，把最硬的底牌压在了贵州</a></li>
<li><a href="http://sh.people.com.cn/n2/2026/1204/c134768-41770350.html">国 产 大模型再迎新进展 MiniMax M 4 发布</a></li>
<li><a href="https://www.cls.cn/detail/2552654">MiniMax 发布3T级开源旗舰 M 4 已在 国 产 芯 片 超节点上推理 部 署</a></li>

</ul>
</details>

**标签**: `#国产芯片`, `#AI 算力`, `#升腾`, `#芯片ETF`, `#股价行情`

---

<a id="item-chip-news-15"></a>
### [默克称 AI 芯片与先进封装推动其材料战略调整](https://www.eetimes.com/advanced-packaging-and-ai-chips-drive-materials-innovation/) ⭐️ 4.0/10

默克（Merck KGaA，德国达姆施塔特）在 EE Times 刊出的赞助性摘要中表示，AI 芯片需求、先进封装以及更快的材料开发正在重塑其半导体技术战略。该摘要未给出任何产品名称、制程节点、具体材料品类、产能或投资数字，也未说明相关材料是否已量产或交付客户。因此该内容只能视为供应商对自身战略方向的表述，而非可验证的产品发布或产能进展。

rss · EE Times · 12月4日 08:52

**「背景」** 随着 AI 加速器性能提升越来越依赖先进封装，光刻胶、沉积前驱体、化学机械抛光液以及封装基板材料等环节成为材料供应商的竞争重点；默克此次的表态是把这一趋势与其材料开发节奏直接关联起来，但并未说明相较此前有何具体调整。

**「影响」** 由于摘要未披露具体材料、产能或客户导入时间表，目前无法判断其对 AI 芯片封装材料供应格局的实际影响。对关注中国封装材料国产替代的读者而言，这条信息仅表明海外材料供应商正把研发资源向先进封装倾斜，实际供货与验证进展仍待其后续公布。

**标签**: `#先进封装`, `#AI 算力`, `#半导体材料`, `#供应商战略`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美国签署法案放宽电力设施建设审批](https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-trump-signs-bipartisan-american-affordability-and-jobs-act-into-law/) ⭐️ 8.0/10

美国总统特朗普签署《两党减负与就业法案》，放宽发电站、输电网和管道等基础设施的建设与维护监管，缩短环境审查和许可时间，并原则上禁止后续政府干预已获批项目；法案还要求数据中心运营商承担全部输电费用。特朗普称此举将使美国赶上中国。

telegram · zaihuapd · 12月4日 01:20

**「背景」** 美国发电站、输电网和管道项目通常须经过联邦环境审查与多部门许可，审批周期可达数年；据《纽约时报》报道，该法案被称为“一代人以来对环境法的最大改写”，旨在加快管道、输电线路和矿山的审批。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/01/climate/house-pass-baaja-permitting-energy.html">House Passes BAAJA Permitting Bill, Sending to Trump to Sign</a></li>
<li><a href="https://www.straitstimes.com/asia/in-the-ai-race-with-the-us-this-is-the-one-advantage-china-has">China ’s electricity advantage in the AI race | The Straits Times</a></li>

</ul>
</details>

**标签**: `#energy policy`, `#infrastructure permitting`, `#deregulation`, `#data centers`, `#US economy`

---

<a id="item-finance-news-2"></a>
### [OpenAI 第四季度营收增长落后内部目标](https://www.wsj.com/tech/ai/anthropic-ipo-openai-funding-a98add56) ⭐️ 8.0/10

据《华尔街日报》援引知情人士报道，OpenAI 2026 年第四季度营收增长慢于内部目标；按一种口径计算，其 11 月底年化营收约 500 亿美元，与 9 月底基本持平。消息人士称新模型 GPT-6.2 市场反响平淡是主要原因，OpenAI 发言人则表示公司刚开始发掘人工智能的经济潜力，广告业务正快速扩张。

telegram · zaihuapd · 12月4日 03:54

**「背景」** 《华尔街日报》援引知情人士称，OpenAI 截至 11 月底的年化营收约 500 亿美元，较公司内部第四季度目标低近 20%；同期其到本十年末的算力支出承诺约为 7500 亿美元，相当于当前年化营收的 15 倍。OpenAI 今年以人工智能安全顾虑为由决定不进行首次公开募股。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html">OpenAI trails Q4 revenue target, WSJ reports</a></li>
<li><a href="https://www.zerohedge.com/markets/bad-worse-openai-stuck-50-billion-20-below-its-own-q4-target-gpt-62-disappoints-and-token">&quot;From Bad To Worse&quot;: OpenAI Stuck At $ 50 Billion , 20... | ZeroHedge</a></li>
<li><a href="https://www.theguardian.com/technology/2026/dec/04/openai-missing-revenue-targets-tech-sell-off">Fears over OpenAI missing revenue targets prompt... | The Guardian</a></li>

</ul>
</details>

**标签**: `#OpenAI`, `#AI industry`, `#revenue`, `#WSJ report`, `#company results`

---

<a id="item-finance-news-3"></a>
### [金山软件：雷军与求伯君终止投票同意协议](https://weibo.com/1642634100/RuoE7xDON) ⭐️ 7.0/10

金山软件公告称，雷军与求伯君于 2026 年 12 月 4 日协商终止投票同意协议，求伯君所持约 9000 万股（约占总股本 6.55%）不再计入雷军权益；终止后雷军通过多家主体合计持股约 3.2178 亿股，占总股本约 23.41%，其中小米集团附属公司持有约 1.4696 亿股（约 10.69%）。

telegram · zaihuapd · 12月4日 10:03

**「背景」** 雷军与求伯君早年曾通过投票权委托安排，将求伯君所持股份的投票权归于雷军，使后者成为金山软件拥有较大投票权的股东。此次双方协商终止该协议，意味着这部分约 6.55%股份不再计入雷军名下。

**「影响」** 投票协议终止不改变求伯君仍持有该 9000 万股的事实，也不改变公司控制权；董事会表示不会对集团经营造成重大不利影响。对投资者而言，此后计算雷军的投票权时不再并入求伯君所持约 6.55%的股份，评估公司治理时不能沿用旧的合并口径。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.mydrivers.com/1/198/198579.htm">求 伯 君 宣布 投 票 权转交 雷 军 3年不卖股 票 --快科技--科技改变未来</a></li>
<li>Kingsoft Terminates Voting Consent Arrangement Between Lei and Kau - TipRanks.com</li>

</ul>
</details>

**标签**: `#Kingsoft`, `#corporate governance`, `#shareholder structure`, `#Lei Jun`, `#Xiaomi`

---