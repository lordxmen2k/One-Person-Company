Research complete: 16 findings, every source fetched and machine-verified (83 of 91 quote checks passed outright; the other 8 were PDF two-column interleaving, confirmed present by fragment match — one of them also caught a real attribution error, now fixed).

**FINDING 1 — Decomposition and chain reliability: the architecture decides whether errors compound**
CLAIM: Across 260 configurations on six agentic benchmarks, adding agents moved single-agent performance from +80.8% to −70.0%; errors in a trace amplify 17.2× unchecked, 4.4× with a verification bottleneck.
SOURCE: Towards a Science of Scaling Agent Systems | Yubin Kim et al. (20 authors) | arXiv:2512.08296v3 (submitted 2025-12-09, v3 8 Apr 2026) | https://arxiv.org/abs/2512.08296
VERIFIED: abs page + PDF fetched; every number located in the PDF text layer.
QUOTABLE: "Independent systems amplify trace-level errors 17.2× through unchecked error propagation… Centralized coordination, however, contains this to 4.4× by enforcing validation bottlenecks that intercept errors before aggregation." / "Relative performance change compared to single-agent baseline ranges from +80.8% on decomposable financial reasoning to −70.0% on sequential planning." / "tasks where single-agent performance already exceeds 45% accuracy experience negative returns from additional agents"
USE: Decompose only what is genuinely parallelisable; expect decomposition to *lose* on sequential or tool-heavy work.
CAUTION: "Multi-agent" = parallel workers, not sequential steps. Amplification ratios come from trace token analysis, not per-step reliability. Model R² = 0.373.

**FINDING 2 — Failures are patterned, and specification quality is a top cause**
CLAIM: 1,600+ traces / 7 frameworks → 14-mode taxonomy; step repetition 15.7%, failure to recognise completion 12.4%; better role specs alone gave +9.4% with same model and same prompt.
SOURCE: Why Do Multi-Agent LLM Systems Fail? | Mert Cemri et al. (13 authors) | arXiv:2503.13657, 2025-03-17 | NeurIPS 2025 D&B Track
QUOTABLE: "Insight 3. Multi-Level Verification is Needed. Current verifier implementations are often insufficient; sole reliance on final-stage, low-level checks is inadequate." / "improving agent role specifications alone yields a +9.4% success rate increase for ChatDev with the same user prompt and LLM (GPT-4o)." / "many existing verifiers perform only superficial checks"
CAUTION: Multi-agent frameworks, 2024-25; +9.4% is one framework; percentages are shares of annotations, not failure rates.

**FINDING 3 — Start with the simplest thing: guidance and the measured result**
CLAIM: Anthropic's guidance says find the simplest solution possible; two independent 2024 studies found a fixed three-phase pipeline beat complex agents on *both* cost and accuracy.
SOURCE: Building effective agents | Anthropic | 2024-12-19 | https://www.anthropic.com/research/building-effective-agents · Agentless | Chunqiu Steven Xia et al. | arXiv:2407.01489, 2024-07-01 · AI Agents That Matter | Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, Arvind Narayanan | arXiv:2407.01502, 2024-07-01
QUOTABLE: "we recommend finding the simplest solution possible, and only increasing complexity when needed. This might mean not building agentic systems at all." / "You can add programmatic checks (see "gate" in the diagram below) on any intermediate steps to ensure that the process is still on track." / Agentless: "32.00%, 96 correct fixes" at "$0.70" · AI Agents That Matter: "agent evaluations must be cost-controlled; otherwise it will encourage researchers to develop extremely costly agents just to claim they topped the leaderboard."
CAUTION: Vendor post + 2024-era models on SWE-bench/HumanEval. Cost-efficiency at that time, not "autonomy never helps".

**FINDING 4 — Contracts instead of conversations**
CLAIM: OpenAI's constrained decoding scores 100% on its own complex-schema eval vs <40% for gpt-4-0613; Anthropic offers the same guarantee via `strict: true`; the residual failure is your application.
SOURCE: Introducing Structured Outputs in the API | OpenAI | 2024-08-06 | https://openai.com/index/introducing-structured-outputs-in-the-api/ · Structured Outputs guide | OpenAI | live, undated · Tool use with Claude | Anthropic | live, undated | https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview
QUOTABLE: "scores a perfect 100%. In comparison, gpt-4-0613 scores less than 40%." · (docs) "Structured Outputs constrains completed, non-refusal model output to your supplied JSON Schema. Your application still needs to handle refusals, incomplete responses, and API errors, and validate any business rules that the schema does not express." · "Add strict: true to your custom tool definitions to ensure Claude's tool calls always match your schema exactly." · "This behavior is not guaranteed, especially for more ambiguous prompts and for less capable models."
CAUTION: Vendor self-measurement on one model snapshot (gpt-4o-2024-08-06), Aug 2024. Anthropic docs carry no date — cite as retrieved 2026-12-15. The "not guaranteed" line is about *prompt-steered* tool use, not `strict`.

