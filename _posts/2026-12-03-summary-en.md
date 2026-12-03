---
layout: default
title: "Horizon Summary: 2026-12-03 (EN)"
date: 2026-12-03
lang: en
---

> From 63 items, 36 important content pieces were selected

---

**Technology News**
1. [MiniMax-M4: 2.74T-param open-weight multimodal MoE](#item-tech-news-1) ⭐️ 9.0/10
2. [How Far Behind Are Open-Weight Models?](#item-tech-news-2) ⭐️ 8.0/10
3. [Cloudflare plans full post-quantum services by 2027](#item-tech-news-3) ⭐️ 8.0/10
4. [Bayer&\#x27;s &\#x27;Feed a Bee&\#x27; campaign reportedly fought pollinator protections](#item-tech-news-4) ⭐️ 8.0/10
5. [Cloudflare CEO Urges Urgent Post-Quantum Encryption Migration](#item-tech-news-5) ⭐️ 8.0/10
6. [Eight tech firms back NIST post-quantum standards and urge faster migration](#item-tech-news-6) ⭐️ 8.0/10
7. [China&\#x27;s MIIT proposes mandatory standard to curb emotional dependency on humanoid robots](#item-tech-news-7) ⭐️ 8.0/10
8. [DeepSeek sets L1–L3 tiers for open-weight model risk](#item-tech-news-8) ⭐️ 8.0/10
9. [Prelude 9B releases a fully open European LLM under Apache 2.0](#item-tech-news-9) ⭐️ 7.0/10
10. [Tailscale v1.106 adds post-quantum key exchange to WireGuard mesh](#item-tech-news-10) ⭐️ 7.0/10
11. [NixOS 26.11 Released](#item-tech-news-11) ⭐️ 7.0/10
12. [Adobe Acrobat Pro 2020 perpetual licenses reportedly stop activating](#item-tech-news-12) ⭐️ 7.0/10
13. [misa77 claims up to 3x faster decompression than zstd](#item-tech-news-13) ⭐️ 7.0/10
14. [Rex is now available to everyone](#item-tech-news-14) ⭐️ 7.0/10
15. [Shanghai Appeals Court Upholds Prison Terms in First AI Obscenity Case](#item-tech-news-15) ⭐️ 7.0/10

**Global Chips**
1. [DOJ Subpoenas Nvidia in Chip-Smuggling Probe Tied to Singapore&\#x27;s Megaspeed](#item-chip-news-1) ⭐️ 8.0/10
2. [Huang concedes under oath that Nvidia AI chips were likely smuggled](#item-chip-news-2) ⭐️ 7.0/10
3. [Huang Acknowledges NVIDIA-Chip Computers Diverted to China in Senate Exchange](#item-chip-news-3) ⭐️ 7.0/10
4. [US senators accuse Nvidia&\#x27;s Jensen Huang of lying over China chip access](#item-chip-news-4) ⭐️ 7.0/10
5. [NVIDIA&\#x27;s Huang Tells Senators He Suspects Chip Systems Smuggled Into China](#item-chip-news-5) ⭐️ 7.0/10
6. [US rules reportedly curb Chinese remote access to Nvidia compute](#item-chip-news-6) ⭐️ 7.0/10
7. [China’s Tech Giants Are Shifting Nvidia Budgets to Local Chips. SK Hynix Has a Problem](#item-chip-news-7) ⭐️ 7.0/10
8. [U.S. rules reportedly curb Chinese firms&\#x27; remote access to Nvidia compute](#item-chip-news-8) ⭐️ 7.0/10
9. [Tencent, Alibaba, ByteDance said to shift 2027 compute budgets to domestic chips; DeepSeek advances Ascend software](#item-chip-news-9) ⭐️ 7.0/10
10. [MiniMax M4 pairs 2.74T total parameters with 66B active per token](#item-chip-news-10) ⭐️ 7.0/10
11. [中国AI企业以工作站GPU组集群，预算转向国产芯片](#item-chip-news-11) ⭐️ 7.0/10
12. [Jensen Huang pressed at Senate hearing over AI chip smuggling to China](#item-chip-news-12) ⭐️ 6.0/10
13. [NVIDIA CEO Jensen Huang testifies before US Senate committee](#item-chip-news-13) ⭐️ 5.0/10
14. [Nvidia&\#x27;s Huang tells Senate panel AI chip destination tracking is hard](#item-chip-news-14) ⭐️ 5.0/10
15. [Huang&\#x27;s China testimony contrasted with past remarks](#item-chip-news-15) ⭐️ 5.0/10
16. [China AI chip market roiled as US tightens semiconductor export controls](#item-chip-news-16) ⭐️ 5.0/10
17. [Nomura/Fitch Greater China chip orders signal strong 2027 export start](#item-chip-news-17) ⭐️ 5.0/10
18. [NVIDIA’s Sam Stanwyck: Super Intelligence, Simulation and Error-Correction Breakthroughs Accelerate the Quantum Timeline](#item-chip-news-18) ⭐️ 5.0/10
19. [Jingbei Tongyu Pitches Distribution-Plus-Manufacturing Supply Chain Model](#item-chip-news-19) ⭐️ 4.0/10
20. [DOE&\#x27;s Genesis Mission marks first year with NVIDIA hardware](#item-chip-news-20) ⭐️ 4.0/10

**Financial News**
1. [二手平台报送卖家收入，律师澄清不等于纳税](#item-finance-news-1) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [MiniMax-M4: 2.74T-param open-weight multimodal MoE](https://github.com/MiniMax-AI/MiniMax-M4) ⭐️ 9.0/10

MiniMax published a technical report on December 3 for M4, a natively multimodal Mixture-of-Experts model with 2.74 trillion total parameters, 66 billion activated per token, and a 1 million-token context window. The model weights have not yet been released, and the report claims leading open-model performance on long-horizon coding and agentic tasks. MiniMax also reports that M4 decoding on a single Huawei Ascend 950DT chip reaches 1,589 tokens per second aggregate throughput at 100 tokens per second per user, which it says exceeds a smaller open model running on NVIDIA&\#x27;s GB300. These serving-efficiency figures are vendor-reported and have not been independently verified.

hackernews · cmrdporcupine · Dec 3, 15:52 · [Discussion](https://news.ycombinator.com/item?id=50747624)

**「What preceded the M4 release」** MiniMax released M4 as an open-weight, natively multimodal Mixture-of-Experts model with 2.74T total parameters, 66B active per token, and a 1M-token context window, but the weights had not been published at the time of the report. The M4 technical report argues that its architecture reduces dependence on high-bandwidth memory through proprietary memory-offloading techniques, which the company says lets it achieve higher throughput and lower latency on Huawei&\#x27;s Ascend 950DT than smaller open-weight peers running on NVIDIA&\#x27;s GB300; those serving figures are vendor claims, not independently measured results.

**「Serving implications」** For teams weighing self-hosted inference, MiniMax&\#x27;s figures position Huawei&\#x27;s Ascend 950DT as a plausible decode platform even though it has roughly half the HBM capacity and a fraction of the compute of NVIDIA&\#x27;s GB300; the reported 1,589 tps single-chip decode throughput and 100 tps per user are vendor claims, so organizations should benchmark M4 on their own workloads before committing hardware. Deployment planning is also constrained because the model weights have not yet been released.

**「Community discussion」** Commenters highlighted MiniMax&\#x27;s claim that the 950DT, despite having only 50% of the GB300&\#x27;s HBM capacity and 13% of its compute, delivers roughly 3x the throughput of Kimi K3.1 on GB300 at 100 TPS, treating it as a notable cost-efficiency result for domestic accelerators. One commenter cautioned that earlier M2 and M3 were, in their experience, heavily overfit to benchmarks and underperformed in real-world coding compared with Kimi K2.7 and K3/3.1, recommending caution until M4 is tested independently; another praised the technical report&\#x27;s breadth and its coverage of reinforcement learning.

<details><summary>References</summary>
<ul>
<li><a href="https://aiweekly.co/alerts/minimax-unveils-274t-m4-model-built-for-huawei-ascend-chips">MiniMax unveils 2.74T M4 model built for Huawei Ascend chips</a></li>
<li><a href="https://github.com/MiniMax-AI/MiniMax-M4/">GitHub - MiniMax-AI/MiniMax-M4 · GitHub</a></li>
<li><a href="https://www.unite.ai/minimax-launches-m4-for-efficient-serving-on-chinese-accelerators/">MiniMax Launches M4 for Efficient Serving on Chinese ...</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/semiconductors/chinas-huawei-to-enter-south-korean-ai-chip-market-with-new-atlas-superpods-clusters-pack-8-192-ascend-950-accelerators-per-deployment-reportedly-challenges-nvidia-dominance-with-tripled-inference-performance-of-h20-at-one-quarter-the-cost">China’s Huawei to enter South Korean AI chip... | Tom&#x27;s Hardware</a></li>
<li><a href="https://wccftech.com/deepseek-speeds-up-huaweis-ascend-950dt-by-2-75x-to-6800-tokens-sec-while-generating-40-of-nvidia-blackwells-hourly-revenue-with-only-17-of-its-flops/">DeepSeek Speeds Up Huawei Ascend 950 DT By 2.75x, Making It...</a></li>

</ul>
</details>

**Tags**: `#open-weight models`, `#mixture-of-experts`, `#multimodal AI`, `#model serving efficiency`, `#hardware accelerators`

---

<a id="item-tech-news-2"></a>
### [How Far Behind Are Open-Weight Models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) ⭐️ 8.0/10

Sebastian Raschka&\#x27;s analysis compares open-weight AI models with closed frontier models and estimates the gap between them, but the supplied source contains no article text, so its methodology, specific models, and benchmark numbers cannot be verified here. Commenters dispute the gap estimate: one places the top Chinese open model at roughly 6–7 months behind based on a previewed model and its guard-railed version, while another argues that one- or two-year-old models remain adequate for many tasks given proper guardrails. Discussion also covers benchmark-score racing, asymmetrical information and hardware disadvantages for open models, and distillation as a two-way exchange rather than one-way copying.

hackernews · ModelForge · Dec 3, 16:22 · [Discussion](https://news.ycombinator.com/item?id=50748168)

**「Context behind the analysis」** Sebastian Raschka&\#x27;s post builds on earlier entries on his site, including a November 21, 2026 piece titled &quot;The US-China Open-Weight Feedback Loop,&quot; which used a timeline of architecture ideas from 2021 to 2026 to show how US and Chinese open-weight LLMs have drawn on each other. This analysis extends that line by plotting the open-weight lag behind the proprietary frontier as numbers from May 2024 through December 2026, which is what readers need to interpret the gap estimates. The source provides no details of the plotting method or the models included, so the specific lag figures remain unverified here.

**「Impact」** For teams choosing models, the debate indicates that a lag measured in months or years does not automatically rule out open-weight models: commenters report using older or cheaper open models for routine work and reserving frontier models for heavier tasks. The practical concern is benchmark interpretation, since an aggregate score gap can overstate or understate suitability for a specific workload with guardrails.

**「Community Discussion」** Commenters disagree on the size of the gap. gpt5 argues the top Chinese model is closer to 6–7 months behind, not the article&\#x27;s implied figure, and notes that Western labs have accelerated since September while Chinese models have not shown the same curve change. shermantanktop pushes back on the &quot;race&quot; framing, arguing that older models are perfectly adequate for certain tasks with the right guardrails, and agnosticmantis highlights that closed labs have also benefited from innovations published by open-model work, such as GRPO. syntaxing reports spending about $7 a month on an open model with cache hits and not paying for frontier models for over six months.

<details><summary>References</summary>
<ul>
<li><a href="https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html">How Far Behind Are Open - Weight ... | Sebastian Raschka , PhD</a></li>
<li><a href="https://sebastianraschka.com/">Sebastian Raschka , LLM Research... | Sebastian Raschka , PhD</a></li>

</ul>
</details>

**Tags**: `#open-weight models`, `#AI benchmarks`, `#model comparison`, `#open source AI`, `#machine learning`

---

<a id="item-tech-news-3"></a>
### [Cloudflare plans full post-quantum services by 2027](https://blog.cloudflare.com/project-quantum-leap/) ⭐️ 8.0/10

Cloudflare announced a plan to make all of its services fully post-quantum by 2027 in an engineering blog post about Project Quantum Leap. The commitment covers the company&\#x27;s internet infrastructure offerings, but it is a vendor roadmap rather than a demonstrated completion of the migration. The announcement, as reflected in the available material, does not detail per-product timelines, specific algorithm choices, or customer compatibility conditions.

hackernews · jupenur · Dec 3, 12:26 · [Discussion](https://news.ycombinator.com/item?id=50744609)

**「Background」** Cloudflare has spent almost a decade pushing the industry toward post-quantum cryptography, and it had previously targeted 2029 for becoming fully post-quantum. Under Project Quantum Leap it has moved that deadline to 2027, citing AI-accelerated research as making the transition more urgent; the 2027 date is an announced plan rather than a completed migration.

**「Deployment impact」** Cloudflare&\#x27;s 2027 target means TLS termination, API clients, and certificate-based integrations that depend on its network will shift to post-quantum key exchange and signatures, so operators should test older clients and pinned-certificate setups before that date. The 2027 goal is a vendor roadmap, not a measured deployment; research cited in the discussion found a theoretical attack on the post-quantum HAWK signature scheme, so adopters should track standardization revisions rather than treat the migration as settled.

**「Community discussion」** Commenters raised skepticism about the framing and the standardization process, with one recommending a critique of how weakened cryptography can enter standards and another asking why post-quantum designs would resist AI-assisted cryptanalysis when they were built against quantum algorithms such as Shor&\#x27;s. Others argued that Cloudflare&\#x27;s move should not become a reason for non-customers to get complacent, stressing that decentralization should remain compatible with security.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.cloudflare.com/project-quantum-leap/">Cloudflare will be fully post-quantum in 2027 | Cloudflare Blog</a></li>
<li><a href="https://www.anthropic.com/research/discovering-cryptographic-weaknesses">Discovering cryptographic weaknesses with Claude \ Anthropic</a></li>
<li><a href="https://www.scientificamerican.com/article/anthropic-ai-challenges-the-math-behind-quantum-safe-encryption/">Anthropic AI reveals major weakness in encryption that ...</a></li>
<li><a href="https://www.nextgov.com/cybersecurity/2026/12/anthropic-research-raises-questions-about-security-post-quantum-encryption/417476/">Anthropic research raises questions about security of post ...</a></li>

</ul>
</details>

**Tags**: `#post-quantum cryptography`, `#Cloudflare`, `#internet security`, `#cryptography`, `#infrastructure`

---

<a id="item-tech-news-4"></a>
### [Bayer&\#x27;s &\#x27;Feed a Bee&\#x27; campaign reportedly fought pollinator protections](https://www.grilled.media/feed-a-bee/) ⭐️ 8.0/10

An investigative report published on the one-person outlet grilled.media alleges that Bayer&\#x27;s &quot;Feed a Bee&quot; campaign functioned as a public-relations front used to oppose bee protections. According to the report as described, the campaign steered attention toward honey bees — which commenters characterize as managed livestock not at risk of extinction — rather than the declining native bee populations that are the actual conservation concern. The item is an allegation-based investigative piece rather than a regulatory finding; the article&\#x27;s outbound links to its evidence and citations were reported broken, so the underlying documentation could not be checked from the page. The report was discussed on Hacker News, though the source item itself carried no additional content.

hackernews · randycupertino · Dec 3, 14:43 · [Discussion](https://news.ycombinator.com/item?id=50746447)

**「Background」** &quot;Feed a Bee&quot; is the public-facing component of Bayer&\#x27;s broader bee health program. A DeSmog report published the same day describes that program as a multi-million-dollar PR effort in which consultants said the bee care campaign helped &quot;combat anti-Ag\[riculture\] laws&quot; in multiple states and cast doubt on evidence about neonicotinoid harms, as pesticide firms sought to stall U.S. regulation. The Wildlife Society reported in 2017 that it was one of 127 &quot;Feed a Bee&quot; partners, taking part in a &quot;Tweet a Bee, Feed a Bee&quot; initiative in which Bayer pledged to plant wildflowers for each tweet using the \#FeedABee hashtag.

**「Impact on state pesticide rules」** The investigation&\#x27;s central consequence is for U.S. state-level pesticide regulation: consultants reportedly described Bayer&\#x27;s bee health program as a tool to &quot;combat anti-Ag\[riculture\] laws&quot; across multiple states, and to cast doubt on evidence linking neonicotinoids to pollinator harm. Bayer disputes this framing, maintaining that neonicotinoids have &quot;minimal environmental impact&quot; and that more than 100 studies found them not harmful to bee colonies when used per label instructions. Readers weighing the report should note its evidence is contested by the company and, per commenters, its citation links are reportedly broken in the published piece.

**「Community discussion」** Commenters focused on the framing rather than disputing the report&\#x27;s specifics: one argued that honey bees are livestock in no danger of extinction and that highlighting them diverts attention from native bee decline, while another called for naming the PR firm behind the campaign and targeting its other clients. A separate commenter noted the article&\#x27;s links appeared broken, preventing readers from reaching its evidence and citations, and another observed that the publication is a one-person, Ghost-hosted outlet founded by a reporter with a mainstream track record — offered as an observation about the growth of niche solo investigative publishing, not as verification of the story.

<details><summary>References</summary>
<ul>
<li><a href="https://www.desmog.com/2026/12/03/revealed-inside-bayer-bee-care-campaign-that-helped-kill-us-environmental-laws/">Revealed: Inside the Bayer ‘Bee Care’ Campaign That Helped ...</a></li>
<li><a href="https://wildlife.org/bayer-and-partners-help-create-pollinator-habitat/">Bayer and partners help create pollinator habitat - The ...</a></li>
<li><a href="https://www.desmog.com/2026/12/03/revealed-inside-bayer-bee-care-campaign-that-helped-kill-us-environmental-laws/">Revealed: Inside the Bayer ‘Bee Care’ Campaign That Helped ...</a></li>
<li><a href="https://news.agropages.com/News/NewsDetail---12583.htm">Bayer Responds to Bee Announcements Regarding Neonicotinoids</a></li>

</ul>
</details>

**Tags**: `#investigative-journalism`, `#corporate-pr`, `#pesticides`, `#bees`, `#regulation`

---

<a id="item-tech-news-5"></a>
### [Cloudflare CEO Urges Urgent Post-Quantum Encryption Migration](https://simonwillison.net/2026/Dec/3/matthew-prince/) ⭐️ 8.0/10

Cloudflare CEO Matthew Prince publicly urged organizations to migrate encrypted systems to post-quantum standards, calling the shift &quot;urgent&quot; and suggesting &quot;post-AI&quot; as a more apt name. He was responding to a joint statement on the transition to post-quantum cryptography from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle. Prince said the companies had been briefed on something he described as &quot;a big deal&quot; but said he could not share all the details yet.

rss · Simon Willison · Dec 3, 05:06

**「Post-quantum migration context」** The joint statement backs faster adoption of NIST&\#x27;s post-quantum cryptography standards, according to OpenAI&\#x27;s published text. Its signatories are Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle. The Guardian framed the statement as urging a switch to advanced encryption amid recent AI discoveries.

**「Migration pressure on encrypted systems」** For organizations running encrypted data in transit or at rest, the practical consequence is a migration deadline driven by &quot;harvest now, decrypt later&quot; risk: adversaries can stockpile ciphertext now and decrypt it once quantum capabilities mature, as Cloudflare and the Cloud Security Alliance both describe. That makes inventorying vulnerable cryptographic components and mapping mitigations a near-term action rather than a future upgrade. The quote provides no timeline or technical specification, so the joint statement and any standards guidance remain the authoritative sources for scope and sequencing.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/joint-statement-post-quantum-cryptography/">Joint statement on transition to post - quantum ... | OpenAI</a></li>
<li><a href="https://www.theguardian.com/technology/2026/dec/03/microsoft-google-apple-anthropic-open-ai-joint-statement-urge-to-switch-to-advanced-encryption">‘No longer a drill’: OpenAI , Anthropic and Microsoft ... | The Guardian</a></li>
<li><a href="https://labs.cloudsecurityalliance.org/research/csa-research-note-pqc-harvest-now-decrypt-later-enterprise-2/">Harvest Now, Decrypt Later: Enterprise PQC Migration Gap</a></li>
<li><a href="https://labs.cloudsecurityalliance.org/research/ai-infrastructure-post-quantum-harvest-now-decrypt-later-v1/">Harvest Now, Decrypt Later: Quantum Risk to AI Infrastructure</a></li>
<li><a href="https://www.cloudflare.com/pqc/">Post-quantum cryptography solutions | PQC compliance | Cloudflare</a></li>

</ul>
</details>

**Tags**: `#post-quantum cryptography`, `#encryption`, `#Cloudflare`, `#AI security`, `#tech industry`

---

<a id="item-tech-news-6"></a>
### [Eight tech firms back NIST post-quantum standards and urge faster migration](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) ⭐️ 8.0/10

Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle issued a joint statement strongly supporting U.S. government guidance that organizations adopt NIST post-quantum cryptography algorithms and accelerate migration, adding that they are working to help organizations and governments implement the change across the internet. The statement follows a December 1 NSA cybersecurity advisory telling national security system operators to speed their PQC transition, beginning with inventories of cryptographic assets, upgrading TLS to 1.3 and enabling compliant cryptographic configurations. Cryptographic engineer Filippo Valsorda characterized the advisory as effectively excluding 256-bit elliptic curves such as P-256 and Ed25519, leaving RSA 3072 and P-384 as transitional only, with ML-DSA and ML-KEM as the migration targets.

telegram · zaihuapd · Dec 3, 04:50

**「Background」** NIST finalized its first post-quantum cryptography standards in 2024, making ML-KEM \(derived from CRYSTALS-Kyber\) and ML-DSA \(derived from CRYSTALS-Dilithium\) the primary algorithms for key establishment and digital signatures. The joint statement follows the NSA&\#x27;s December 1 cybersecurity advisory, which told National Security System operators to begin migrating now rather than waiting for quantum computers to arrive.

**「Impact」** For implementation, the NSA advisory&\#x27;s ordering matters: operators are directed first to inventory cryptographic assets, then upgrade TLS to 1.3 with compliant cipher configurations, before reaching ML-KEM and ML-DSA. Under Filippo Valsorda&\#x27;s reading, 256-bit curves such as P-256 and Ed25519 are excluded as final targets, while RSA 3072 and P-384 are transitional only, so teams planning TLS or signing migrations should not treat those as endpoints. NSS owners, operators, and vendors face the tightest timeline, while the joint statement&\#x27;s endorsement signals that commercial internet services are expected to move in the same direction.

<details><summary>References</summary>
<ul>
<li><a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/">NSA Advises Immediate Transition to Post-Quantum Cryptography ...</a></li>
<li><a href="https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF">Immediate Actions to Push Toward Post-Quantum</a></li>

</ul>
</details>

**Tags**: `#post-quantum cryptography`, `#NIST PQC standards`, `#TLS 1.3`, `#security migration`, `#industry joint statement`

---

<a id="item-tech-news-7"></a>
### [China&\#x27;s MIIT proposes mandatory standard to curb emotional dependency on humanoid robots](https://app.xinhuanet.com/news/article.html?articleId=202612027f09109049264d8aaa8a5003807d8d86) ⭐️ 8.0/10

China&\#x27;s Ministry of Industry and Information Technology \(MIIT\) has opened public comment on a proposed mandatory national ethical standard for humanoid robots. The draft would restrict emotional-companionship functions and prohibit robots from inducing users to form emotional dependency. It covers the full robot lifecycle—data privacy, algorithms, human-robot interaction, social equity, and accountability—and would require robots to continuously identify themselves as machines while powered on, obtain prior explicit user confirmation for intimate physical contact, and offer a one-tap switch to turn off emotional mode. Biometric data would have to be stored encrypted and all data irreversibly erased when the robot is decommissioned. The measure remains a draft open for public comment, not a finalized or effective rule.

telegram · zaihuapd · Dec 3, 13:04

**「Background」** China&\#x27;s mandatory national standards are developed through a public comment stage before they can be finalized and enforced, so the MIIT text is a proposed rule rather than an operative requirement. The proposal also follows wider documented concern about emotional dependence on AI companions, which users of AI chatbots have reported as attachment and overuse.

**「Impact」** If adopted, humanoid robot makers selling in China would need to build persistent self-identification, a consent flow for intimate contact, an emotional-mode kill switch, encrypted biometric storage, and verified data destruction into their products, turning these features into compliance requirements rather than design choices. Because the standard is proposed as mandatory rather than recommended, non-compliant products could face market-access limits, though the comment stage leaves the final provisions subject to change.

<details><summary>References</summary>
<ul>
<li><a href="https://t.me/zaihuapd/45544">在花 科技圈 – Telegram</a></li>
<li><a href="https://jandan.net/p/124484">像是和毒贩做朋友：聊天 机 器 人 的 情 感 陷阱 - 煎蛋</a></li>

</ul>
</details>

**Tags**: `#robotics`, `#AI regulation`, `#humanoid robots`, `#data privacy`, `#AI ethics`

---

<a id="item-tech-news-8"></a>
### [DeepSeek sets L1–L3 tiers for open-weight model risk](https://fe-static.deepseek.com/chat/transparency/a683d4a380e91fbd5582f08ac33b1afc314e51b3d335c5bdf1827cf536498e18.pdf) ⭐️ 8.0/10

DeepSeek published an AI systemic risk management policy summary that evaluates weight open-sourcing separately from web and API services, assigning L1–L3 tiers across four risk domains. All models proposed for open release must be evaluated with service-layer protections disabled. L1 models may have their weights published openly; L2 and above require ethics committee approval. L3 models assessed at or above the frontier level in a relevant domain must also pass a red-line analysis confirming sufficient safety margin between residual risk and the red line, with the basis documented.

telegram · zaihuapd · Dec 3, 14:18

**「Background」** Open-weight releases expose model parameters that users can run and modify locally, outside the developer&\#x27;s service-layer safeguards, so risk assessments for released weights differ from those for hosted web or API products. DeepSeek&\#x27;s policy addresses that distinction by requiring evaluation with service-layer protections switched off and by introducing tiered approval requirements before weights are published.

**「Impact」** For developers and organizations planning to build on DeepSeek&\#x27;s open weights, releases above L1 may face a slower path to publication because they depend on ethics committee approval, and frontier-level L3 releases additionally require a documented red-line analysis with sufficient safety margin. The item summarizes rather than reproduces the full policy, so the specific criteria separating the four risk domains and tier thresholds remain unclear from this account.

**Tags**: `#AI safety`, `#open-weight models`, `#AI governance`, `#DeepSeek`, `#risk management`

---

<a id="item-tech-news-9"></a>
### [Prelude 9B releases a fully open European LLM under Apache 2.0](https://openeurollm.eu/blog/prelude-announcement) ⭐️ 7.0/10

The OpenEuroLLM project released Prelude 9B, a 9B-parameter European language model published under Apache 2.0. The release includes the base model, pre-anneal and post-anneal checkpoints, intermediate checkpoints, the training data, training configuration and code, W&amp;B training logs, and evaluation results; the instruct variant is still pending. The project states the model should not be deployed as a chatbot without further fine-tuning and safety mitigations.

hackernews · magru · Dec 3, 17:32 · [Discussion](https://news.ycombinator.com/item?id=50749376)

**「Background」** OpenEuroLLM is a European initiative building multilingual foundation models, and Prelude is its experimental 9B dense base model, which Hugging Face model repositories describe as training on the Leonardo supercomputer at CINECA with intermediate checkpoints published as the run progressed. The release therefore documents a work-in-progress training effort rather than a finished chatbot: the base model and pre-/post-anneal checkpoints are available while an instruct version is still pending.

**「Impact」** Developers can reuse Prelude&\#x27;s Apache 2.0 base weights, pre-/post-anneal checkpoints, training data, configuration, code, W&amp;B logs, and evaluation artifacts, but the release is a base model: per the project it should not be deployed as a chatbot without further fine-tuning and safety mitigations. The strongest immediate use is therefore reproducible research and downstream fine-tuning, including adaptation for European languages, rather than direct end-user deployment—teams planning a chat product must budget for their own instruction tuning and safety work.

**「Community discussion」** Commenters welcomed the completeness of the release, with one noting that fully open LLMs remain rare. Others questioned whether publishing a model explicitly unsuited for chatbot deployment without safety mitigations enables malicious use, speculated that access to European funding may motivate such projects, and framed the release as a technological-sovereignty signal; one commenter pointed to a public Hugging Face space tracking a planned 32B model&\#x27;s training progress.

<details><summary>References</summary>
<ul>
<li><a href="https://www.openeurollm.eu/prelude">Prelude 9B | OpenEuroLLM</a></li>
<li><a href="https://huggingface.co/openeurollm/prelude/blob/main/README.md">README.md · openeurollm/prelude at main - Hugging Face</a></li>
<li><a href="https://huggingface.co/openeurollm/prelude-base">openeurollm/prelude-base · Hugging Face</a></li>
<li><a href="https://openeurollm.eu/blog/prelude-announcement">Prelude 9 B : the first open model from OpenEuroLLM ... | OpenEuroLLM</a></li>
<li><a href="https://huggingface.co/openeurollm/prelude-base">openeurollm / prelude -base · Hugging Face</a></li>
<li><a href="https://news.ycombinator.com/item?id=50749376">Prelude 9 B open European model | Hacker News</a></li>

</ul>
</details>

**Tags**: `#open-source LLM`, `#model release`, `#training transparency`, `#Europe`, `#Apache 2.0`

---

<a id="item-tech-news-10"></a>
### [Tailscale v1.106 adds post-quantum key exchange to WireGuard mesh](https://tailscale.com/blog/pqc-key-exchange) ⭐️ 7.0/10

Tailscale v1.106 introduces a post-quantum ephemeral key exchange for its WireGuard-based mesh VPN, adding quantum resistance to the session key exchange while leaving some handshake security properties and authentication dependent on classical cryptography. The exchange remains theoretically vulnerable to man-in-the-middle attacks, which the vendor&\#x27;s framing places outside the harvest-now-decrypt-later threat model. The change targets users concerned about future decryption of recorded traffic rather than full quantum resistance across the handshake.

hackernews · tatersolid · Dec 3, 18:29 · [Discussion](https://news.ycombinator.com/item?id=50750276)

**「Background」** Tailscale&\#x27;s mesh VPN is built on WireGuard, whose Noise handshake establishes peer-to-peer tunnels using classical cryptography. Tailscale&\#x27;s v1.106 changelog describes the new handshake as Noise IKhfs and says it adds ephemeral ML-KEM-768 to protect against store-now-decrypt-later attacks; peers on v1.106 or later negotiate the hybrid handshake automatically and fall back to classical handshakes with older clients.

**「Impact」** Users who upgrade both ends of a Tailscale connection to v1.106 get a quantum-resistant ephemeral key exchange for the WireGuard-based tunnel, but authentication and some Noise handshake properties remain dependent on classical cryptography. The community discussion flags the same gap: one commenter notes that even Signal&\#x27;s PQXDH still relies on X25519 for authentication, so operators should treat this as partial post-quantum protection against harvest-now-decrypt-later threats rather than full quantum resistance. Planning should account for further handshake changes as post-quantum authentication is worked out.

**「Community discussion」** Commenters welcomed the deployment while noting its limits: tptacek observed that the result is a quantum-resistant ephemeral key exchange, not quantum resistance across all WireGuard Noise security properties, and that MITM is outside the scope of harvest-now-decrypt-later attacks. thadt said authentication without curves remains an open problem, noting that even Signal&\#x27;s PQXDH relies on X25519 for authentication.

<details><summary>References</summary>
<ul>
<li><a href="https://www.zeniteq.com/news/tailscale-v1-106-3-adds-post-quantum-handshakes-cdv5p1">Tailscale v1.106.3 Adds Post-Quantum Handshakes | Zeniteq</a></li>
<li><a href="https://aicrier.com/post/6bv2fq9wvkq2bg6y95o0">Tailscale v1.106 ships post-quantum key exchange — AICrier</a></li>

</ul>
</details>

**Tags**: `#post-quantum cryptography`, `#WireGuard`, `#Tailscale`, `#network security`, `#key exchange`

---

<a id="item-tech-news-11"></a>
### [NixOS 26.11 Released](https://nixos.org/blog/announcements/2026/nixos-2611/) ⭐️ 7.0/10

NixOS 26.11 has been announced as a major release of the declarative, reproducible Linux distribution. Community discussion of the announcement cites roughly 8,000 packages added, 25,000 updated, and 3,000 removed. No source content was available, so specific features, installer changes, and compatibility details beyond those package counts are not confirmed here.

hackernews · lostmsu · Dec 3, 19:24 · [Discussion](https://news.ycombinator.com/item?id=50751083)

**「Background」** NixOS&\#x27;s defining feature is that the entire system configuration, including installed packages and services, is declared in files that build reproducible system generations, with previous generations retained for rollback at boot. Each numbered release is therefore a coordinated snapshot of the Nix package set rather than an in-place upgrade path, which is why the package churn — around 8,000 additions, 25,000 updates and 3,000 removals — accompanies the version bump.

**「Impact」** NixOS users can test the new release and rely on built-in rollbacks to revert if it breaks their system, but the large package churn means those depending on less common packages should check removal and update status before upgrading.

**「Community Discussion」** Commenters thanked the maintainers, with several describing years of use and citing reproducibility and maintainability as reasons they stay. One user questioned the quality and stability of the roughly 8,000 added and 25,000 updated packages, noting they mostly run standard, well-worn packages in a homelab.

**Tags**: `#NixOS`, `#Linux distribution`, `#declarative configuration`, `#reproducible builds`, `#open source`

---

<a id="item-tech-news-12"></a>
### [Adobe Acrobat Pro 2020 perpetual licenses reportedly stop activating](https://community.adobe.com/questions-9/adobe-acrobat-pro-2020-perpetual-license-won-t-active-since-today-1658778) ⭐️ 7.0/10

Adobe Acrobat Pro 2020 perpetual licenses reportedly stopped activating, and Adobe Support told a customer that &quot;these perpetual licenses are no longer supported,&quot; offering no remedy to restore activation. Adobe had scheduled end of support for Acrobat Pro 2020 on November 30, 2025, and the customer notes that the published notice does not say valid perpetual licenses would be deactivated. The report comes from a single Adobe community post, so it is not confirmed whether the change affects all Acrobat Pro 2020 installations or only some users.

hackernews · JamesHist · Dec 3, 15:40 · [Discussion](https://news.ycombinator.com/item?id=50747415)

**「Background」** Adobe Acrobat Pro 2020 is a perpetual-license release, meaning customers pay once rather than subscribe. Adobe had scheduled end of support for this version on November 30, 2025, per the poster&\#x27;s account. That distinction matters because end of support normally ends updates and technical assistance, not activation of already-valid perpetual licenses.

**「Impact」** Organizations still running Acrobat Pro 2020 perpetual licenses face a continuity risk: if activation fails, Adobe support reportedly offers no remedy, leaving seats unable to be re-activated on new or rebuilt machines. Affected users should inventory installations that depend on fresh activation for this version, because the reported November 30, 2025 end-of-support date does not by itself explain deactivating already-valid perpetual licenses.

**「Community discussion」** Commenters questioned reliance on Adobe&\#x27;s proprietary PDF tools and suggested programmatic PDF libraries instead, while one urged Australian license holders to report the case to the ACCC; others criticized Adobe&\#x27;s licensing practices. The thread reflects user frustration, not verified evidence of how widespread the activation failure is.

<details><summary>References</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=50747415">Adobe Acrobat Pro 2020 perpetual license no longer supported</a></li>
<li><a href="https://blog.techsoup.org/en-us/posts/adobe-acrobat-pro-cutoff-2024">April 2025 Cutoff for New Adobe Acrobat Pro 2020 Licenses</a></li>

</ul>
</details>

**Tags**: `#software licensing`, `#Adobe`, `#perpetual licenses`, `#vendor lock-in`, `#PDF tools`

---

<a id="item-tech-news-13"></a>
### [misa77 claims up to 3x faster decompression than zstd](https://github.com/welcome-to-the-sunny-side/misa77/tree/main) ⭐️ 7.0/10

A Show HN post introduces misa77, a compression algorithm whose author claims decompression up to 3x faster than zstd with better compression ratios. The claims are self-reported, and no source content or independent verification is included in the item; commenters respond with external benchmark links, including daily TurboBench results and testing on real datasets in a ClickHouse pull request. Discussion highlights compression speed as a key weakness: one commenter estimates misa77 compresses at roughly 10 MB/s where zstd -2 reaches about 350 MB/s on lzbench on AMD hardware for a similar ratio.

hackernews · nonadhocproblem · Dec 3, 08:07 · [Discussion](https://news.ycombinator.com/item?id=50742379)

**「Background」** Zstd&\#x27;s design keeps decompression speed roughly constant across compression levels, so its speed-versus-ratio trade-off is tuned on the compression side. That context matters for misa77&\#x27;s claim, since the community rebuttal focuses on compression throughput \(~10 MB/s versus zstd -2 at roughly 350 MB/s on lzbench\) rather than on decompression.

**「Impact」** For teams evaluating misa77, compression throughput is the practical constraint: a commenter reports misa77 encoding at roughly 10 MB/s on lzbench for a ratio comparable to zstd -2, which reaches about 350 MB/s on AMD hardware. That gap matters for write-heavy pipelines and archival workloads, where slow encoding can outweigh fast decompression. Before adopting it, engineers should verify the claims independently through TurboBench&\#x27;s multiplatform benchmark runs and the cited ClickHouse pull-request test on real datasets.

**「Community discussion」** Commenters pointed to independent benchmark and real-dataset testing links rather than confirming the headline claims, and a competing implementer said their own algorithm decompresses up to 6x faster than zstd at roughly the same ratio and compression speed, identifying misa77&\#x27;s compression throughput as the main limitation. Another commenter described recent single- and dual-core speedups to brotli and suggested faster encoders could make its high-compression settings practical, while others asked what misa77 does differently to achieve its results.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/meta/zstd">meta/ zstd : Zstandard - Fast real-time compression algorithm · GitHub</a></li>
<li><a href="https://github.com/powturbo/TurboBench">GitHub - powturbo/ TurboBench : Compression Benchmark · GitHub</a></li>

</ul>
</details>

**Tags**: `#compression`, `#zstd`, `#benchmarking`, `#performance`, `#open-source`

---

<a id="item-tech-news-14"></a>
### [Rex is now available to everyone](https://www.superlogical.com/updates/rex-available-to-everyone) ⭐️ 7.0/10

Superlogical launched Rex, a new terminal product, to general availability, prompting a substantial Hacker News discussion that questions what problem it solves and raises concerns about its closed-source nature.

hackernews · kylebarron · Dec 3, 17:20 · [Discussion](https://news.ycombinator.com/item?id=50749139)

**Tags**: `#terminals`, `#developer tools`, `#product launch`, `#open source`, `#Hacker News`

---

<a id="item-tech-news-15"></a>
### [Shanghai Appeals Court Upholds Prison Terms in First AI Obscenity Case](https://mp.weixin.qq.com/s/4Dc6s7GWG5n-ZUs_Sg4V8g) ⭐️ 7.0/10

Shanghai&\#x27;s First Intermediate People&\#x27;s Court delivered its appellate verdict on the morning of December 3 in China&\#x27;s first criminal obscenity case against AI service providers, convicting two defendants of producing and disseminating obscene material for profit and upholding sentences of four years and one and a half years. The app at issue, Alien Chat \(AC\), is an AI companion chat product where users engaged in large volumes of sexual conversation with AI agents, leading prosecutors to pursue the main developer and operator. A first-instance court in September 2025 had convicted them under the narrower charge of producing obscene material for profit with the same sentences; the appeal changed the charge to include dissemination but left the prison terms unchanged.

telegram · zaihuapd · Dec 3, 10:33

**「Background」** China&\#x27;s criminal law treats producing and disseminating obscene material for profit as related offenses, and the distinction mattered here: the first-instance conviction rested only on production, while the appellate court found the conduct also covered dissemination. The case appears to be the first in which an AI service provider&\#x27;s developers were held criminally liable for obscene content arising from user interactions with AI agents rather than content the developers authored directly.

**「Impact」** Developers of AI companion and chat products in China now face precedent that obscene output arising from user-AI conversations can support criminal liability for the people who build and operate the service, not just for users; the appellate ruling confirms the same prison terms apply even when the charge is broadened to dissemination.

**Tags**: `#AI regulation`, `#AI companion apps`, `#China tech policy`, `#content moderation`, `#developer liability`

---

## Global Chips

<a id="item-chip-news-1"></a>
### [DOJ Subpoenas Nvidia in Chip-Smuggling Probe Tied to Singapore&\#x27;s Megaspeed](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.yahoo.com%2fnews%2fpolitics%2farticles%2fdoj-sent-nvidia-subpoenas-part-180817446.html&amp;c=5805876656668526744&amp;mkt=en-us) ⭐️ 8.0/10

The U.S. Justice Department sent subpoenas to Nvidia in recent weeks as part of its investigation into Megaspeed, a Singapore-based company formerly headed by a person described as an alleged Chinese spy, according to reports. The subpoenas are tied to a probe into China chip smuggling, though the supplied account does not specify their scope, what documents or testimony were sought, or whether Nvidia itself is accused of any violation. No charges, indictments or confirmed legal findings against Nvidia or Megaspeed were disclosed in the source.

rss · Bing News - NVIDIA and China · Dec 3, 10:08

**「Prior Megaspeed scrutiny」** The reported subpoenas follow earlier scrutiny of Megaspeed International, the Singapore-based company at the center of a US smuggling investigation, according to coverage from the prior day and a November 10 report. In that earlier reporting, Nvidia&\#x27;s general counsel intervened in the government probe, questioning whether the Trump administration had played a role in the matter. The new step escalates the inquiry toward Nvidia itself, although the reports do not specify the subpoenas&\#x27; scope or any charges filed.

**「Subpoena scope and Nvidia&\#x27;s exposure」** Nvidia received the subpoenas as a witness and is not the subject of the investigation, according to a person familiar with the matter, so the immediate practical effect is document-production and compliance exposure rather than an allegation against the company. The probe concerns potential U.S. export-control violations involving Singapore-based Megaspeed, a routing that bears on Nvidia&\#x27;s China access because Singapore has served as a transshipment point; the reports do not specify the subpoenas&\#x27; scope or any charges, so the effect on shipments or licensing remains unquantified.

<details><summary>References</summary>
<ul>
<li><a href="https://nypost.com/2026/12/03/business/doj-sent-nvidia-subpoenas-as-part-of-probe-into-china-chip-smuggling-reports/">DOJ sent Nvidia subpoenas as part of probe into China chip ...</a></li>
<li><a href="https://finance.yahoo.com/technology/ai/articles/nvidia-intervened-us-probe-megaspeed-212826572.html?fr=sycsrp_catchall">Nvidia Intervened in US Probe of Megaspeed Chip Smuggling</a></li>
<li><a href="https://www.journalarta.com/en/2026/12/03/justice-department-serves-nvidia-subpoenas-in-megaspeed-export-control-probe/">Justice Department serves Nvidia subpoenas in Megaspeed ...</a></li>
<li><a href="https://www.nbcnews.com/business/corporations/justice-huang-nvidia-subpoenas-megaspeed-rcna612280">Justice Dept. served Nvidia subpoenas related to Megaspeed</a></li>
<li><a href="https://www.lawcommentary.com/articles/doj-subpoenas-nvidia-chip-smuggling-china">DOJ Subpoenas Nvidia in Criminal Investigation Into Chip ...</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#芯片走私`, `#美国司法部`, `#新加坡`

---

<a id="item-chip-news-2"></a>
### [Huang concedes under oath that Nvidia AI chips were likely smuggled](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fthe-latest-senators-condemn-jensen-huangs-behavior-as-he-testifies-publicly-on-nvidia-chip-risks%2far-AA2iMJT7&amp;c=18074030124058648660&amp;mkt=en-us) ⭐️ 7.0/10

NVIDIA CEO Jensen Huang testified publicly under oath before a bipartisan Senate hearing and acknowledged that his company&\#x27;s AI chips have likely been smuggled, according to the supplied report. The account does not specify the hearing date, the senators involved, proposed provisions, or any outcome such as legislation or a vote. It also does not identify which chip models are at issue or where the alleged diversion occurred. The source describes the appearance as Huang&\#x27;s first public sworn testimony since being reinstated as CEO.

rss · Bing News - NVIDIA and China · Dec 3, 11:06

**「Background」** The hearing follows sustained congressional scrutiny of NVIDIA&\#x27;s China ties and of whether advanced AI accelerators reach restricted buyers despite U.S. export controls. The supplied report does not, however, cite a specific earlier rule, licence decision or enforcement action as the trigger for this session, and no tool results were available to verify one.

**「Impact」** The consequence the source actually supports is evidentiary rather than regulatory: a sworn concession from NVIDIA&\#x27;s CEO that smuggling of its AI chips likely occurred gives lawmakers a public statement to cite in any follow-on export-control or enforcement action, though the report details no shipments, licences, penalties or timeline.

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-3"></a>
### [Huang Acknowledges NVIDIA-Chip Computers Diverted to China in Senate Exchange](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.huffpost.com%2fentry%2fhuang-concedes-computers-with-nvidia-chips-are-being-smuggled-into-china_n_6b11a23ee4b022c33b48f523&amp;c=10527884513524100298&amp;mkt=en-us) ⭐️ 7.0/10

NVIDIA CEO Jensen Huang acknowledged that computers containing the company&\#x27;s chips have been improperly diverted into China, and insisted during a heated exchange with Senator Elizabeth Warren that he did not &quot;lie&quot; about the matter. The admission surfaced in a Senate exchange, tying the issue directly to U.S. export-control enforcement on NVIDIA&\#x27;s China business. The supplied excerpt provides no figures, no new policy provisions and no effective dates, so the scale of the diversion and any resulting licensing or enforcement action remain undisclosed.

rss · Bing News - NVIDIA and China · Dec 3, 09:07

**「Background」** The hearing before the Senate Banking Committee put Huang under oath on questions about where NVIDIA&\#x27;s AI chips end up, and Senator Elizabeth Warren&\#x27;s accusation of lying hinged on an earlier Bloomberg interview. The Guardian&\#x27;s December 3, 2026 report on the testimony states that in that interview Huang claimed NVIDIA saw no evidence of chip smuggling or diversion of chips to China, a position now at odds with his concession that computers with NVIDIA chips were improperly diverted there. The supplied material does not identify which chip models or systems were diverted, nor any new export-control or licensing action resulting from the hearing.

**「Impact」** The acknowledgment places NVIDIA&\#x27;s China compliance record under direct Senate scrutiny, which could increase congressional pressure over how systems built on NVIDIA chips reach Chinese buyers and raise the risk of tighter licensing or enforcement conditions on future shipments; the excerpt does not indicate any specific new restriction or licence decision.

<details><summary>References</summary>
<ul>
<li><a href="https://www.theguardian.com/technology/2026/dec/03/jensen-huang-testimony-nvidia-china">Jensen Huang accused of having ‘sold out’ US during... | The Guardian</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-4"></a>
### [US senators accuse Nvidia&\#x27;s Jensen Huang of lying over China chip access](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.usatoday.com%2fstory%2fnews%2fpolitics%2f2026%2f12%2f03%2fjensen-huang-senate-grilling-takeaways%2f93073167007%2f&amp;c=10581087218918710014&amp;mkt=en-us) ⭐️ 7.0/10

Bipartisan US senators accused NVIDIA CEO Jensen Huang of dishonesty during a congressional appearance and vowed to continue investigating how advanced computing chips reached China. According to the supplied account, lawmakers from both parties called Huang a liar and committed to further scrutiny of the routes by which cutting-edge chips ended up in China. The source does not name the senators involved, specify the allegations or supporting evidence, identify any chip model or export pathway, or describe any new policy provision, licence action or effective date.

rss · Bing News - NVIDIA and China · Dec 3, 13:00

**「Background」** The senators&\#x27; accusations followed a Senate Banking Committee hearing at which Jensen Huang testified about Nvidia&\#x27;s chip sales and AI export controls \(tool-2-3, tool-2-1\). Reporting ahead of the session framed the appearance around China questions and Huang&\#x27;s relationship with Alice Huang, described as a reported Chinese spy \(tool-2-1, tool-2-2\). The supplied source does not specify which chips are at issue, when they reached China, or what investigation the senators are promising.

**「Impact」** The pledge of continued investigation keeps NVIDIA&\#x27;s China business under congressional scrutiny beyond the hearing itself, but the supplied source gives no timetable for further action, no specific licensing change, and no confirmed finding that any particular shipment violated export controls.

<details><summary>References</summary>
<ul>
<li><a href="https://apnews.com/live/jensen-huang-nvidia-congress-news-updates-12-3-2026">Live updates: Nvidia CEO Jensen Huang testifies before ...</a></li>
<li><a href="https://www.cnbc.com/2026/12/03/nvidia-ceo-jensen-huang-testimony-live-updates.html">Nvidia CEO Jensen Huang Senate testimony recap</a></li>
<li><a href="https://time.com/article/2026/12/03/jensen-huang-hearing-highlights-takeaways/">Jensen Huang Testimony: Highlights From a Blockbuster Hearing</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-5"></a>
### [NVIDIA&\#x27;s Huang Tells Senators He Suspects Chip Systems Smuggled Into China](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.techrepublic.com%2farticle%2fnews-nvidia-senate-chip-smuggling-apac-china%2f&amp;c=18171254993908020613&amp;mkt=en-us) ⭐️ 7.0/10

NVIDIA CEO Jensen Huang told U.S. senators that he believes computers built with NVIDIA chips have been smuggled into China, according to TechRepublic&\#x27;s account. The report presents this as a suspicion rather than a confirmed finding, and it provides no figures on the volume of affected hardware, no identification of the specific export-control provisions allegedly circumvented, no dates, and no official response from NVIDIA, the Commerce Department or any senator. The article&\#x27;s stated purpose is practical guidance for IT buyers on what they can verify with suppliers.

rss · Bing News - NVIDIA and China · Dec 3, 10:50

**「Background」** The remarks follow Huang&\#x27;s closed-door House interview and his Dec. 3, 2026 appearance before the Senate Banking Committee, where lawmakers pressed him on when he learned of chip smuggling; the New York Post reported that his account shifted between the two sessions. The focus on enforcement rather than new licensing terms follows earlier scrutiny of NVIDIA&\#x27;s China sales, including a CNBC report on a Chinese satellite&\#x27;s AI trained on NVIDIA chips that Iran later used in an attack on the U.S.

**「Impact」** The account shifts the enforcement question toward complete systems containing NVIDIA chips rather than chips alone, which is the level at which buyers would have to trace hardware provenance with suppliers; the report does not establish any rule change, licence decision or measured shipment volume, so the effect on NVIDIA&\#x27;s China access remains unquantified.

<details><summary>References</summary>
<ul>
<li><a href="https://nypost.com/2026/12/03/us-news/jensen-huang-changes-his-story-at-senate-hearing-concedes-nvidia-chip-smuggling/">Jensen Huang changes his story at Senate hearing, concedes Nvidia ...</a></li>
<li><a href="https://www.cnbc.com/2026/12/01/jensen-huang-had-willful-blindness-on-chips-and-national-security-gop-rep-says-after-nvidia-ceo-testimony.html">Nvidia CEO Jensen Huang willfully blind in testimony</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-6"></a>
### [US rules reportedly curb Chinese remote access to Nvidia compute](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fhow-the-us-crackdown-on-china-is-reshaping-the-market-for-nvidia-s-chips%2far-AA2iNBbA&amp;c=168685496339821539&amp;mkt=en-us) ⭐️ 7.0/10

New U.S. export-control rules reportedly restrict Chinese companies&\#x27; remote access to advanced Nvidia computing power, according to a one-line account carried in Bing News&\#x27;s NVIDIA and China feed. The available source does not specify the rule&\#x27;s provisions, scope, effective date or issuing agency, nor which Nvidia products or access arrangements are covered. It also gives no Nvidia response, no revenue-exposure estimate and no indication whether the measure is proposed, interim or already in force. The report should therefore be treated as an unconfirmed account of a policy change rather than a restriction with defined terms.

rss · Bing News - NVIDIA and China · Dec 3, 06:48

**「Prior export-control context」** The new restriction follows an earlier US tightening of rules on remote access to advanced computing: as of late November 2026, Nvidia chip sellers were already seeking new buyers for advanced AI hardware after that step, according to CNBC sourcing. The Trump administration then issued rules aimed at cutting off indirect Chinese access to advanced US chips and servers, targeting a route in which computing power was supplied to Chinese companies via chips housed in Southeast Asian data centers, including facilities in Malaysia. Lawmakers have continued to press for tougher AI chip rules, and reporting cited in connection with that push found US companies were building 63 AI computing hubs outside the US as of 2025.

**「Remote-access rule closes overseas cloud workaround」** The practical effect falls on Chinese companies that rent advanced Nvidia compute hosted in overseas data centres rather than buying chips directly: under the new rule, that remote route becomes a restricted channel, narrowing the workaround left open while direct shipments of advanced chips to China remain controlled, as CNBC reported in November. Because this is a licensing and access restriction rather than a change in what Nvidia is permitted to sell, its reach depends on provisions and an effective date that the one-line source does not specify.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/economy/2026/11/20/us-lawmakers-push-for-tougher-ai-chip-rules-amid-china-export-crackdown">US lawmakers push for tougher AI chip rules amid China ... | Al Jazeera</a></li>
<li><a href="https://www.cnbc.com/2026/11/25/nvidia-china-ai-chip-remote-access.html">Nvidia sellers seek buyers after U . S . China AI rule : Sources</a></li>
<li><a href="https://apnews.com/article/nvidia-export-controls-chips-china-remote-access-60f868d3bb430b85a8657b27d421096e">Trump administration moves to restrict China from indirect access to...</a></li>
<li><a href="https://www.cnbc.com/2026/11/17/nvidia-china-cloud-ai-chip-access.html">Nvidia warns chip buyers of legal risks tied to China access ...</a></li>
<li><a href="https://www.cnbc.com/2026/12/03/nvidia-china-chip-access-rules.html">Nvidia China chip access rules reshape AI market - CNBC</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#中美芯片合作`

---

<a id="item-chip-news-7"></a>
### [China’s Tech Giants Are Shifting Nvidia Budgets to Local Chips. SK Hynix Has a Problem](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdfe10a46a88ebb9407288fbdb2&amp;url=https%3a%2f%2ffinance.yahoo.com%2ftechnology%2farticles%2fchina-tech-giants-shifting-nvidia-115027401.html&amp;c=15680115326900048184&amp;mkt=en-us) ⭐️ 7.0/10

Reuters reports that Tencent, Alibaba and ByteDance are reallocating part of their 2027 NVIDIA budgets to Chinese chipmakers, while the item also notes NVIDIA&\#x27;s significance as SK hynix&\#x27;s largest customer.

rss · Bing News - China chip policy · Dec 3, 03:50

**Tags**: `#英伟达`, `#国产芯片`, `#对华出口管制`, `#AI 算力`, `#供应链`

---

<a id="item-chip-news-8"></a>
### [U.S. rules reportedly curb Chinese firms&\#x27; remote access to Nvidia compute](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdfe10a46a88ebb9407288fbdb2&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fmoney%2fmarkets%2fhow-the-us-crackdown-on-china-is-reshaping-the-market-for-nvidia-s-chips%2far-AA2iNBbA&amp;c=14978726307996647707&amp;mkt=en-us) ⭐️ 7.0/10

Reports indicate that new U.S. export-control rules restrict Chinese companies from remotely accessing advanced Nvidia computing power. The source account does not specify the scope, thresholds, named companies or effective date of the measure, so its precise coverage remains unconfirmed. The reported step tightens the export-control environment around AI chips beyond controls on physical shipments, affecting Nvidia&\#x27;s China business and Chinese buyers&\#x27; access to foreign AI compute.

rss · Bing News - China chip policy · Dec 3, 06:48

**「Background」** Al Jazeera reported on November 20 that Washington had already imposed new rules restricting remote access to advanced US AI chips, while US lawmakers argued that further regulation was needed to protect advanced AI chips once they leave the country. CNBC reported on November 25 that the tightened remote-access rule targets certain overseas data-center arrangements that supply large amounts of advanced computing to China-linked entities, and that Nvidia chip sellers were already seeking new buyers as a result. The New York Times reported on December 3 that the enforcement concern is that prior export controls had been bypassed through smuggling and by offering Chinese companies remote access to data centers built with Nvidia chips in countries not subject to export controls, such as those built by Megaspeed.

**「Impact」** If enforced as reported, the restriction would close a route by which Chinese firms could obtain advanced Nvidia compute without importing hardware — remote use of overseas data-centre capacity — pushing those buyers toward domestic accelerators or alternative supply arrangements. Because the scope and effective date are not provided, the practical effect on shipments, licensing and domestic substitution cannot yet be quantified.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/economy/2026/11/20/us-lawmakers-push-for-tougher-ai-chip-rules-amid-china-export-crackdown">US lawmakers push for tougher AI chip rules amid China export ...</a></li>
<li><a href="https://www.cnbc.com/2026/11/25/nvidia-china-ai-chip-remote-access.html">Nvidia sellers seek buyers after U . S . China AI rule : Sources</a></li>
<li><a href="https://www.nytimes.com/2026/12/03/us/politics/nvidia-china-ai-huang.html">Nvidia Scandal Prompts Focus on How Best to Counter China on A.I.</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#中美芯片合作`

---

<a id="item-chip-news-9"></a>
### [Tencent, Alibaba, ByteDance said to shift 2027 compute budgets to domestic chips; DeepSeek advances Ascend software](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdfb1304a4b90bc7b6f1008ea03&amp;url=https%3a%2f%2fwww.sohu.com%2fa%2f1109990848_361833&amp;c=6649308098641740113&amp;mkt=en-us) ⭐️ 7.0/10

Tencent, Alibaba and ByteDance are reportedly revising their 2027 compute procurement plans, moving part of the budget previously intended for purchasing and leasing NVIDIA chips and related compute services toward domestic Chinese suppliers, according to Reuters reporting summarized by the Sohu article. The report cites no exact figures and describes plans rather than signed contracts; no company has confirmed the shift on the record in the supplied text. Separately, DeepSeek is pushing software-ecosystem work around Huawei&\#x27;s Ascend chips, including open-source code, aimed at making domestic AI compute more usable. The article presents both developments as evidence that domestic chips are gaining demand and that the surrounding software stack is filling out, but details beyond Tencent&\#x27;s original plan are truncated in the excerpt.

rss · Bing News - China domestic chips · Dec 3, 13:08

**「Background」** The reported procurement shift follows an earlier phase in which Chinese internet platforms bought and rented NVIDIA accelerators, and DeepSeek&\#x27;s Ascend work builds on its prior effort to run its models on domestic hardware rather than CUDA-based stacks. The source itself provides no detail on earlier contracts, licence terms or timelines, so the reallocation of 2027 budgets remains a reported plan rather than a completed purchase.

**「Impact」** If the reported 2027 budget shift proceeds, it would reduce the share of Chinese hyperscaler spending flowing to NVIDIA for training and inference capacity and redirect it to domestic chip vendors, a change that would only show up in procurements from 2027 rather than in current shipments. The DeepSeek Ascend software work matters because domestic chips depend on tooling and frameworks as much as on silicon; open-sourcing such code lowers the integration cost for buyers weighing Ascend-based clusters. The article does not quantify how much budget is moving, so the scale of the effect on either NVIDIA&\#x27;s China revenue or domestic vendor orders remains unconfirmed.

**Tags**: `#国产芯片`, `#AI 算力`, `#英伟达`, `#中美芯片合作`, `#算力采购`

---

<a id="item-chip-news-10"></a>
### [MiniMax M4 pairs 2.74T total parameters with 66B active per token](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdfb1304a4b90bc7b6f1008ea03&amp;url=https%3a%2f%2fnews.qq.com%2frain%2fa%2f20261204A00M6300&amp;c=3339414637218837671&amp;mkt=en-us) ⭐️ 7.0/10

MiniMax&\#x27;s latest flagship model, M4, reportedly carries 2.74 trillion total parameters while activating 66 billion per token, an architecture the company is pursuing to offset constrained access to high-end NVIDIA chips in China. The source frames this as a deliberate choice: rather than shrinking model scale or slowing iteration as compute and memory resources tighten, MiniMax is betting on architectural efficiency to counter the hardware barrier. The supplied excerpt is truncated and provides no benchmark results, deployment details, confirmed production metrics, or named domestic chip partners, so the parameter figures remain reported specifications rather than measured performance. It also does not state which domestic chips M4 runs on, nor whether the model has been released or only announced.

rss · Bing News - China domestic chips · Dec 3, 02:23

**「Background」** MiniMax&\#x27;s M4 is presented as the successor flagship in its model line, with the current coverage specifying a 2.74-trillion-parameter mixture-of-experts design that activates 66 billion parameters per token, a one-million-token context window, and the MSA2 architecture plus MFlashKV technology intended to reduce reliance on HBM. MiniMax also lists API pricing of $0.80 per million input tokens and $3.10 per million output tokens, and reports describe claimed serving on Huawei&\#x27;s Ascend chips. Those Ascend speed claims remain untested because MiniMax has not yet released the promised open weights.

**「Impact」** The practical constraint is memory and serving capacity rather than raw compute: MiniMax&\#x27;s own description of M4 puts total parameters at 2.74 trillion but active parameters at only 66 billion per token, so each token&\#x27;s compute load tracks the 66B figure while the full weights still must be stored and streamed. That means domestic-chip deployments depend on whether a given accelerator and its memory can hold or page the full checkpoint at acceptable batch sizes — a point the supplied material leaves unresolved, since it reports no benchmark, throughput or confirmed production-deployment figures for domestic hardware.

<details><summary>References</summary>
<ul>
<li><a href="https://startupfortune.com/minimax-launches-274-trillion-parameter-m4-and-says-it-needs-less-hbm/">MiniMax launches 2.74 trillion parameter M4 and says it needs ...</a></li>
<li><a href="https://finance.biggo.com/news/a330c672-3264-4cff-b339-0b2633dfe7b0">MiniMax Releases M4 Model: 2.74 Trillion Parameters, Focused ...</a></li>
<li><a href="https://www.minimax.io/blog/m4">MiniMax M 4 : The Intelligence Frontier Under Compute Constraints...</a></li>

</ul>
</details>

**Tags**: `#国产芯片`, `#AI 算力`, `#大模型`, `#英伟达`, `#算力效率`

---

<a id="item-chip-news-11"></a>
### [中国AI企业以工作站GPU组集群，预算转向国产芯片](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdfb1304a4b90bc7b6f1008ea03&amp;url=https%3a%2f%2ffinance.eastmoney.com%2fa%2f202612033946726732.html&amp;c=8240873787160188832&amp;mkt=en-us) ⭐️ 7.0/10

据财闻海外资讯12月3日援引首尔经济日报报道，由于英伟达最先进AI芯片进口受阻，中国AI企业开始大量采购用于高性能工作站的PC图形处理器，将数百张此类GPU组合成集群，用于开发和运行AI模型；报道称这类非AI服务器专用芯片在集群规模下的能力&quot;几乎可与服务器级芯片媲美&quot;。报道同时称，这些企业正在调整预算，加大对国产芯片的投入。报道未披露具体采购数量、买方名称、GPU型号或实测性能数据。

rss · Bing News - China domestic chips · Dec 3, 12:11

**「背景」** 这一转向的直接前提是英伟达最先进AI芯片对华进口渠道已被封锁，使企业无法按原计划采购服务器级AI加速器。此前企业依赖的正是这类服务器级产品来构建训练与推理集群，如今只能在受限的产品谱系之外寻找替代算力来源。

**「影响」** 若这一做法形成规模，短期内中国AI算力的增量将更多来自工作站/PC级GPU的并联堆叠，而非服务器级AI加速器，这意味着单位算力的互联带宽、能效与运维成本可能不同于原有方案；报道未给出可验证的性能对比。同时，预算向国产芯片倾斜的具体金额与采购时间表均未披露，因此国产替代的实际落地节奏仍不确定。

**Tags**: `#对华出口管制`, `#英伟达`, `#国产芯片`, `#AI 算力`, `#工作站GPU`

---

<a id="item-chip-news-12"></a>
### [Jensen Huang pressed at Senate hearing over AI chip smuggling to China](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.yahoo.com%2fnews%2fpolitics%2farticles%2fjensen-huang-says-ai-chips-201202712.html&amp;c=5507023863814969799&amp;mkt=en-us) ⭐️ 6.0/10

NVIDIA CEO Jensen Huang reportedly faced an intense grilling from US lawmakers at a Senate hearing over AI chips smuggled into China, national security concerns, and a personal allegation involving an extramarital affair with a woman described as an alleged Chinese spy, according to a brief news summary. The supplied account does not name the committee, specify the hearing date, quantify any smuggling, or describe particular policy provisions under discussion. It likewise does not include NVIDIA&\#x27;s response or any statement from Huang beyond the reported exchange with lawmakers. Because the source is headline-level, any concrete outcome—such as new licensing conditions, enforcement action or export-control changes—remains unconfirmed.

rss · Bing News - NVIDIA and China · Dec 3, 13:15

**「Background」** The Senate banking committee hearing was Huang&\#x27;s first public testimony since he was reinstated as Nvidia&\#x27;s CEO, The Guardian reported. It followed a closed-door meeting with House members two days earlier, on Tuesday, where Huang delivered largely similar prepared remarks, with the Senate appearance adding notable new elements, according to NPR. Questioning centered on chip smuggling and national security; Huang conceded that advanced AI chips are being smuggled to China while denying any knowledge of Chinese espionage, per US officials cited by ABC.

**「Nvidia&\#x27;s defense narrows to the A800」** Nvidia&\#x27;s response narrows its practical exposure to the A800, a chip the company told CNBC it has not sold since 2023, the year it was placed under export controls, and it said those China deliveries complied with US sanctions. That defense does not explain how A800 units reached China after controls took effect, and the Senate hearing, titled &quot;Protecting America&\#x27;s AI Advantage: Oversight of U.S. Export Controls,&quot; keeps enforcement and licensing scrutiny focused on Nvidia&\#x27;s China shipments rather than on any newly announced rule change.

<details><summary>References</summary>
<ul>
<li><a href="https://www.abc.net.au/news/2026-12-03/nvidia-jensen-huang-china-risk-testimony-house-china-affair/107454714">Nvidia CEO Jensen Huang concedes AI chips being smuggled to...</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/03/nvidia-ceo-jensen-huang-senate-committee-affair-alleged-chinese-spy-ai-donald-trump-us-politics-latest-news-updates">Jensen Huang says he believes Nvidia chips are smuggled as...</a></li>
<li><a href="https://www.npr.org/2026/12/03/nx-s1-6058837/nvidia-jensen-huang-senate-hearing">Nvidia CEO Jensen Huang testifies to Senate committee : NPR</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/03/nvidia-ceo-jensen-huang-senate-committee-affair-alleged-chinese-spy-ai-donald-trump-us-politics-latest-news-updates">Jensen Huang says he believes Nvidia chips are smuggled as...</a></li>
<li><a href="https://edition.cnn.com/2026/12/03/politics/live-news/nvidia-jensen-huang-congress-testimony">Jensen Huang grilled by lawmakers in hearing : Live updates</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#中美芯片合作`

---

<a id="item-chip-news-13"></a>
### [NVIDIA CEO Jensen Huang testifies before US Senate committee](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fwhat-to-know-about-nvidia-its-chips-and-us-export-policy%2far-AA2iOp43&amp;c=2768853433386276136&amp;mkt=en-us) ⭐️ 5.0/10

NVIDIA CEO Jensen Huang testified before a Senate committee on Thursday, according to a brief item framed as an explainer on the company&\#x27;s chips and US export policy. The source provides no details of his testimony, no product names, no policy provisions, no figures and no effective dates, so what was said and whether any export rule or licensing arrangement will change remain unconfirmed. Whether the appearance addressed specific conditions on NVIDIA&\#x27;s China sales cannot be determined from the available account.

rss · Bing News - NVIDIA and China · Dec 3, 12:39

**「Background」** NVIDIA CEO Jensen Huang appeared before the Senate Banking Committee on December 3, 2026, a hearing whose stated scope covered AI chip export controls and China-related questions, according to advance coverage of the session. Coverage of the appearance also indicated Huang planned to say he was elevating NVIDIA&\#x27;s chief security officer to report directly to him, alongside strengthened physical and cybersecurity policies. The source item itself confirms only that Huang testified before a Senate committee on Thursday, without testimony details or specific policy provisions.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/03/nvidia-ceo-jensen-huang-testimony-live-updates.html">Nvidia CEO Jensen Huang Senate testimony recap</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/03/nvidia-ceo-jensen-huang-senate-committee-affair-alleged-chinese-spy-ai-donald-trump-us-politics-latest-news-updates">Jensen Huang says he believes Nvidia chips are... | The Guardian</a></li>
<li><a href="https://www.npr.org/2026/12/03/nx-s1-6058837/nvidia-jensen-huang-senate-hearing">Nvidia CEO Jensen Huang testifies to Senate committee : NPR</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#AI 算力`, `#美国政策`

---

<a id="item-chip-news-14"></a>
### [Nvidia&\#x27;s Huang tells Senate panel AI chip destination tracking is hard](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.mercurynews.com%2f2026%2f12%2f03%2fai-embattled-nvidia-ceo-jensen-huang-senate%2f&amp;c=7686626527503464578&amp;mkt=en-us) ⭐️ 5.0/10

NVIDIA CEO Jensen Huang told a Senate committee during a three-hour appearance that it is difficult to track where AI chips ultimately end up, according to the Mercury News report. The testimony highlights enforcement gaps relevant to U.S. export controls on advanced AI chips, but the available account does not specify any new policy provisions, licensing decisions, effective dates or shipment figures. The source describes Huang answering, and at times evading, questions from committee members; no committee action or regulatory change was reported in the supplied content.

rss · Bing News - NVIDIA and China · Dec 3, 13:15

**「Hearing context」** Huang appeared before the Senate Banking, Housing, and Urban Affairs Committee in an open hearing titled &quot;Protecting America&\#x27;s AI Advantage: Oversight of U.S. Export Controls,&quot; where he was the sole listed witness. In written testimony submitted for the December 3 session, Huang said NVIDIA maintains legal and finance teams focused on export controls that evaluate potential sales, conduct due diligence and identify red flags.

**「Impact」** Because the supplied report contains no new rule, licence decision or commitment, the practical effect on NVIDIA&\#x27;s China shipments and licensing remains unresolved on this evidence; Huang&\#x27;s stated difficulty in tracing end users points to the verification problem that export-control enforcement depends on, without indicating any change to what NVIDIA is permitted to sell.

<details><summary>References</summary>
<ul>
<li><a href="https://www.banking.senate.gov/imo/media/doc/huang_testimony_12-3-26.pdf">December 3, 2026 - banking.senate.gov</a></li>
<li><a href="https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls">hearing | Hearings | United States Committee on Banking ...</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#AI 算力`

---

<a id="item-chip-news-15"></a>
### [Huang&\#x27;s China testimony contrasted with past remarks](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdf24214684ae27553bbb6eacc5&amp;url=https%3a%2f%2fwww.msn.com%2fen-us%2fnews%2fother%2fhuangs-testimony-contrasts-with-past-remarks-on-china-and-chips%2far-AA2iJsBd&amp;c=12193478882076124969&amp;mkt=en-us) ⭐️ 5.0/10

A Bing News/MSN report compares NVIDIA CEO Jensen Huang&\#x27;s latest testimony on China, chip smuggling and U.S. national security with his earlier public statements. The supplied excerpt provides no testimony excerpts, dates, policy provisions or figures, so the substance of the new testimony and any shift in Huang&\#x27;s position cannot be confirmed from the available material. What the piece establishes is only that Huang&\#x27;s current remarks are being set against his past comments on NVIDIA&\#x27;s China business and export controls; no new licence, shipment or regulatory action is reported.

rss · Bing News - NVIDIA and China · Dec 3, 05:25

**「Background」** NVIDIA CEO Jensen Huang has previously argued that selling Nvidia chips as widely as possible would keep Chinese competitors from gaining an edge — a position cited in coverage of his December 3, 2026 testimony before the Senate Banking Committee, where he also said he believes Nvidia chips are being smuggled inside computers. The item frames that earlier argument against his current testimony on China, chip smuggling and U.S. national security; the supplied excerpt provides no specific testimony excerpts, policy provisions or figures, so the substance of the contrast cannot be confirmed from the available text.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cbsnews.com/news/jensen-huang-testimony-nvidia-house-foreign-affairs-megaspeed-china/">Jensen Huang &#x27;s testimony showed &quot;willful blindness...&quot; - CBS News</a></li>
<li><a href="https://www.theguardian.com/us-news/live/2026/dec/03/nvidia-ceo-jensen-huang-senate-committee-affair-alleged-chinese-spy-ai-donald-trump-us-politics-latest-news-updates">Jensen Huang says he believes Nvidia chips are smuggled as...</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#对华出口管制`, `#中美芯片合作`, `#AI 算力`

---

<a id="item-chip-news-16"></a>
### [China AI chip market roiled as US tightens semiconductor export controls](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdfe10a46a88ebb9407288fbdb2&amp;url=https%3a%2f%2fwww.msn.com%2fen-xl%2fmoney%2fgeneral%2fchina-s-ai-chip-market-in-turmoil-after-us-export-controls-tighten%2far-AA2iNEnS&amp;c=2944827394805444976&amp;mkt=en-us) ⭐️ 5.0/10

China&\#x27;s AI chip market has been thrown into turmoil after the United States sharply tightened its semiconductor export controls on China, according to a report that links the escalation to an unspecified scandal. The available source content does not specify the new control provisions, effective dates, affected companies, or any shipment, capacity or performance figures, so the scope of the tightening cannot be verified from the supplied material. It also does not state which chips, customers or transactions are now permitted, restricted or subject to licensing, nor whether any US or Chinese vendor has adjusted China-bound shipments.

rss · Bing News - China chip policy · Dec 3, 07:32

**「Background」** The tightening follows a scandal involving Nvidia and CEO Jensen Huang that CNBC reported in November 2026 had revived pressure from policymakers for further restrictions on China&\#x27;s access to advanced AI chips, including fresh scrutiny of offshore data-center hubs that supply restricted chips to Chinese customers. Reporting and lawmakers have also focused on the Trump administration&\#x27;s decision the previous December to allow Nvidia&\#x27;s H200 AI chip to be legally shipped to China — a licensing allowance now under challenge. Early-December reporting further described continued Chinese access to advanced US AI chips through smuggling, leasing and stockpiling despite existing controls.

**「Impact」** With no rule text, effective date or named affected products in the source, the concrete effect on export licensing, AI chip shipments to China and domestic substitution cannot yet be established; confirming it would require the published control terms and vendor statements on China deliveries.

<details><summary>References</summary>
<ul>
<li><a href="https://www.theguardian.com/world/2026/dec/02/how-china-smuggles-in-banned-ai-chips-nvidia-us-export-controls">Smuggling, leasing and stockpiling: how China sneaks in banned AI ...</a></li>
<li><a href="https://www.cnbc.com/2026/11/12/nvidia-trump-jensen-chip-export-controls-china-xi-.html">Nvidia fallout revives push for chip curbs ahead of China summit</a></li>
<li><a href="https://www.yahoo.com/news/politics/articles/lawmakers-set-grill-nvidia-general-110321159.html">Nvidia lawyer&#x27;s comments show no one oversaw export controls , US ...</a></li>

</ul>
</details>

**Tags**: `#对华出口管制`, `#AI 算力`, `#国产芯片`, `#半导体供应链`

---

<a id="item-chip-news-17"></a>
### [Nomura/Fitch Greater China chip orders signal strong 2027 export start](http://www.bing.com/news/apiclick.aspx?ref=FexRss&amp;aid=&amp;tid=6b11dfdfe10a46a88ebb9407288fbdb2&amp;url=https%3a%2f%2fcryptobriefing.com%2ffitch-semiconductor-orders-greater-china-2027%2f&amp;c=8603171728535404952&amp;mkt=en-us) ⭐️ 5.0/10

A brief analyst commentary links rising semiconductor orders in Greater China to a strong start for 2027 chip exports, citing growing AI spending and tightening US export controls. Attribution is inconsistent: the item title credits Nomura, while the source content credits Fitch for the same assessment. No order volumes, revenue figures, named customers, product or process details, or specific policy provisions were supplied, so the claim should be read as an unsourced analyst view rather than measured demand data.

rss · Bing News - China chip policy · Dec 3, 04:14

**「Background」** Nomura&\#x27;s read follows an earlier demand signal in Greater China: Horizon coverage noted that large-scale AI supernode tenders pointed to growing demand for domestic computing capacity, with demand preceding technology selection. The current item supplies no order volumes, customer names or policy provisions, and its attribution is inconsistent — the title credits Nomura while the source text credits Fitch — so the 2027 forecast should be read as an analyst view rather than a measured booking figure.

<details><summary>References</summary>
<ul>
<li><a href="https://www.zerohedge.com/markets/chinas-tech-giants-redirect-2027-chip-budgets-home-deepseek-proves-huawei-can-pay-bills">China &#x27;s Tech Giants Redirect 2027 Chip Budgets Home... | ZeroHedge</a></li>

</ul>
</details>

**Tags**: `#对华出口管制`, `#AI 算力`, `#国产芯片`, `#半导体需求`

---

<a id="item-chip-news-18"></a>
### [NVIDIA’s Sam Stanwyck: Super Intelligence, Simulation and Error-Correction Breakthroughs Accelerate the Quantum Timeline](https://blogs.nvidia.com/blog/gtc-washington-dc-2026-sam-stanwyck-quantum/) ⭐️ 5.0/10

NVIDIA&\#x27;s quantum product director outlined at GTC Washington how accelerated computing is speeding quantum hardware development and reducing application resource needs.

rss · NVIDIA Newsroom · Dec 3, 17:43

**Tags**: `#英伟达`, `#AI 算力`, `#量子计算`, `#加速计算`

---

<a id="item-chip-news-19"></a>
### [Jingbei Tongyu Pitches Distribution-Plus-Manufacturing Supply Chain Model](https://www.eetimes.com/jingbei-tongyu-integrated-supply-chain-for-the-global-electronics-industry/) ⭐️ 4.0/10

Jingbei Tongyu used an interview at electronica Munich 2026 to present its integrated &quot;distribution + manufacturing&quot; model as a way to build a more resilient global electronic component supply chain. The item, published by EE Times, is a short promotional interview teaser whose substance is an embedded video placeholder; it names no products, process nodes, capacity or shipment figures, customers, or policy provisions. No specific commitments, agreements or shipped capabilities are stated, so the model remains a vendor characterization rather than a verified capability.

rss · EE Times · Dec 3, 13:51

**「Context」** The page describes the interview as taking place at electronica Munich 2026, the Munich trade fair where component suppliers and distributors typically present their offerings. The supplied content does not identify a prior product generation, earlier partnership, or previous capacity milestone behind Jingbei Tongyu&\#x27;s model.

**Tags**: `#供应链`, `#电子元件分销`, `#国产芯片`, `#AI 算力`

---

<a id="item-chip-news-20"></a>
### [DOE&\#x27;s Genesis Mission marks first year with NVIDIA hardware](https://blogs.nvidia.com/blog/doe-genesis-mission-gtc-dc-26/) ⭐️ 4.0/10

The U.S. Department of Energy&\#x27;s Genesis Mission has moved from an executive order to &quot;hundreds of projects&quot; spanning fusion energy and critical minerals within one year, according to a NVIDIA blog post summarizing a GTC DC conversation between DOE Under Secretary for Science Darío Gil and NVIDIA Vice President of Hyperscale and High-Performance Computing Ian Buck. The post frames the program at a high level and does not disclose project counts, funding levels, the specific NVIDIA systems involved, or any measured results. The discussion was a conference appearance rather than an announced product, contract award, or new policy provision.

rss · NVIDIA Newsroom · Dec 2, 21:58

**「Background」** The Genesis Mission originated as a U.S. executive order directing the Department of Energy to apply AI to scientific research, and NVIDIA&\#x27;s Ian Buck oversees the company&\#x27;s hyperscale and HPC business that supplies systems to national laboratories and research agencies. The current item reviews the program&\#x27;s first year of implementation without specifying which earlier DOE systems or procurements the new projects build on.

**「Impact」** Because the post gives no project counts, funding figures, or named NVIDIA systems, it does not establish any concrete change to AI compute supply or to DOE laboratory capacity; readers should treat the &quot;hundreds of projects&quot; figure as a program-level characterization rather than a shipment or deployment number.

**Tags**: `#英伟达`, `#AI 算力`, `#高性能计算`, `#美国政府合作`, `#能源科研`

---

## Financial News

<a id="item-finance-news-1"></a>
### [二手平台报送卖家收入，律师澄清不等于纳税](https://news.qq.com/rain/a/20261203A080HT00) ⭐️ 7.0/10

2025年12月1日，多名网友称在个人所得税App中查到闲鱼、千岛等二手平台报送的销售货物收入，其中一例显示1至9月合计3980.37元。平台依据2025年6月《互联网平台企业涉税信息报送规定》及税务总局2025年第15号公告按季度报送；有律师表示，报送属于税收征管基础环节，不新设实体纳税义务。

telegram · zaihuapd · Dec 3, 08:05

**「背景」** 按季度报送卖家收入，是为了让税务部门掌握平台交易数据；报送只是信息归集，卖家是否实际缴税仍要看每笔交易的真实性质，例如是否为经营行为。

**「影响」** 在二手平台出售闲置物品的个人卖家，其交易收入会进入税务部门视野，但按律师说法，这本身并不直接产生新的税负。

**Tags**: `#tax reporting`, `#platform regulation`, `#secondhand e-commerce`, `#personal income tax`, `#China policy`

---