---
layout: default
title: "Horizon Summary: 2026-12-05 (EN)"
date: 2026-12-05
lang: en
---

> From 61 items, 34 important content pieces were selected

---

**Technology News**
1. [SGLang v1.0.0 ships unified router and experimental Rust server](#item-tech-news-1) ⭐️ 8.0/10
2. [Did an AI rediscover an elliptic-curve attack the NSA knew since 2015?](#item-tech-news-2) ⭐️ 8.0/10
3. [Essay on generative AI&\#x27;s &\#x27;intellectual debt&\#x27; sparks debate](#item-tech-news-3) ⭐️ 8.0/10
4. [US banks allegedly send hashed SSNs to Reddit and X ad trackers](#item-tech-news-4) ⭐️ 8.0/10
5. [Weavon claims 99.93% Pandoc compatibility in a 9.3 MB Rust binary](#item-tech-news-5) ⭐️ 8.0/10
6. [Qwen Team Open-Sources Qwen4-35B-A3B Multimodal MoE Model](#item-tech-news-6) ⭐️ 8.0/10
7. [Chrome to stop trusting ECDSA P-256 CA certificates from March 2027](#item-tech-news-7) ⭐️ 8.0/10
8. [Wax proposes a readable high-level syntax for WebAssembly text](#item-tech-news-8) ⭐️ 7.0/10
9. [I pen plotted secp256k1 \(Bitcoin&\#x27;s elliptic curve\)](#item-tech-news-9) ⭐️ 7.0/10
10. [Hobby OS Built on the Actor Model Instead of Threads](#item-tech-news-10) ⭐️ 7.0/10
11. [HN Jobs Trends visualizes hiring-thread activity](#item-tech-news-11) ⭐️ 7.0/10
12. [How I almost found the eMudhra d=4 Private Key](#item-tech-news-12) ⭐️ 7.0/10
13. [Amazon Trainium3 shows higher performance per dollar than GB300 in SemiAnalysis tests](#item-tech-news-13) ⭐️ 7.0/10
14. [Anthropic Opens Public Beta of Terraform Provider for Claude](#item-tech-news-14) ⭐️ 7.0/10
15. [Google pushes Gemini 4 Neon to Search AI Mode subscribers](#item-tech-news-15) ⭐️ 7.0/10
16. [Bill Gates warns of &\#x27;unprecedented&\#x27; power of Anthropic, OpenAI and Musk&\#x27;s AI company](#item-tech-news-16) ⭐️ 7.0/10

**Global Chips**
1. [SemiAnalysis: over 1.5 GW of restricted Nvidia chips reached China](#item-chip-news-1) ⭐️ 8.0/10
2. [US senators press Nvidia&\#x27;s Jensen Huang on chip diversion and China business](#item-chip-news-2) ⭐️ 7.0/10
3. [Senate Chip Probe Widens With Nvidia Records Order](#item-chip-news-3) ⭐️ 7.0/10
4. [Tencent, Alibaba, ByteDance Shift 2027 Compute Budgets Toward Domestic Chips](#item-chip-news-4) ⭐️ 7.0/10
5. [Domestic edge AI chip powers Insta360 flagship AcePro3 camera](#item-chip-news-5) ⭐️ 7.0/10
6. [China Telecom releases Xing4.1-Preview trained on domestic chips](#item-chip-news-6) ⭐️ 7.0/10
7. [Nvidia&\#x27;s Huang Told Lawmakers &\#x27;I Don&\#x27;t Know&\#x27; 260 Times on Megaspeed](#item-chip-news-7) ⭐️ 6.0/10
8. [SMIC reports about 1.12 million 8-inch-equivalent monthly capacity at end-Q3 2026](#item-chip-news-8) ⭐️ 6.0/10
9. [MiniMax 新模型宣称适配国产芯片，A 股芯片板块走高](#item-chip-news-9) ⭐️ 5.0/10
10. [MiniMax M4深化国产芯片适配，国产算力潜在需求进一步打开](#item-chip-news-10) ⭐️ 5.0/10
11. [Nvidia CEO Jensen Huang faces congressional grilling over China security](#item-chip-news-11) ⭐️ 4.0/10
12. [Pressure mounts on Lutnick ahead of US hearing on Nvidia, China chips](#item-chip-news-12) ⭐️ 4.0/10
13. [Unverified report alleges China breach of FBI systems, Nvidia chips in AI hacking tool](#item-chip-news-13) ⭐️ 4.0/10
14. [Chip ETF Jumps as Headline Touts MiniMax M4 on Ascend 950DT](#item-chip-news-14) ⭐️ 4.0/10
15. [Merck KGaA cites AI chips and advanced packaging in materials strategy](#item-chip-news-15) ⭐️ 4.0/10

**Financial News**
1. [特朗普签署法案放宽电力设施监管，数据中心须承担全部输电费用](#item-finance-news-1) ⭐️ 8.0/10
2. [OpenAI Q4 revenue growth reportedly misses internal targets](#item-finance-news-2) ⭐️ 8.0/10
3. [Kingsoft: Lei Jun and Qiu Bojun end voting agreement](#item-finance-news-3) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [SGLang v1.0.0 ships unified router and experimental Rust server](https://github.com/sgl-project/sglang/releases/tag/v1.0.0) ⭐️ 8.0/10

SGLang released v1.0.0, consolidating the 0.5 series and starting the 1.x line with stricter upgrade behavior, a new unified router, and an experimental Rust serving frontend. sgl-router 0.1.0 replaces sgl-model-gateway and is published on PyPI as \`sgl-router\` and on Docker Hub as \`lmsysorg/sgl-router:v0.1.0\`; deprecated 0.5 flags and environment variables are removed, and admin routes now require \`--admin-api-key\` rather than \`--api-key\` alone. The experimental Rust frontend server \(\`sglang-server\`\) covers nearly all of the Python server&\#x27;s HTTP API but is off by default, enabled with \`SGLANG\_RUST\_SERVER=1\`. The release also reports serving gains including up to 59% more throughput per GPU for DeepSeek-V4.1-Flash PD on GB300 and up to 49% faster first tokens with long shared prefixes; these are vendor release-note figures, not independently reproduced measurements.

github · Fridge003 · Dec 4, 22:25

**「Background」** SGLang is an open-source inference framework for serving large language, vision-language, and diffusion models, optimized for agentic workloads and large-scale serving. Version 1.0 begins the project&\#x27;s 1.x line after the 0.5 series, consolidating that work and introducing clearer compatibility and upgrade rules; the release notes state that upgrading from 0.5 may require changes to launch commands.

**「Impact」** Operators upgrading from 0.5 should expect launch commands to break: settings that 0.5 adjusted or ignored with a warning now stop startup or return a 4xx in the cases fixed by this release, and administrative route calls that relied on \`--api-key\` alone need \`--admin-api-key\` configured. Deployments using the legacy sgl-model-gateway must migrate to sgl-router, and setups that depended on \`flash-attn-4\` being installed by default must add it explicitly.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/SGLang">SGLang - Wikipedia</a></li>
<li><a href="https://github.com/sgl-project/sglang">GitHub - sgl-project/ sglang : SGLang is a high-performance serving...</a></li>

</ul>
</details>

**Tags**: `#LLM serving`, `#open source`, `#release`, `#inference infrastructure`, `#Rust`

---

<a id="item-tech-news-2"></a>
### [Did an AI rediscover an elliptic-curve attack the NSA knew since 2015?](https://an.dywa.ng/ecc.html) ⭐️ 8.0/10

A blog post at an.dywa.ng examines whether an AI system independently rediscovered an elliptic-curve cryptographic attack that the NSA may have known about since 2015. The post cites expert commentary, including Alfred Menezes, and references published work by Daniel J. Bernstein and Tanja Lange, though the underlying page details were not available in the supplied material. The core claim remains unconfirmed: the item presents a contested premise about AI-derived cryptanalysis and its relation to prior government knowledge rather than an independently verified result.

hackernews · cbeuw · Dec 4, 16:00 · [Discussion](https://news.ycombinator.com/item?id=50762585)

**「Background」** Elliptic-curve cryptography underpins many widely deployed protocols by relying on the presumed hardness of computing discrete logarithms on standardized curves. The NSA&\#x27;s interest in this area matters because the agency issues algorithm guidance for US national security systems. Commenters cite Alfred Menezes&\#x27;s suggestion that an attack costing roughly \(2^N\)^\(1/3\) could make 256-bit curves breakable by well-resourced states while leaving 384-bit curves comparatively safe, and they note that Bernstein and Lange had published related work. The AI rediscovery claim itself remains unverified in the supplied material, so the discussion is best read as a plausibility debate rather than confirmation.

**「Security Planning Implications」** If Menezes&\#x27;s supposition is correct—that the NSA has an algorithm breaking elliptic curves with effort proportional to \(2^N\)^\(1/3\)—then 256-bit curves could be within reach of wealthy nations while 384-bit curves would remain safe. Developers and organizations choosing curve sizes should therefore weigh the source&\#x27;s uncertainty and the linked expert commentary rather than treating the AI-rediscovery premise as established; no independently measured break of a deployed curve is presented in the supplied material.

**「Community discussion」** Commenters questioned the premise&\#x27;s plausibility, with one arguing that the NSA&\#x27;s &quot;secret&quot; and &quot;top secret&quot; curve recommendations look like ordinary one-step-up choices from industry standards such as AES-128 and P256 rather than evidence of a hidden break. Another relayed Menezes&\#x27;s supposition that the NSA might possess an algorithm breaking elliptic curves with effort proportional to \(2^N\)^\(1/3\), which would leave 256-bit curves breakable by wealthy countries but 384-bit curves safe, and noted that Bernstein and Lange had already published such an algorithm. A separate commenter challenged the blog&\#x27;s claim that, as of November 2026, an LLM can produce all mathematics results humans have ever discovered, asking whether such gains would depend on public literature or Lean self-play.

**Tags**: `#cryptography`, `#elliptic curves`, `#AI research`, `#NSA`, `#security`

---

<a id="item-tech-news-3"></a>
### [Essay on generative AI&\#x27;s &\#x27;intellectual debt&\#x27; sparks debate](https://www.noemamag.com/intellectual-debt-after-generative-ai/) ⭐️ 8.0/10

A Noema essay argues that relying on generative AI accumulates &quot;intellectual debt&quot; — a deferred future burden of understanding, maintenance, and repair incurred when users accept AI output they cannot fully explain. The piece is philosophical rather than a technical study and offers no measured estimate of that debt. On Hacker News, commenters largely accepted the framing while debating whether humans or AI agents would ultimately repay it.

hackernews · theanonymousone · Dec 4, 07:24 · [Discussion](https://news.ycombinator.com/item?id=50757517)

**「Why this debate is happening now」** The essay borrows the software-engineering idea of technical debt — the future cost of shortcuts taken today — and extends it to knowledge itself: code and designs produced with LLM assistance may ship successfully while the reasoning behind them remains unexamined. Generative AI tools now routinely produce working software and drafts, making it easier to defer the effort of understanding how and why something works.

**「Who pays the maintenance bill」** The practical consequence is a maintenance question: teams that ship LLM-assisted code without preserving the reasoning behind it will need that understanding later, during debugging, modification, or handoff. Commenter randcraw raised the possibility that AI agents, not humans, may absorb that work if software maintenance and evolution become agent-coordinated — an outcome the essay does not settle.

**「Expertise and taste loss」** Commenters offered competing personal accounts. pton\_xd said their design taste is &quot;rapidly disintegrating&quot; as they iterate on LLM output instead of refining their own vision, while yodsanklai disagreed, reporting a different experience of no longer writing code. randcraw called the piece the most insightful AI philosophy article in years but questioned whether the debt must be repaid by humans at all.

**Tags**: `#generative-ai`, `#intellectual-debt`, `#ai-and-society`, `#human-expertise`, `#software-maintenance`

---

<a id="item-tech-news-4"></a>
### [US banks allegedly send hashed SSNs to Reddit and X ad trackers](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) ⭐️ 8.0/10

A Melurna research report alleges that several US banks transmit Social Security numbers to advertising platforms Reddit and X through tracking systems, and that the data is sent before a user submits an online form. The SSNs are reportedly hashed rather than sent in plaintext, but the report cites an FTC post noting that the roughly one-billion-value SSN space is small enough to reverse with a precomputed lookup table. The report&\#x27;s specifics remain allegations, and the available material does not establish whether the hashes use a random salt or exactly which banks are involved.

hackernews · DeepLogin · Dec 4, 12:37 · [Discussion](https://news.ycombinator.com/item?id=50759957)

**「Why hashed SSNs are not anonymous」** The report&\#x27;s claim rests on hashing as an anonymization measure, but the SSN space is small — roughly one billion possible nine-digit numbers. A precomputed lookup table covering every SSN hash can therefore be built in minutes on a modern CPU, letting anyone holding a submitted hash map it back to a real SSN unless a salt is used. Commenters noted the article gave no indication that salting was in place.

**「Impact」** If the hashes are unsalted, anyone holding the advertising headers could recover real SSNs cheaply: a commenter estimates generating SHA-256 hashes for every possible SSN takes about two minutes on a modern CPU. Bank customers and web engineers should treat client-side tracking on financial forms as a data-leakage risk that persists even when values are hashed before submission.

**「Community discussion」** Commenters focused on the practical reversibility of the hashes, with one noting that hashing all possible SSNs is trivial on modern hardware and another questioning whether a random salt is used. Others asked why banks would share the data with Reddit or X at all, and one commenter named CIT Bank and Northwest Bank as apparent participants while asking whether the report withholds the full list of banks.

**Tags**: `#privacy`, `#web tracking`, `#security`, `#data leakage`, `#financial services`

---

<a id="item-tech-news-5"></a>
### [Weavon claims 99.93% Pandoc compatibility in a 9.3 MB Rust binary](https://github.com/weavon/weavon) ⭐️ 8.0/10

Weavon is a self-submitted, safe-Rust reimplementation of Pandoc 3.13 published at version 0.2.0, shipping as a 9.3 MB stripped macOS ARM64 binary that the author says has no runtime dependencies beyond libSystem. The author reports support for all 52 Pandoc 3.13 input formats and 77 output formats, plus Lua 5.4.8, LPeg, citeproc, and 194 syntax-highlighting languages, and says it matches 65,891 of 65,937 Pandoc baseline test units \(99.93%\), with the 46 remaining differences described as intentional. On 1 MB Apple Silicon benchmarks the author claims 15.3x to 49.7x faster runs than Pandoc 3.13 and 5.6x to 19.2x lower peak memory, while v0.2.0 adds an embedded pure-Rust PDF engine with Unicode font subsetting, TeX math, SVG rendering, and PDF/A and PDF/UA tagging intended to remove the TeX Live requirement; these figures and compatibility claims are the author&\#x27;s own and have not been independently verified.

hackernews · deyvium · Dec 4, 16:03 · [Discussion](https://news.ycombinator.com/item?id=50762625)

**「Context: Pandoc and GPL」** Pandoc, the Haskell document converter Weavon reimplements, is distributed under the GNU GPLv3, so a clean-room rewrite that drops the license changes the terms under which equivalent functionality is available. The project targets Pandoc 3.13 specifically, and its compatibility claim rests on that version&\#x27;s format set and baseline test suite. Weavon also removes the usual TeX Live dependency by embedding a Rust PDF engine.

**「What changes for Pandoc users」** Users evaluating Weavon can test it without abandoning their existing workflow through the browser playground or the install script, but the compatibility and speed claims rest on the author&\#x27;s own 65,937-unit baseline and 1 MB benchmarks on Apple Silicon, not independent testing. Teams should therefore validate their specific format pairs and filter scripts before adopting it at version 0.2.0. The TeX-free embedded PDF engine targets the heaviest dependency in typical Pandoc PDF pipelines, but it helps only if its output quality, including the Knuth-Plass paragraph-layout question raised in the comments, meets the documents those teams actually produce.

**「Community discussion」** Commenters raised licensing ethics, with riedel calling clean-room rewrites of GPL software ethically borderline and questioning why Weavon drops the GPL, while zmmmmm framed the project as a challenge to the GPL model. hmokiguess said they would likely stick with Pandoc to support its maintainer&\#x27;s Haskell work, and tmoertel asked whether Weavon&\#x27;s direct PDF output uses Knuth-Plass paragraph layout as TeX does; the source does not record an answer.

<details><summary>References</summary>
<ul>
<li>The GNU General Public License v3.0 - GNU Project - Free Software Foundation</li>
<li>Pandoc license question : r/learnprogramming - Reddit</li>

</ul>
</details>

**Tags**: `#Rust`, `#Pandoc`, `#document-conversion`, `#PDF-generation`, `#open-source`

---

<a id="item-tech-news-6"></a>
### [Qwen Team Open-Sources Qwen4-35B-A3B Multimodal MoE Model](https://mp.weixin.qq.com/s/Mbuj_B5_cB-M-ZEtW_3_Ug) ⭐️ 8.0/10

On December 4, the Qwen team released the weights of Qwen4-35B-A3B on ModelScope and Hugging Face under the Apache 2.0 license, allowing free download, deployment, and commercial use. The model is natively multimodal, uses a mixture-of-experts architecture, supports a million-token context, and activates 3 billion parameters per inference. The team says a quantized version can run on a single GPU; the post provides no benchmarks or architecture specifics beyond those figures.

telegram · zaihuapd · Dec 4, 02:50

**「Background」** Qwen4-35B-A3B belongs to the Qwen4 family, which Qwen describes as sharing the architecture and training techniques of Qwen4-Max, a 2.4-trillion-parameter ultra-sparse flagship with native vision and a one-million-token context window. Qwen&\#x27;s GitHub page says the Qwen4 architecture combines linear attention with sparse attention for efficient inference and builds on Qwen3.8-Flash-Next. The new 35B-A3B release applies that Mixture-of-Experts approach at a much smaller scale, with 30 billion total parameters and 3 billion active per inference.

**「Impact」** Because the release is licensed under Apache 2.0 and the team states a quantized build fits on one GPU, developers can evaluate and commercially deploy a long-context multimodal model without a multi-GPU cluster. The absence of published benchmarks means teams will need to run their own quality checks before relying on it in production.

<details><summary>References</summary>
<ul>
<li><a href="https://qwen.ai/blog?id=qwen4-max">Qwen4 -Max: Your New Teammate Has Arrived</a></li>
<li><a href="https://github.com/QwenLM/qwen4">GitHub - QwenLM/ Qwen4 : Qwen4 is the foundation model developed by...</a></li>

</ul>
</details>

**Tags**: `#multimodal models`, `#open source`, `#mixture-of-experts`, `#LLM release`, `#long context`

---

<a id="item-tech-news-7"></a>
### [Chrome to stop trusting ECDSA P-256 CA certificates from March 2027](https://blog.google/security/keeping-https-connections-safe-in-chrome/) ⭐️ 8.0/10

Chrome&\#x27;s security team announced on December 3 that Chrome will stop trusting certificate authorities using ECDSA P-256 keys starting March 15, 2027. Sites whose certificate chains are rooted in such CAs must obtain new certificates or face a full-screen warning page. On the same day, Mozilla said that, citing NSA advice to migrate immediately to post-quantum cryptography, Firefox will adjust its key-share configuration to prefer P-384 over P-256 when a hybrid post-quantum scheme is unavailable.

telegram · zaihuapd · Dec 4, 06:27

**「Why P-256 trust is being revisited」** ECDSA P-256 is a widely deployed elliptic-curve algorithm used both for TLS key exchange and for CA signing keys, so a browser decision to drop trust in P-256 CA certificates affects any site whose chain terminates at such a CA. External reporting around the announcements links the timing to the NSA&\#x27;s December 2 advisory urging a rapid move to post-quantum cryptography, with P-384 or stronger named as the classical fallback; Mozilla&\#x27;s corresponding guidance recommends P-384 for key exchange where the hybrid X25519MLKEM768 cannot be deployed. Separately reported claims that P-256 has been broken remain unconfirmed and are attributed to a security expert&\#x27;s unnamed source, not to Google or Mozilla.

**「Impact」** Operators with certificate chains anchored in ECDSA P-256 CAs need to plan reissuance before March 15, 2027, rather than waiting for the deadline, because affected sites will show a full-screen warning to Chrome users after that date. Firefox&\#x27;s stated preference for P-384 when hybrid post-quantum key exchange is unavailable may also change which groups are selected for some TLS connections.

<details><summary>References</summary>
<ul>
<li>Accelerating Mozilla&#x27;s post-quantum cryptography transition</li>
<li>No Fire Yet (as of This Writing), but Plenty of Smoke Around NIST&#x27;s P-256 Elliptic Curve</li>
<li>Schneier says a source told him P-256 web encryption was &#x27;broken&#x27; | MLQ.ai</li>

</ul>
</details>

**Tags**: `#TLS certificates`, `#post-quantum cryptography`, `#Chrome security policy`, `#browser trust stores`, `#certificate migration`

---

<a id="item-tech-news-8"></a>
### [Wax proposes a readable high-level syntax for WebAssembly text](https://tarides.com/blog/2026-11-26-wax/) ⭐️ 7.0/10

Tarides has published a blog post introducing Wax, a high-level readable syntax for WebAssembly text \(WAT\) aimed at making wasm easier to author and, notably, to reverse-transpile from WAT back into higher-level languages. The post describes Wax&\#x27;s SSA-style design and argues that compilers usually flow one way, while the reverse arrow is the more unusual engineering. Companion community discussion compares the readable SSA approach to GCC&\#x27;s GIMPLE, which was designed to resemble a subset of C, versus LLVM IR&\#x27;s more distinctive syntax.

hackernews · theanonymousone · Dec 4, 15:12 · [Discussion](https://news.ycombinator.com/item?id=50761885)

**「Background」** WebAssembly&\#x27;s text format, WAT, uses an S-expression syntax whose tree is fairly flat — mostly lists of instructions rather than a deep abstract syntax tree. That structure suits parsers, but WAT was designed primarily as an intermediate representation, not as a language meant for human authorship.

**「Community discussion」** Commenters compared Wax&\#x27;s readable SSA style to GCC&\#x27;s GIMPLE, with pcwalton noting that GIMPLE was deliberately designed to look like a subset of C and arguing WebAssembly can get even closer to a high-level language because it has high-level control flow. gavinray argued that WAT is an IR representation rather than something meant for human authorship, and that the genuinely useful part of Wax is going backwards from WAT to a high-level language; pyrolistical asked whether Wax could transpile back to Zig.

<details><summary>References</summary>
<ul>
<li><a href="https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Understanding_the_text_format">Understanding WebAssembly text format - WebAssembly | MDN</a></li>

</ul>
</details>

**Tags**: `#WebAssembly`, `#WAT`, `#compiler-tooling`, `#programming-languages`, `#IR-syntax`

---

<a id="item-tech-news-9"></a>
### [I pen plotted secp256k1 \(Bitcoin&\#x27;s elliptic curve\)](https://harmonique.one/posts/i-pen-plotted-secp256k1-bitcoin-s-elliptic-curve) ⭐️ 7.0/10

The author describes pen-plotting Bitcoin&\#x27;s secp256k1 elliptic curve, blending cryptographic mathematics with generative art, with Hacker News commenters providing technical context and correcting misconceptions about curve backdoors.

hackernews · futurecat · Dec 4, 16:47 · [Discussion](https://news.ycombinator.com/item?id=50763308)

**Tags**: `#cryptography`, `#secp256k1`, `#bitcoin`, `#generative-art`, `#technical-deep-dive`

---

<a id="item-tech-news-10"></a>
### [Hobby OS Built on the Actor Model Instead of Threads](https://www.timdbg.com/posts/dbgos-actor-model/) ⭐️ 7.0/10

A technical blog post describes a hobby operating system \(DBG OS\) whose concurrency model is built entirely on the Actor Model rather than threads, with no thread abstraction in the OS. The post argues that message-passing actors avoid the blocking and shared-memory problems that thread-based designs introduce. The item has no independent source content available here, so implementation specifics, message semantics, and performance remain as presented by the author rather than independently measured.

hackernews · ingve · Dec 4, 09:34 · [Discussion](https://news.ycombinator.com/item?id=50758542)

**「Why actors instead of threads」** The Actor Model was introduced by Carl Hewitt in the 1970s as a concurrency model in which computation is organized around independent actors that communicate solely by asynchronous message passing, without shared memory or locks. It later underpinned Erlang&\#x27;s process model and other message-passing systems. The post applies this model at the operating-system level, making actors rather than threads the fundamental unit of execution; commenters also trace queue-based, DAG-style data flow to 1970s COBOL programs.

**「Impact」** For developers interested in OS design, the post offers a concrete example of replacing threads with actor-style message passing, but the community debate suggests the tradeoff is not free: one-way message sends are non-blocking yet weak, while layering RPC on top reintroduces blocking and failure-handling complexity. Readers evaluating the approach should look at how the OS handles request/response and backpressure, not just the non-blocking claim.

**「Community Discussion」** Commenters supplied historical context, noting that 1970s COBOL programs using standard queues already formed DAG-style actor-like data flows scaled by queue backpressure. Others were skeptical of the non-blocking claims, arguing that classic actor systems support only weak one-way sends and that adding RPC on top reintroduces blocking tradeoffs, while one commenter suggested linear-type message passing to transfer ownership without copying.

**Tags**: `#actor model`, `#operating systems`, `#concurrency`, `#os design`, `#hobby os`

---

<a id="item-tech-news-11"></a>
### [HN Jobs Trends visualizes hiring-thread activity](https://hnjobs.mathieularose.com/) ⭐️ 7.0/10

HN Jobs Trends is a data-visualization project that charts activity in Hacker News hiring threads. Commenters warn that the most recent month is undercounted: seizethecheese reports that the October figure shows 660 comments, but only 449 arrived within the first three days, and says the December threads were just 2.5 days old at the time of posting. The same commenter notes the timing pattern has shifted over time — in 2015, 81% of comments came within the first 24 hours — while ryandrake argues the Hacker News &quot;Who&\#x27;s Hiring&quot; timeline is too short to capture either the 2008–2009 cooldown or the DotCom bust and therefore misses context for mid-career workers who have never seen a bear market.

hackernews · rzk · Dec 4, 15:57 · [Discussion](https://news.ycombinator.com/item?id=50762554)

**「Background」** Hacker News hosts recurring monthly &quot;Who is Hiring?&quot;, &quot;Who wants to be hired?&quot;, and freelancer threads, which this project scrapes to chart hiring activity over time. Because threads stay open after posting and accumulate comments over several days, recency and seasonal effects can skew month-over-month comparisons; a Hacker News comment cited seasonality in which &quot;Who is Hiring&quot; comments run about 13% lower in January and 14% higher in May.

**「Reading the Latest Data Point」** Because the December threads were only about 2.5 days old at publication, readers should treat the newest month on this dashboard as an incomplete data point rather than a decline in hiring activity. One commenter&\#x27;s analysis of the October thread found that only 449 of its 660 comments arrived within the first three days, and noted that the share of comments posted in the first 24 hours has fallen since 2015, so recent months are systematically undercounted relative to older ones.

**「Community Discussion」** Commenters questioned the methodology: seizethecheese emphasized the lag in comments arriving after the first few days and said the behavior has changed since 2015, while sixhobbits suggested FRED&\#x27;s Indeed software job-postings series as an imperfect but broader indicator that tracks with their sense of tech hiring. thr0w attributed the late-2022 shift to the end of ZIRP rather than AI, and Agoreddah reported automated bots responding to a &quot;Who wants to be hired?&quot; post and continuing to fill a spam folder with job messages.

<details><summary>References</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=50762554">HN Jobs Trends | Hacker News</a></li>
<li><a href="https://www.amazon.com/shop/techdeals">Tech Deals&#x27;s Amazon Page</a></li>

</ul>
</details>

**Tags**: `#tech-industry`, `#job-market`, `#data-analysis`, `#hacker-news`, `#visualization`

---

<a id="item-tech-news-12"></a>
### [How I almost found the eMudhra d=4 Private Key](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) ⭐️ 7.0/10

A security researcher&\#x27;s write-up about nearly recovering a weak ECDSA private key with a trivially small d value, prompting substantive HN discussion on key weakness and brute-force approaches.

hackernews · hannob · Dec 4, 09:15 · [Discussion](https://news.ycombinator.com/item?id=50758376)

**Tags**: `#cryptography`, `#security`, `#ECDSA`, `#private-key`, `#vulnerability`

---

<a id="item-tech-news-13"></a>
### [Amazon Trainium3 shows higher performance per dollar than GB300 in SemiAnalysis tests](https://newsletter.semianalysis.com/p/the-everything-store-now-sells-annapurna) ⭐️ 7.0/10

SemiAnalysis reports that Amazon&\#x27;s Trainium3 custom AI chip is now listed on InferenceX and is showing superior performance per dollar versus Nvidia&\#x27;s GB300, based on the outlet&\#x27;s own micro-benchmarks. SemiAnalysis said those micro-benchmarks validate Annapurna&\#x27;s design approach of building the Trainium microarchitecture from the ground up for machine-learning workloads. The item does not disclose benchmark methodology, specific figures, or independent verification, so the performance-per-dollar claim rests on SemiAnalysis&\#x27;s testing rather than a published, reproducible comparison. Amazon CEO Andy Jassy said on the Q3 2026 earnings call that Trainium3 will be sold externally next year, moving Annapurna silicon beyond AWS-only rental.

rss · Semianalysis · Dec 4, 04:01

**「Background」** SemiAnalysis&\#x27;s earlier Trainium2 deep dive said Amazon was &quot;on a path to eventually providing a competitive custom silicon in training and inference&quot; at the chip, system, and software level, and a year later it characterized Trainium3 as the &quot;Amazon Basics TPU.&quot; The current report ties the performance-per-dollar claim to Amazon&\#x27;s December 2025 reorganization, which placed Annapurna, the in-house silicon group, under a separate organization led by Peter DeSantis that reports directly to CEO Andy Jassy rather than AWS CEO Matt Garman, giving it a distinct P&amp;L outside AWS. SemiAnalysis also cites Amazon&\#x27;s Q3 2026 earnings call, where Jassy said Trainium3 would be sold externally next year.

**「Impact」** For AWS customers and prospective chip buyers, the concrete consequence is a possible shift in how Trainium3 is acquired: Amazon plans to sell the chip externally on a merchant basis next year, per CEO Andy Jassy&\#x27;s statement on the Q3 2026 earnings call, rather than only renting it through AWS. That matters because the reported performance-per-dollar edge over GB300 is a SemiAnalysis benchmark result, not an independently verified figure, so procurement decisions should await published methodology and pricing terms.

**Tags**: `#custom silicon`, `#AI hardware`, `#Trainium3`, `#AWS`, `#benchmarking`

---

<a id="item-tech-news-14"></a>
### [Anthropic Opens Public Beta of Terraform Provider for Claude](https://x.com/ClaudeDevs/status/2128621163396088106) ⭐️ 7.0/10

Anthropic has released a public beta Terraform provider that lets developers create and manage Claude managed agents, workspaces, and members through configuration code. Configurations can be versioned alongside other infrastructure and previewed or reviewed before changes are applied, and a demo created a workspace, member, and agent with a single command. Users configure the provider as \`anthropics/anthropic\`. The release is a beta tooling product rather than a generally available service, and the source does not specify pricing, supported Terraform versions, or the full set of supported resources.

telegram · zaihuapd · Dec 4, 04:35

**「背景」** Anthropic 已有的组织级资源（例如工作区、成员和服务账号）此前主要通过 Claude 控制台或单独接口管理。此次进入公测的 Terraform provider 将这些资源连同 Claude 托管智能体一起纳入同一套基础设施即代码流程：用户把 anthropics/anthropic 设为 provider 后，就能像管理其他基础设施一样对这些对象做版本管理，并在改动生效前预览和审查。

<details><summary>References</summary>
<ul>
<li>ClaudeDevs on X: &quot;The Anthropic Terraform provider is now in public beta. Define Claude ...</li>
<li>Anthropic Provider - Terraform Registry</li>

</ul>
</details>

**Tags**: `#Terraform`, `#Anthropic`, `#Claude`, `#infrastructure-as-code`, `#AI agents`

---

<a id="item-tech-news-15"></a>
### [Google pushes Gemini 4 Neon to Search AI Mode subscribers](https://x.com/Google/status/2128672364518887798) ⭐️ 7.0/10

Google said on December 4 that it began a global rollout of a model called Gemini 4 Neon in Search&\#x27;s AI Mode for Google AI Pro and Ultra subscribers. Subscribers can select the model from a dropdown menu and use it for complex questions requiring multi-step analysis. The announcement was made through a Google post on X, and the available evidence includes no technical specifications, benchmarks, or independent confirmation of the rollout.

telegram · zaihuapd · Dec 4, 05:52

**「Background」** Google&\#x27;s AI Mode in Search already runs on a selectable lineup rather than one fixed model: 9to5Google reports that with this rollout, AI Mode still defaults to Gemini 4 Hydrogen, described as Google&\#x27;s most cost-effective model, while Neon and Carbon are both available to AI Pro and AI Ultra users. Selecting a model automatically transitions the user into AI Mode.

**「Impact」** For Google AI Pro and Ultra subscribers, model choice in AI Mode becomes an explicit setting: they must select Gemini 4 Neon from the dropdown to use it for multi-step questions, while other users and free tiers are not included in the stated rollout.

<details><summary>References</summary>
<ul>
<li><a href="https://9to5google.com/2026/12/04/gemini-4-neon-now-available-for-ai-mode-in-google-search/">Gemini 4 Neon now available for AI Mode in Google Search</a></li>

</ul>
</details>

**Tags**: `#Google`, `#Gemini`, `#AI Mode`, `#search`, `#subscription`

---

<a id="item-tech-news-16"></a>
### [Bill Gates warns of &\#x27;unprecedented&\#x27; power of Anthropic, OpenAI and Musk&\#x27;s AI company](https://www.forbes.com/sites/maryroeloffs/2026/12/03/bill-gates-warns-of-anthropic-openai-and-elon-musks-unprecedented-power/) ⭐️ 7.0/10

Bill Gates, in an interview published by The Economist on December 3, said the leaders of Anthropic, OpenAI, and Elon Musk&\#x27;s AI company hold &quot;unprecedented&quot; power and should be constrained by government. He argued that companies can no longer regulate AI on their own and urged Congress to &quot;get prepared and become more knowledgeable.&quot; Gates named cybersecurity, biosecurity, and employment as his biggest concerns, while also saying AI could help drive global child mortality toward zero.

telegram · zaihuapd · Dec 4, 12:19

**「Context」** Gates&\#x27;s remarks follow a period in which AI governance debates have centered on whether frontier labs can self-regulate. The source does not specify which of Musk&\#x27;s companies he meant; Musk&\#x27;s AI work is associated with xAI. No further background material was supplied.

**「Impact」** Gates&\#x27; call for congressional oversight adds a prominent voice to AI-governance pressure, reinforcing scrutiny of frontier labs&\#x27; concentration of power at a time when concrete regulatory mechanisms remain undefined.

**Tags**: `#AI governance`, `#AI regulation`, `#OpenAI`, `#Anthropic`, `#Bill Gates`

---

## Global Chips

<a id="item-chip-news-1"></a>
### [SemiAnalysis: over 1.5 GW of restricted Nvidia chips reached China](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45951741119501db9e7cd004c9&amp;url=https%3a%2f%2fcryptobriefing.com%2fnvidia-restricted-chips-china-semianalysis%2f&amp;c=8101778290850389554&amp;mkt=en-us) ⭐️ 8.0/10

SemiAnalysis estimates that more than 1.5 GW of export-restricted Nvidia chips have reached China, a figure reported as the US tightens rules on shipments routed through third countries. The estimate is an analyst projection rather than confirmed shipment data or customs records, and the reporting does not name the chip models involved, the period covered or the methodology behind the power figure. The item also does not specify what the tightened third-country provisions require or when they take effect, so the enforcement change remains described only in general terms.

rss · Bing News - China chip policy · Dec 4, 14:26

**「SemiAnalysis estimates in earlier US policy moves」** SemiAnalysis estimates have previously been cited in US action on Nvidia&\#x27;s China sales: Horizon&\#x27;s April 16, 2025 digest reported that the Trump administration moved to restrict Nvidia AI chip sales to China, citing SemiAnalysis estimates that DeepSeek had access to 60,000 Nvidia chips, including 20,000 restricted from China. The new figure shifts from a chip count tied to one customer to an aggregate 1.5 GW capacity estimate for restricted chips already inside China, as Washington tightens rules on third-country shipments.

**「Enforcement exposure for Nvidia」** The estimate lands alongside concrete enforcement exposure for Nvidia: Bloomberg reported on 2 December 2026 that CEO Jensen Huang acknowledged under oath that the company&\#x27;s prized AI chips had been diverted into China, and the BBC reported that US authorities have investigated Megaspeed, the largest buyer of Nvidia chips in Southeast Asia, since 2024 over suspected transshipment of advanced chips to China. If SemiAnalysis&\#x27;s figure holds, it implies restricted Nvidia compute kept reaching China through third-country routes even as Washington tightens those shipment rules, which complicates Nvidia&\#x27;s ability to claim compliance and sharpens scrutiny of its regional distributors and buyers.

<details><summary>References</summary>
<ul>
<li><a href="https://www.nytimes.com/2025/04/16/technology/nvidia-deepseek-china-ai-trump.html">US Officials Target Nvidia and DeepSeek Amid Fears of...</a></li>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-02/jensen-huang-admits-nvidia-ai-chips-were-diverted-to-china">Huang Says Nvidia Chips Diverted to China , Reversing... - Bloomberg</a></li>
<li><a href="https://www.bbc.com/news/articles/cmrrgn7k29wdo">Nvidia &#x27;s Huang says chips were smuggled to China in Senate...</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#中美芯片合作`

---

<a id="item-chip-news-2"></a>
### [US senators press Nvidia&\#x27;s Jensen Huang on chip diversion and China business](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.yahoo.com%2fnews%2fpolitics%2farticles%2fsenators-press-nvidia-ceo-where-205735015.html&amp;c=12054519559148007370&amp;mkt=en-us) ⭐️ 7.0/10

US senators from both parties questioned NVIDIA CEO Jensen Huang over possible diversion of the company&\#x27;s chips, his relationship with a technology buyer, and NVIDIA&\#x27;s business dealings with China. The supplied account does not name the senators, the committee, any hearing date, the identity of the buyer, or the specific allegations raised. No regulatory action, licence decision, shipment change or company response is reported, so the practical outcome for NVIDIA&\#x27;s China access remains unclear.

rss · Bing News - NVIDIA and China · Dec 4, 12:57

**「Background」** The report does not identify the senators, committee, hearing date, the technology buyer involved, or any specific allegation, so the scrutiny&\#x27;s precise trigger cannot be established from the supplied material. It also does not state whether the exchange took place in a formal hearing, a letter, or a private meeting.

**「Policy pressure on NVIDIA&\#x27;s China shipments」** Jensen Huang&\#x27;s sworn acknowledgment that NVIDIA AI chips were diverted into China undercuts the company&\#x27;s earlier denials and gives senators who back export controls a concrete admission to cite in any move toward tighter licensing or reporting conditions \(tool-3-2\). Because Huang has lobbied against chip export controls that several senators support, the bipartisan questioning raises practical risk of stricter licence scrutiny on NVIDIA&\#x27;s China-bound shipments \(tool-3-1\). The supplied material identifies no enacted rule, committee vote or specific licence action, so the confirmed effect so far is political pressure rather than a change in export policy.

<details><summary>References</summary>
<ul>
<li><a href="https://www.nytimes.com/2026/12/03/technology/jensen-huang-nvidia-senate-hearing.html">Senators Rebuke Nvidia CEO Jensen Huang in Combative 3-Hour...</a></li>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-02/jensen-huang-admits-nvidia-ai-chips-were-diverted-to-china">Huang Says Nvidia Chips Diverted to China , Reversing... - Bloomberg</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-3"></a>
### [Senate Chip Probe Widens With Nvidia Records Order](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fsenate-chip-probe-widens-with-nvidia-records-order%2far-AA2iTtvn&amp;c=4231072854025767181&amp;mkt=en-us) ⭐️ 7.0/10

A US Senate chip probe has widened with a records order involving Nvidia, signaling continued congressional scrutiny of semiconductor policy and Nvidia&\#x27;s China-related business.

rss · Bing News - NVIDIA and China · Dec 4, 13:43

**Tags**: `#英伟达`, `#对华出口管制`, `#美国芯片政策`, `#中美芯片合作`

---

<a id="item-chip-news-4"></a>
### [Tencent, Alibaba, ByteDance Shift 2027 Compute Budgets Toward Domestic Chips](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20261204A0BC6700&amp;c=8551101656189185315&amp;mkt=en-us) ⭐️ 7.0/10

A Reuters report dated December 2, 2026, citing four unnamed sources, says Tencent, Alibaba and ByteDance are reallocating their 2027 compute budgets away from NVIDIA chips and overseas compute services toward domestic chip options. Tencent had reportedly planned to spend no less than 30 billion yuan on NVIDIA chips in 2027 before the reallocation. The companies have not announced a completed procurement shift, and domestic chips have not been shown to fully replace NVIDIA. The reported figures and budget changes remain unconfirmed by the companies themselves.

rss · Bing News - China domestic chips · Dec 4, 08:44

**「Background」** The item rests on a December 2, 2026 Reuters report citing four unnamed people, and the report itself states that Tencent, Alibaba and ByteDance have not announced a completed procurement shift and that domestic chips are not yet proven to fully replace NVIDIA. No supplied history result establishes a prior confirmed NVIDIA purchasing plan or an earlier stage of this budget decision, so the reallocation of 2027 compute budgets should be treated as a reported intention rather than an executed purchase or an enacted policy change.

**Tags**: `#英伟达`, `#国产芯片`, `#AI 算力`, `#对华出口管制`, `#中美芯片合作`

---

<a id="item-chip-news-5"></a>
### [Domestic edge AI chip powers Insta360 flagship AcePro3 camera](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fwww.msn.cn%2fzh-cn%2f%25E6%258A%2580%25E6%259C%25AF%2f%25E6%258A%2580%25E6%259C%25AF%25E5%2585%25AC%25E5%258F%25B8%2f%25E5%259B%25BD%25E4%25BA%25A7%25E7%25AB%25AF%25E4%25BE%25A7ai%25E8%258A%25AF%25E7%2589%2587%25E8%25BF%259B%25E5%2585%25A5%25E5%2585%25A8%25E7%2590%2583%25E5%25A4%25B4%25E9%2583%25A8%25E5%2593%2581%25E7%2589%258C%25E6%2597%2597%25E8%2588%25B0%25E4%25BA%25A7%25E5%2593%2581%25E7%25BA%25BF%2far-AA2iTcoP&amp;c=6789772132307701084&amp;mkt=en-us) ⭐️ 7.0/10

A domestically developed Chinese edge AI chip serves as the core controller in Insta360&\#x27;s newly launched flagship action camera, the AcePro3, according to a Wuxi Daily report carried by MSN. Insta360, described as a leading global smart-imaging brand, launched the camera on December 1 with 8K video, AI highlight selection and intelligent subject tracking in a palm-sized body. The report says the device ranked first in single-item sales in the action-camera category on Douyin, JD.com and Tmall on its first day, a promotional claim not independently verified. The excerpt does not name the chip vendor, process node, performance figures, shipment volumes or design-win terms, and cites no vendor confirmation of the design win.

rss · Bing News - China domestic chips · Dec 4, 15:36

**「Background」** The AcePro3 is Insta360&\#x27;s successor to the Ace Pro series, whose earlier Ace Pro 2 generation was covered in third-party reviews focused on its flip-screen design. The current source, however, does not name the Chinese chip vendor, process node, performance figures or design-win terms behind the new camera&\#x27;s core controller, so those specifics remain unconfirmed.

**「Impact」** The reported design win places a Chinese edge AI controller in a flagship product from a globally marketed consumer brand, extending domestic chip use beyond the home market into export-oriented device lines. The report gives no order volumes or exclusivity terms, so the scale of the supply commitment and whether the part is used in units sold outside China cannot be determined from the available evidence.

<details><summary>References</summary>
<ul>
<li><a href="https://rutube.ru/video/1e7c6ade7d02332904854f4a10910d01/">Insta 360 Ace Pro 2 - экшн камера с откидным дисплеем. Что???</a></li>

</ul>
</details>

**Tags**: `#国产芯片`, `#端侧AI芯片`, `#AI 算力`, `#芯片供应链`

---

<a id="item-chip-news-6"></a>
### [China Telecom releases Xing4.1-Preview trained on domestic chips](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2ffinance.sina.com.cn%2ftech%2fdigi%2f2026-12-04%2fdoc-inkayizm5736336.shtml&amp;c=10053731476404863521&amp;mkt=en-us) ⭐️ 7.0/10

China Telecom released Xing4.1-Preview on December 4, a new member of its Xingchen \(星辰\) foundation-model series that the company says was trained entirely on domestic Chinese chips and a domestic training framework. The model uses a mixture-of-experts \(MoE\) architecture and was developed by China Telecom AI Technology \(Beijing\) Co., Ltd.; China Telecom describes it as &quot;full-stack self-controlled,&quot; covering chip, framework and training as well as data, model and inference. The model had already been open-sourced on major platforms before the December 4 announcement. The reports did not disclose which domestic chip model, cluster size, training-token volume or benchmark results were involved, so the domestic-hardware claim is a vendor statement rather than a verified measurement.

rss · Bing News - China domestic chips · Dec 4, 09:00

**「背景」** 中国电信的星辰（Xing）系列此前名为 TeleChat。Hugging Face 上日期为 2026 年 11 月 17 日的模型页面将 Xing4.1-Preview 描述为该系列最新一代模型，采用稀疏混合专家（MoE）架构，并同时提供了 MindSpore 版本。12 月 4 日的发布增加了对训练技术栈的明确公开表述：中国电信现在表示，该模型是用国产芯片、国产框架完成训练的，这超出了此前已开源模型卡所说明的内容。

**「Impact」** The disclosure gives China&\#x27;s domestic AI chip ecosystem a named, high-profile foundation-model training workload claimed to run without foreign accelerators, which domestic chip vendors can cite as a reference case — but because chip model, scale and benchmarks were not published, it cannot yet be used to compare domestic accelerators against NVIDIA hardware on training throughput or cost. Whether the open-sourced weights see adoption on domestic clusters will be the more concrete test.

<details><summary>References</summary>
<ul>
<li>XingChen-AGI/Xing4.1-Preview - Hugging Face</li>
<li>XingChen-AGI/Xing4.1-Preview-MindSpore - Hugging Face</li>

</ul>
</details>

**Tags**: `#国产芯片`, `#AI 算力`, `#大模型训练`, `#国产框架`, `#自主可控`

---

<a id="item-chip-news-7"></a>
### [Nvidia&\#x27;s Huang Told Lawmakers &\#x27;I Don&\#x27;t Know&\#x27; 260 Times on Megaspeed](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.bloomberg.com%2fnews%2farticles%2f2026-12-05%2fnvidia-s-huang-asserted-lack-of-knowledge-about-megaspeed-chips&amp;c=1236183202857573276&amp;mkt=en-us) ⭐️ 6.0/10

Nvidia Chief Executive Officer Jensen Huang, in a private briefing to US lawmakers, said he lacked knowledge about a key corporate client, Megaspeed, and answered &quot;I don&\#x27;t know&quot; or &quot;I don&\#x27;t recall&quot; 260 times during the marathon session, according to Bloomberg. The report does not identify which chips were discussed, specify Megaspeed&\#x27;s role in Nvidia&\#x27;s business, or indicate that any legislative or regulatory action followed the briefing. The 260-response count is a reported detail of the questioning rather than a measure of any policy outcome.

rss · Bing News - NVIDIA and China · Dec 4, 16:00

**「Context」** The account describes a closed-door congressional briefing by Nvidia&\#x27;s CEO rather than a public hearing or a written submission, and the available excerpt does not state when the session took place or which lawmakers attended. Megaspeed is identified only as a corporate client; the source provides no detail on its business, location or prior dealings with Nvidia.

**「What It Means」** Because the report records no legislative or regulatory step, the practical effect on Nvidia&\#x27;s shipments or licensing remains unestablished; the briefing is evidence of congressional interest in how the company oversees its customers, not of a new export-control measure. Any consequences for Nvidia&\#x27;s China access or revenue would depend on follow-up action the source does not describe.

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`, `#美国政策`

---

<a id="item-chip-news-8"></a>
### [SMIC reports about 1.12 million 8-inch-equivalent monthly capacity at end-Q3 2026](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b46b4124328b61c9ed12f2b7d8f&amp;url=https%3a%2f%2fwww.msn.cn%2fzh-cn%2fmoney%2fother%2f%25E4%25B8%25AD%25E8%258A%25AF%25E5%259B%25BD%25E9%2599%2585-%25E6%2588%25AA%25E8%2587%25B32026%25E5%25B9%25B4%25E7%25AC%25AC%25E4%25B8%2589%25E5%25AD%25A3%25E5%25BA%25A6%25E6%259C%25AB-%25E5%2585%25AC%25E5%258F%25B8%25E7%259A%2584%25E6%259C%2588%25E4%25BA%25A7%25E8%2583%25BD%25E7%25BA%25A6%25E4%25B8%25BA112%25E4%25B8%2587%25E7%2589%2587-%25E6%258A%2598%25E5%2590%25888%25E8%258B%25B1%25E5%25AF%25B8%25E6%25A0%2587%25E5%2587%2586%25E9%2580%25BB%25E8%25BE%2591%2far-AA2iR3r4&amp;c=1745517803770404876&amp;mkt=en-us) ⭐️ 6.0/10

SMIC said on its investor-relations platform on December 4 that its monthly capacity was approximately 1.12 million wafers, measured in 8-inch-equivalent standard logic, as of the end of the third quarter of 2026. The figure came in reply to an investor who asked for the current 8-inch-equivalent monthly capacity and whether the company&\#x27;s full-year capacity addition target remained unchanged; the reply as carried confirmed the capacity number but did not restate the full-year target. SMIC disclosed no process-node mix, capital spending, advanced-node progress, or comparison with earlier capacity levels.

rss · Bing News - SMIC and Chinese vendors · Dec 4, 03:00

**「Background」** SMIC&\#x27;s roughly 1.12 million 8-inch-equivalent wafers of monthly capacity at end-Q3 2026 follows the company first crossing the 1 million mark, which TrendForce data cited in press reports placed at about 1 million 8-inch-equivalent wafers per month as of Q3 2025. A separate report put SMIC&\#x27;s Q3 2026 capacity utilization at 97.3% and end-of-quarter monthly capacity at 1.1168 million 8-inch-equivalent wafers, with domestic compute and industrial/automotive orders plus fast-growing AI peripheral demand among the loads filling its lines.

**「Impact」** The disclosure provides a checkable scale benchmark for China&\#x27;s largest foundry: roughly 1.12 million 8-inch-equivalent wafers per month at end-Q3 2026, the base against which any fourth-quarter capacity additions and the company&\#x27;s stated full-year expansion goal would be measured. Because the reply did not break out node mix, the figure alone cannot show how much of that capacity serves mature-node versus advanced-node demand.

<details><summary>References</summary>
<ul>
<li><a href="https://wallstreetcn.com/articles/3763241">8 英 寸 晶圆代工集体涨价！ 涨幅最高20%</a></li>
<li><a href="https://news.ifeng.com/c/8yPqPIGc42z">海外代工受限，谁来承接 国 产 芯 片 转回订单？_ 凤凰网</a></li>

</ul>
</details>

**Tags**: `#国产芯片`, `#晶圆产能`, `#中芯国际`, `#成熟制程`

---

<a id="item-chip-news-9"></a>
### [MiniMax 新模型宣称适配国产芯片，A 股芯片板块走高](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20261204A06J6K00&amp;c=8279717242439607728&amp;mkt=en-us) ⭐️ 5.0/10

一篇以市场行情为主的报道称，MiniMax 新模型已适配国产芯片，并宣称效率提升三倍；但报道未给出芯片厂商、架构、制程节点、基准测试方法或已确认的部署细节。同日 A 股芯片板块冲高，截至 9:53，科创芯片 ETF 汇添富（588750）标的指数涨超 2%，该 ETF 前一日资金净流入超 560 万元。成分股中源杰科技涨超 7%，澜起科技涨超 4%，中微公司涨近 4%，拓荆科技、华海清科涨超 2%；报道同时提到隔夜费城半导体指数收涨 3.9%。

rss · Bing News - China domestic chips · Dec 4, 02:08

**「背景」** 该报道把 MiniMax 的适配说法放在国产 AI 芯片承接国内大模型需求的语境中，却未说明适配的是哪家厂商的哪款芯片，也未交代此前的合作或上一代适配情况。所给材料中没有可直接对照的前序进展，因此“三倍效率”目前只是报道转述的说法，而非可复核的实测结果。

**「影响」** 若该适配属实，其直接意义在于国产芯片可为 MiniMax 模型提供一条替代英伟达硬件的推理路径；但在芯片型号、软件栈与基准口径公布之前，无法判断可迁移的算力规模，也无法判断对国产芯片供应链的实际拉动。当前可确认的只是资金面对芯片板块的短线追捧，而非部署落地。

**Tags**: `#国产芯片`, `#AI 算力`, `#模型适配`, `#芯片板块行情`

---

<a id="item-chip-news-10"></a>
### [MiniMax M4深化国产芯片适配，国产算力潜在需求进一步打开](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fwww.sohu.com%2fa%2f1110228750_121157270&amp;c=4960309837624453454&amp;mkt=en-us) ⭐️ 5.0/10

MiniMax released its native multimodal M4 model with efficient long-context inference on domestic hardware, a signal of China&\#x27;s model-chip commercial loop progress, though the report is mixed with routine market commentary.

rss · Bing News - China domestic chips · Dec 4, 03:10

**Tags**: `#国产芯片`, `#AI 算力`, `#国模国芯`, `#多模态模型`, `#半导体设备`

---

<a id="item-chip-news-11"></a>
### [Nvidia CEO Jensen Huang faces congressional grilling over China security](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fnvidia-ceo-jensen-huang-faces-congressional-grilling-over-china-security%2far-AA2iBqsS&amp;c=12706493378428524419&amp;mkt=en-us) ⭐️ 4.0/10

据报道，英伟达CEO黄仁勋因一项未经证实的涉华间谍指控在国会面临国家安全质询，但内容未提供实质性政策或产业细节。

rss · Bing News - NVIDIA and China · Dec 4, 11:39

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#国家安全审查`

---

<a id="item-chip-news-12"></a>
### [Pressure mounts on Lutnick ahead of US hearing on Nvidia, China chips](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b4539a14d669457dfc99cdd525a&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fpressure-mounts-on-lutnick-ahead-of-us-hearing-on-nvidia-china-chips%2far-AA2iSAhv&amp;c=17344551435388942828&amp;mkt=en-us) ⭐️ 4.0/10

A short Reuters preview says US Commerce Secretary Howard Lutnick will face lawmakers on December 17 over his relationship with Nvidia and China chip issues, without additional concrete details in the excerpt.

rss · Bing News - NVIDIA and China · Dec 4, 12:25

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-13"></a>
### [Unverified report alleges China breach of FBI systems, Nvidia chips in AI hacking tool](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45951741119501db9e7cd004c9&amp;url=https%3a%2f%2fwww.msn.com%2fen-nz%2fnews%2fother%2fchina-likely-breached-fbi-as-expert-fuels-hacking-tool-with-nvidia-chips-reports%2far-AA2iTQGY&amp;c=6110413525561799562&amp;mkt=en-us) ⭐️ 4.0/10

An aggregated report, attributed to unnamed U.S. officials, claims China likely breached FBI and CIA computer systems and that a cybersecurity expert powered a suspected AI hacking tool with the &quot;same brand of chips&quot; — identified in the headline as Nvidia. The item provides no chip model, quantity, deployment date, policy provision or named sourcing, and does not specify what data or systems were accessed, how the alleged breach occurred, or how the Nvidia hardware was used. The claim is a media allegation rather than a confirmed finding, and the Nvidia element is incidental and unverified.

rss · Bing News - China chip policy · Dec 4, 16:03

**「Background」** The source does not identify the preceding incident, the specific tool, the expert or the agency assessment behind the claim, and no earlier reporting on this case was available to establish a direct predecessor. The only link offered is temporal: officials&\#x27; remarks came weeks after the expert reportedly used the chips in question.

**「Impact」** Because the report does not name specific Nvidia products, quantities or export-licence status, it cannot establish any concrete effect on AI compute supply or on Nvidia&\#x27;s China access; any constraint would depend on findings that have not been disclosed.

**Tags**: `#英伟达`, `#AI 算力`, `#对华出口管制`, `#网络安全`

---

<a id="item-chip-news-14"></a>
### [Chip ETF Jumps as Headline Touts MiniMax M4 on Ascend 950DT](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b135b45b3c3428a8e29ebcb4ec8439b&amp;url=https%3a%2f%2fwww.sohu.com%2fa%2f1110182740_223785&amp;c=2273870317034382389&amp;mkt=en-us) ⭐️ 4.0/10

A Sohu market report said Chinese chip-design and memory stocks rallied on December 4, with the CSI Chip Industry Index — the benchmark for the Huatai-PineBridge Chip ETF \(516920\) — up nearly 3% by 9:54 local time. GigaDevice gained nearly 7%, Biwin Storage nearly 5%, Montage Technology over 4% and AMEC nearly 4%, after the Philadelphia Semiconductor Index rose almost 4% overnight. The item&\#x27;s headline claims that MiniMax&\#x27;s M4 model was deployed on Huawei&\#x27;s Ascend 950DT chip, a domestic AI-accelerator deployment, but the supplied article body contains no specifications, scale, timing or sourcing for that deployment and discusses only stock and ETF prices. The deployment claim therefore remains unverified in the supplied evidence.

rss · Bing News - China domestic chips · Dec 4, 02:17

**「Prior context: M4 launch and Ascend 950DT」** MiniMax released M4 on December 3, 2026, describing it as a natively multimodal model with 2.74 trillion total parameters, 66 billion active parameters per token and a 1-million-token context window, and stating that it was adapted for inference on Huawei&\#x27;s Ascend 950DT as well as Alibaba&\#x27;s T-Head Zhenwu M890. Huawei&\#x27;s Ascend 950DT is the chip behind its Atlas 950 supernode, which the company has said scales to 8,192 cards, and the air-cooled Atlas 850E server carries eight 950DT chips per unit.

**「Impact」** The deployment claim gains partial corroboration from Chinese tech coverage: MiniMax&\#x27;s M4 — 2.74 trillion total parameters, 66 billion active per token, 1-million-token context — has been inference-deployed and optimized on Huawei Ascend 950DT and Alibaba Pingtouge Zhenwu M890 supernodes, according to the Science and Technology Innovation Board Daily&\#x27;s December 4 report. For China&\#x27;s domestic AI compute chain, the concrete effect is that a frontier-scale multimodal model is being tuned for inference across two domestic accelerator supernode platforms rather than a single vendor ecosystem; however, the reports describe deployment and optimization, not measured throughput or shipment volumes, so the actual scale of Ascend 950DT capacity consumed remains unquantified. The stock moves in the source \(GigaDevice up nearly 7%, Biwin nearly 5%, CSI Chip Industry Index up nearly 3% by 9:54\) reflect investor reaction to the headline rather than confirmed revenue or volume impact for those memory and design companies.

<details><summary>References</summary>
<ul>
<li><a href="https://www.minimax.io/blog/m4">MiniMax M 4 : The Intelligence Frontier Under Compute Constraints...</a></li>
<li><a href="https://www.techjuice.pk/minimax-m4-huawei-ascend-950dt-largest-chinese-ai-model/">MiniMax Launches M 4 , Largest Chinese AI Model on Huawei Chips</a></li>
<li><a href="https://www.globaltimes.cn/page/202612/1375619.shtml">MiniMax unveils AI model for Chinese chips as... - Global Times</a></li>
<li><a href="http://www.yztaoke.net/aizixun/64.html">一位 华 为 员工向搜狐科技举-LETOU-乐投(中文)官方网站</a></li>
<li><a href="https://www.tfcaijing.com/article/page/6b6668507a384b78442f66306e47536369727a454d413d3d">比英伟达 规 模还大？ 砍掉边缘业务的 华 为 云，把最硬的底牌压在了贵州</a></li>
<li><a href="http://sh.people.com.cn/n2/2026/1204/c134768-41770350.html">国 产 大模型再迎新进展 MiniMax M 4 发布</a></li>
<li><a href="https://www.cls.cn/detail/2552654">MiniMax 发布3T级开源旗舰 M 4 已在 国 产 芯 片 超节点上推理 部 署</a></li>
<li><a href="https://www.minimax.io/blog/m4">MiniMax M 4 : The Intelligence Frontier Under Compute Constraints...</a></li>

</ul>
</details>

**Tags**: `#国产芯片`, `#AI 算力`, `#昇腾`, `#芯片ETF`, `#股价行情`

---

<a id="item-chip-news-15"></a>
### [Merck KGaA cites AI chips and advanced packaging in materials strategy](https://www.eetimes.com/advanced-packaging-and-ai-chips-drive-materials-innovation/) ⭐️ 4.0/10

A sponsored summary published by EE Times on December 4, 2026 states that AI chip demand, advanced packaging and faster materials development are reshaping the semiconductor technology strategy of Merck KGaA, Darmstadt, Germany. The item gives no product names, process nodes, capacity figures, investment amounts or timelines, and does not describe a shipped material, a signed customer agreement or a policy change. It therefore presents a supplier&\#x27;s stated strategic direction rather than a verifiable operational or commercial development.

rss · EE Times · Dec 4, 08:52

**「Background」** Merck KGaA, Darmstadt, Germany, is an established supplier of semiconductor materials, and the sponsored abstract links its strategy to two current demand drivers in the chip industry: AI accelerators and advanced packaging. The source names no earlier product generation, capacity milestone or prior agreement that would pin down what specifically changed, so the claimed strategic shift cannot be traced to a concrete predecessor development.

**Tags**: `#先进封装`, `#AI 算力`, `#半导体材料`, `#供应商战略`

---

## Financial News

<a id="item-finance-news-1"></a>
### [特朗普签署法案放宽电力设施监管，数据中心须承担全部输电费用](https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-president-trump-signs-bipartisan-american-affordability-and-jobs-act-into-law/) ⭐️ 8.0/10

美国总统特朗普签署名为《两党减负与就业法案》的法案，放宽发电站、输电网和管道等基础设施的建设与维护监管，缩短环境审查和许可时间，并原则上禁止后续政府干预已获批项目。法案还要求数据中心运营商承担全部输电费用，特朗普称美国将赶上中国。

telegram · zaihuapd · Dec 4, 01:20

**「Background」** The Bipartisan American Affordability and Jobs Act of 2026, which the New York Times described as the biggest rewrite of US environmental law in a generation, passed Congress days before Trump signed it on December 3, 2026. Trump framed the change as a way to catch up with China, where the constraint for the US is how quickly grid connections and transmission lines for new data centers can be delivered, a process that can take years.

**「Impact」** Under the law, data-center operators must cover the full cost of transmission upgrades, shifting those expenses from other electricity customers to the operators themselves.

<details><summary>References</summary>
<ul>
<li><a href="https://www.bloomberg.com/news/articles/2026-12-03/trump-signs-landmark-permitting-bill-in-victory-for-white-house">Trump Signs Permitting Bill to Speed Infrastructure... - Bloomberg</a></li>
<li><a href="https://www.nytimes.com/2026/12/01/climate/house-pass-baaja-permitting-energy.html">House Passes BAAJA Permitting Bill, Sending to Trump to Sign</a></li>
<li><a href="https://www.straitstimes.com/asia/in-the-ai-race-with-the-us-this-is-the-one-advantage-china-has">China ’s electricity advantage in the AI race | The Straits Times</a></li>

</ul>
</details>

**Tags**: `#energy policy`, `#infrastructure permitting`, `#deregulation`, `#data centers`, `#US economy`

---

<a id="item-finance-news-2"></a>
### [OpenAI Q4 revenue growth reportedly misses internal targets](https://www.wsj.com/tech/ai/anthropic-ipo-openai-funding-a98add56) ⭐️ 8.0/10

OpenAI&\#x27;s fourth-quarter 2026 revenue growth reportedly fell short of the pace its internal targets required, with annualized revenue of about $50 billion at the end of November, roughly flat versus the end of September, according to The Wall Street Journal. People familiar with the matter attributed the weak growth mainly to a muted market response to the new GPT-6.2 model, while an OpenAI spokesperson said the company is only starting to tap AI&\#x27;s economic potential and that its advertising business is expanding quickly.

telegram · zaihuapd · Dec 4, 03:54

**「Background」** The Wall Street Journal&\#x27;s sources put OpenAI&\#x27;s annualized revenue about 20% below its own internal fourth-quarter target, and describe GPT-6.2 Astra and GPT-6.2 Sol as the recently released models whose tepid reception they blame for the shortfall.

**「Impact」** If the reported figure holds, a roughly flat quarter would slow the revenue momentum behind OpenAI&\#x27;s fundraising and the broader AI sector&\#x27;s spending plans, though the report relies on unnamed sources and a single annualized metric whose comparison baseline is not fully defined.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/04/openai-revenue-target-wsj.html">OpenAI trails Q4 revenue target, WSJ reports</a></li>
<li><a href="https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol">OpenAI has the # 2 model in the Intelligence Index with the release of...</a></li>
<li><a href="https://www.techradar.com/tech/openai-just-launched-gpt-6-2-and-its-powerful-enough-to-recreate-the-whole-of-paris-as-a-virtual-world-you-can-explore-in-your-browser">OpenAI just launched GPT - 6 . 2 , and it&#x27;s powerful enough... | TechRadar</a></li>

</ul>
</details>

**Tags**: `#OpenAI`, `#AI industry`, `#revenue`, `#WSJ report`, `#company results`

---

<a id="item-finance-news-3"></a>
### [Kingsoft: Lei Jun and Qiu Bojun end voting agreement](https://weibo.com/1642634100/RuoE7xDON) ⭐️ 7.0/10

Kingsoft announced that Lei Jun and Qiu Bojun ended their voting agreement on December 4, 2026, so Qiu&\#x27;s 90 million shares \(about 6.55% of total shares\) are no longer attributed to Lei Jun, who now holds about 23.41% through various entities, including 10.69% held by Xiaomi Group subsidiaries.

telegram · zaihuapd · Dec 4, 10:03

**「Background」** Qiu Bojun had transferred his Kingsoft voting rights to Lei Jun by agreement as early as 2011, when Lei Jun held about 22.89% of voting power and promised not to sell shares for three years, according to a contemporaneous report. The 90 million shares now removed from Lei Jun&\#x27;s attributed interest equal about 6.55% of Kingsoft&\#x27;s total share capital.

**「Impact」** The change affects how the 90 million shares — 6.55% of Kingsoft — are counted in future shareholder votes, but the company said the termination will not have a material adverse effect on its operations. Lei Jun remains chairman and both men stay on as non-executive directors. Investors assessing control should note that Lei Jun&\#x27;s 23.41% stake is held through multiple entities, including 10.69% held by Xiaomi subsidiaries.

<details><summary>References</summary>
<ul>
<li><a href="https://news.mydrivers.com/1/198/198579.htm">求 伯 君 宣布 投 票 权转交 雷 军 3年不卖股 票 --快科技--科技改变未来</a></li>
<li>Kingsoft Terminates Voting Consent Arrangement Between Lei and Kau - TipRanks.com</li>

</ul>
</details>

**Tags**: `#Kingsoft`, `#corporate governance`, `#shareholder structure`, `#Lei Jun`, `#Xiaomi`

---