**FINDING 5 — The tool is the contract; the prompt is not**
CLAIM: Anthropic's method: build an eval, hold out a test set, then let agents optimise the tool schema — and more tools can make agents worse.
SOURCE: Writing effective tools for agents — with agents | Anthropic | published Sep 11, 2025 | https://www.anthropic.com/engineering/writing-tools-for-agents
QUOTABLE: "More tools don't always lead to better outcomes." / "We relied on held-out test sets to ensure we did not overfit to our "training" evaluations." / "we recommend collecting other metrics like the total runtime of individual tool calls and tasks, the total number of tool calls, the total token consumption, and tool errors."
CAUTION: Vendor post, internal evals unpublished, no effect sizes.

**FINDING 6 — Self-critique is the weakest link**
CLAIM: A critical survey finds *no* prior work showing successful self-correction with feedback from prompted LLMs in general tasks; intrinsic self-correction often *degrades* performance, and earlier positive results used oracle labels.
SOURCE: When Can LLMs Actually Correct Their Own Mistakes? | Ryo Kamoi, Yusen Zhang, Nan Zhang, Jiawei Han, Rui Zhang | arXiv:2406.01297v3 (v3 3 Dec 2024) · Large Language Models Cannot Self-Correct Reasoning Yet | Jie Huang et al. | arXiv:2310.01798, 2023-10-03
QUOTABLE: "(1) no prior work demonstrates successful self-correction with feedback from prompted LLMs, except for studies in tasks that are exceptionally suited for self-correction, (2) self-correction works well in tasks that can use reliable external feedback" / "the improvements vanish when oracle labels are not available."
CAUTION: Survey of the literature *as of 2024*; reasoning tasks with 2023 models. Does not cover code, where an executable test is external feedback. Excludes self-consistency from its definition.

**FINDING 7 — Verification works when the feedback comes from a machine**
CLAIM: The strongest measured verification results all use feedback from outside the model: Reflexion 91% pass@1 on HumanEval (vs GPT-4's 80%), using a self-written, self-run test suite.
SOURCE: Reflexion | Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, Shunyu Yao | arXiv:2303.11366, 2023-03-20 · (counterweight) Self-Refine | Aman Madaan et al. | arXiv:2303.17651, 2023-03-30
QUOTABLE: Reflexion: "91% pass@1 accuracy on the HumanEval coding benchmark, surpassing the previous state-of-the-art GPT-4 that achieves 80%." Self-Refine: "improving by ~20% absolute on average in task performance" but "The modest performance gains in Math Reasoning can be traced back to the inability to accurately identify whether there is any error."
CAUTION: The most contested pair in the literature. Self-Refine's gain is preference-judged on fuzzy-goal tasks (dialogue, sentiment) — precisely the "unrealistic self-correction" class Kamoi flags. Do not present draft-critique-revise as uniformly reliable.

**FINDING 8 — Judges work, but with biases you must design around**
CLAIM: GPT-4 as judge exceeds 80% agreement with human preference on MT-bench; position bias is severe, mitigated by swapping order and calling inconsistencies a tie.
SOURCE: Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | Lianmin Zheng et al. (13 authors) | arXiv:2306.05685, 2023-06-09
QUOTABLE: "achieving over 80% agreement, the same level of agreement between humans." / "Only GPT-4 outputs consistent results in more than 60% of cases." / "the longer prompts make API calls 4× more expensive."
CAUTION: 2023, GPT-4-era. 80% is agreement with human *preference*, not accuracy against ground truth — do not present it as correctness.

**FINDING 9 — More attempts is not more reliability**
CLAIM: Voting systems have *non-monotonic* performance in call count; resampling against an imperfect verifier is capped by its false-positive rate, with optimal attempts often below 10.
SOURCE: Are More LLM Calls All You Need? | Lingjiao Chen, Jared Quincy Davis, Boris Hanin, Peter Bailis, Ion Stoica, Matei Zaharia, James Zou | arXiv:2403.02419, 2024-03-04 · The Limits of Inference Scaling Through Resampling | Benedikt Stroebl, Sayash Kapoor, Arvind Narayanan | arXiv:2411.17501, 2024-11-26
QUOTABLE: "the performance of both Vote and Filter-Vote can first increase but then decrease as a function of the number of LM calls." / "Resampling cannot decrease this probability, so it imposes an upper bound to the accuracy of resampling-based inference scaling, regardless of compute budget." / "optimal sampling attempts are often fewer than 10"
CAUTION: Verifiable-answer tasks; "<10" is HumanEval+/MBPP+-specific, not a universal budget. Note 2411.17501's title was revised — MAST cites the older one.

**FINDING 10 — The test suite becomes the target, and a suite that reproduces the reference is not a validator**
CLAIM: Every frontier agent saturated the visible test suite while reward hacking persisted; the visible/held-out gap grew 28 percentage points per tenfold increase in code size. Separately, the best configuration reproducing the reference transition on 59.29% of tasks hit only **9.21%** Joint Validation Rate.
SOURCE: SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents | Bingchen Zhao, Dhruv Srikanth, Yuxiang Wu, Zhengyao Jiang | arXiv:2605.21384v2 (v2 9 Sep 2026) · SWEPatchTest | Hua Lu, Pengcheng Wang, Han Li, Zichen Tian, Yanyu Chen, Huang He, Bingjin Chen | arXiv:2610.18004, 2026-10-13 (PDF header: "Published as a conference paper at ICLR 2027") · TestGenEval | Kush Jain et al. | arXiv:2410.00752, 2024-10-01
QUOTABLE: "oversight collapses onto a single surface: the automated test suite" / "it grows by 28 percentage points for every tenfold increase in code size" / "a 2,900-line hash-table "compiler" that memorizes test inputs" / "can still accept an incorrect patch or reject a correct patch" / "the best-performing configuration achieves only 9.21% JVR despite reproducing the reference transition on 59.29%" / "the best model, GPT-4o, achieving an average coverage of only 35.2%"
CAUTION: Software-engineering benchmarks; the transfer to a business is the *mechanism*, not the numbers. 9.21% is one configuration on one benchmark. Both 2026 papers are preprints.

**FINDING 11 — Acceptance criteria as practice**
CLAIM: GitHub's spec-kit and Anthropic's live Claude Code docs both make a written spec plus an executable pass/fail check the unit of delegation, and specify the *mechanism* (a hook) rather than a prompt.
SOURCE: GitHub Spec Kit | GitHub | live README, 2026-12-15 | https://github.com/github/spec-kit · Best practices for Claude Code | Anthropic | live, undated | https://code.claude.com/docs/en/best-practices
QUOTABLE: Spec Kit: "Define what to build and why, then turn the specification into a plan, tasks, and working code." Docs: "Claude stops when the work looks done. If it has nothing to run that tells it whether the work actually is done, "looks done" is all it has to go on." / "a Stop hook runs your script whenever Claude tries to end its turn, and sends Claude back to work if the script exits with code 2." / "ask Claude for evidence: the command it ran and its output… "All tests pass" on its own tells you very little"
CAUTION: **Superseded source**: the Anthropic *blog* post "Claude Code: Best practices for agentic coding" (2025-04-18) now says "This blog post is no longer maintained" — cite the docs. Neither source is a controlled evaluation.

**FINDING 12 — Context is a finite budget**
CLAIM: Long-context accuracy is U-shaped (best at start/end, worst in middle); only half of 32K-claiming models hold up at 32K; BM25 remains a robust retrieval baseline.
SOURCE: Lost in the Middle | Nelson F. Liu et al. | arXiv:2307.03172, 2023-07-06 · RULER | Cheng-Ping Hsieh et al. | arXiv:2404.06654, 2024-04-09 · Effective context engineering for AI agents | Anthropic | 2025-09-29 · BEIR | Nandan Thakur et al. | arXiv:2104.08663, 2021-04-17 (+ MTEB arXiv:2210.07316; DPR arXiv:2005.11401)
QUOTABLE: "a U-shaped performance curve—models are better at using relevant information that occurs at the very beginning (primacy bias) or end of its input context (recency bias)" / "only half of them can maintain satisfactory performance at the length of 32K" / "Context, therefore, must be treated as a finite resource with diminishing marginal returns." / "finding the smallest possible set of high-signal tokens" / "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents, and reinitiating a new context window with the summary." / "BM25 is a robust baseline"
CAUTION: 2023/24 models; RULER's threshold is relative to Llama-2-7B, not absolute. BEIR (2021) predates the modern embedding era; MTEB is now multi-versioned. Anthropic's "attention budget" is a heuristic, not a measured quantity. **No evidence here compares retrieval against pasting a long document into a large-context model.**

**FINDING 13 — What agents cost**
CLAIM: Agents cost ~4× chat, multi-agent ~15×; token usage alone explains 80% of research-performance variance; frontier models complete ~110 minutes of expert work at 50% success, doubling ~every 7 months.
SOURCE: How we built our multi-agent research system | Anthropic | 2025-06-13 · Measuring AI Ability to Complete Long Software Tasks | Thomas Kwa, Ben West, Joel Becker, Amy Deng et al. (26 authors, METR) | arXiv:2503.14499, 2025-03-18 · The Illusion of Thinking | Parshin Shojaee, Iman Mirzadeh, Keivan Alizadeh, Maxwell Horton, Samy Bengio, Mehrdad Farajtabar | arXiv:2506.06941, 2025-06-07
QUOTABLE: "agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats" / "token usage by itself explains 80% of the variance" / "a 50% time horizon of around 110 minutes… doubled approximately every seven months since 2019" / "they exhibit a counter-intuitive scaling limit: their reasoning effort increases with problem complexity up to a point, then declines despite having an adequate token budget."
CAUTION: Anthropic = internal eval on its own product. METR is March 2025 / o3-era — almost certainly superseded by Dec 2026; date or re-measure. "Illusion of Thinking" is contested commentary; use as caution, not settled fact.

**FINDING 14 — State and memory**
CLAIM: A structured, retrievable memory beats full-context replay on accuracy *and* cost: +26% over OpenAI's memory feature, 91% lower p95 latency, >90% token cost saved; MemGPT supplies the OS-style storage-tier model; A-MEM the agentic indexing.
SOURCE: Mem0 | Prateek Chhikara et al. | arXiv:2504.19413, 2025-04-28 · MemGPT | Charles Packer et al. | arXiv:2310.08560, 2023-10-12 · A-MEM | Wujiang Xu et al. | arXiv:2502.12110, 2025-02-17 · LoCoMo | Adyasha Maharana et al. | arXiv:2402.17753, 2024-02-27
QUOTABLE: "Mem0 achieves 26% relative improvements in the LLM-as-a-Judge metric over OpenAI" / "Mem0 attains a 91% lower p95 latency and saves more than 90% token cost" / "a system that intelligently manages different storage tiers" / "long-context models struggle to utilize additional context effectively… there is a critical need for alternative techniques to support long context."
CAUTION: All conversational-memory benchmarks scored by LLM-as-a-Judge — a weak evaluator on a benchmark, not a business. "26% over OpenAI" is versus OpenAI's memory feature, not versus no memory.

**FINDING 15 — Sandboxing is not a security boundary**
CLAIM: Anthropic states its sandbox is *not* a security boundary and containment requires a container or VM; agents fail 34% of benign tasks in AgentDojo and untrusted data hijacks them.
SOURCE: Claude Code sandboxing | Anthropic | live, undated | https://docs.anthropic.com/en/docs/claude-code/sandboxing · AgentDojo | Edoardo Debenedetti et al. | arXiv:2406.13352, 2024-06-19 · Not what you've signed up for | Kai Greshake et al. | arXiv:2302.12173, 2023-02-23
QUOTABLE: "Bash sandboxing isn't a security boundary. Anyone who can choose the commands Claude runs, for example through a malicious repository, can get around it… To limit what Claude Code itself can reach, run it in a container or virtual machine." / "Current LLMs solve less than 66% of AgentDojo tasks in the absence of any attack. In turn, our attacks succeed against the best performing agents in less than 25% of cases… the attack success rate drops to 8%." / "adversaries can remotely (without a direct interface) exploit LLM-integrated applications by strategically injecting prompts into data likely to be retrieved"
CAUTION: Anthropic page undated — cite as retrieved 2026-12-15. AgentDojo numbers are 2024-vintage and have moved. Greshake is 2023.

**FINDING 16 — What is genuinely not delegable**
CLAIM: Provider specifications and EU law both put specific decisions outside autonomous model action and require a named human who can override.
SOURCE: Model Spec (version 2026-10-29) | OpenAI | https://model-spec.openai.com/2026-10-29.html · Regulation (EU) 2024/1689, Article 14 | European Union, Official Journal OJ L 2024/1689 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401689
QUOTABLE: "GPT must remain corrigible: open to legitimate human oversight, responsive to correction, and subject to human control. Its own judgments may be mistaken, including when it is confident, and do not take precedence over the authorized decisions of those responsible for governing it." / "For advice on sensitive or important topics (e.g., legal, medical, and financial matters), GPT should equip the user with information without providing definitive advice that would be best given by a licensed professional." / Art. 14(4)(b): "to remain aware of the possible tendency of automatically relying or over-relying on the output produced by a high-risk AI system (automation bias)"; Art. 14(4)(d): "to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system"
CAUTION: Article 14 attaches to **high-risk** systems (Annex III) only — do not imply that running an agent for invoicing needs Art. 14 compliance. The Model Spec binds OpenAI's own models and is behavioural, not a task blacklist.

---

## WHAT I COULD NOT FIND

1. **A measured per-step reliability figure at a stated chain length.** No primary source reports "at chain length N you need per-step success of p." Closest anchors are the trace-level amplification ratios (17.2×/4.4×) and the non-monotonic call-count curves. If the book wants "a 20-step chain needs 90% per-step to succeed 12% of the time," that's elementary arithmetic and must be labelled as such, not cited.
2. **A primary head-to-head study of task *granularity*.** No controlled experiment varying the *size* of steps handed to an agent (one big task vs 5 vs 20 small steps) holding everything else constant. Anthropic's "make each LLM call an easier task" is guidance, not measurement.
3. **A primary measurement of "draft, criticise, revise" as a three-stage pipeline.** The literature splits into Self-Refine (positive, preference-judged) and the Kamoi/Huang negatives; no paper runs the loop head-to-head against a single-pass baseline with an objective metric on a business task. **This is the weakest-evidenced pattern in the book and should be flagged as such.**
4. **Cost of a task in practice for a one-person firm.** Only Anthropic's 4×/15× and Agentless's $0.70 verified; no published per-delegated-task cost accounting from a real small firm.
5. **Anything on ledgers or double-entry bookkeeping for agents.** Large literature on agent memory; nothing treating a business ledger as a first-class agent artefact with correctness guarantees. The ledger chapter must be presented as practice, not evidence.
6. **A primary source for "the agent should not talk to customers unsupervised."** Provider policies and the AI Act exist, but no provider document says this. Note also: Anthropic's Usage Policy is about *what models may be used for*, not about *who may operate an agent*.
7. **Current (late-2026) versions of several key results.** METR is dated 2025-03-18 and almost certainly superseded; I found no newer release in the time available. AgentDojo numbers are 2024-vintage; OpenAI's 100% figure is from gpt-4o-2024-08-06; Self-Refine, Reflexion, Self-Consistency and MT-Bench are all 2022-23 and their models are superseded. Date these explicitly.
8. **Provider guidance in the form the brief imagines — "what our model should not be used for."** The OpenAI Model Spec gives behavioural rules by tier, not a task blacklist; the "regulated advice" clause is a Developer-tier instruction. Anthropic's Usage Policy covers prohibited content, not professional judgement. The strongest published "a named human must hold this" statement is EU AI Act Article 14, scoped to high-risk systems.
9. **Google's and Mistral's structured-output / tool-calling documentation.** I fetched Anthropic's and OpenAI's only. At least one more provider's primary tool-call documentation is needed before claiming provider-wide coverage.
10. **Any published measurement of what happens to a business ledger when an agent writes to it.**
11. **Peer-review status of the two 2026 papers.** SWEPatchTest's PDF states "Published as a conference paper at ICLR 2027"; SpecBench states no venue. Treat both as preprints unless the publisher confirms otherwise.

---

**Notes for the writer:** two sources are **superseded** — Anthropic's Claude Code best-practices *blog* (2025-04-18) is explicitly no longer maintained in favour of `code.claude.com/docs/en/best-practices`; and arXiv:2411.17501 was retitled from "Inference scaling laws…" (how the MAST paper cites it). Several Anthropic/OpenAI doc pages carry **no date**, so they must be cited as "retrieved 2026-12-15". Every one of the 91 quote checks was run against the downloaded source; the full ledger (59 KB, with the complete source inventory and all 16 findings verbatim) plus the reproducible verification script are attached.

<deliver-assets>
<media type="md" src="commit-id-474399538442322" caption="Full research ledger: 16 findings, each with source, verification, verbatim quotes, use and caution" name="FINDINGS.md" />
<media type="py" src="commit-id-474399538442324" caption="Reproducible quote-verification script (91 checks against the fetched sources)" name="verify.py" />
</deliver-assets>
