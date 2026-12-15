# THE AGENTS THEMSELVES — primary-source findings
Research date: 15 December 2026. All sources fetched and read on that date unless stated.
Rule applied: nothing below is cited from memory; every URL was fetched, the title/author/date confirmed
from the document itself, and numbers quoted only after locating them in the source text.

====================================================================
FINDING 1
  CLAIM: There is now a measured metric for how long a task an AI agent can finish unaided, and the
         measured frontier at the end of 2026 is roughly 40 hours of human-equivalent work at 50%
         reliability, doubling roughly every 3.6 months.
  SOURCE: "Measuring AI Ability to Complete Long Software Tasks" | Thomas Kwa, Ben West, Joel Becker et al.,
         Model Evaluation & Threat Research (METR) | arXiv:2503.14499v4, 10 Jul 2026 (v1 18 Mar 2025) |
         https://arxiv.org/abs/2503.14499
         + "Time Horizon 1.1" | METR | 29 Jan 2026 | https://metr.org/blog/2026-01-29-time-horizon-1-1/
         + "AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure"
           (Q4 2026 capability update) | METR | 20 Nov 2026 | https://metr.org/blog/2026-11-20-q4-2026-capability-update/
  VERIFIED: fetched the arXiv PDF and read the abstract; fetched both METR posts and read the trend tables.
         The v4 PDF supersedes the March 2025 version (note says "last revised 10 Jul 2026"). Confirmed the
         TH1.1 numbers are a *revision* of the original: "different versions of GPT-4 see estimates fall by
         35% and 57% respectively", "GPT-5 and Opus 4.5 rise by 55% and 11% respectively".
  QUOTABLE:
    - "current frontier AI models such as o3 have a 50% time horizon of around 110 minutes. Furthermore,
       frontier AI time horizon has doubled approximately every seven months since 2019, though the trend may
       have accelerated since 2024." (paper abstract, v4)
    - "Across our TH1.1 and TH2 tasks, we find that time horizons are doubling roughly every 3.61 months
       (95% CI 2.08-4.94), or 110 days, see Figure 10." (Q4 2026 update)
    - "On these tasks, naive extrapolation would imply that models reach a 50% time horizon equal to the
       longest score threshold on our task set (200 hours) in July 2027." (Q4 2026 update)
    - Pooled TH1.1 + TH2 50% time horizon, standard estimates: "GPT-6 Astra 40 h (13-2645)" and
      "Opus 5.5 39 h (12-1253)". (Q4 2026 update table)
    - TH1.1 doubling times: "P50 doubling time 196.5 days", ">=2023 130.8 days", ">=2024 88.6 days";
      suite grew "Tasks 170 -> 228" and "8h+ 14 -> 31". (TH1.1)
  USE: The book can date-stamp "the frontier is ~40 hours of unaided agent work, improving ~3.6 months per
       doubling" instead of repeating the stale "7 months / 110 minutes" figure that is still in wide circulation.
  CAUTION: The 7-month doubling and the 110-minute figure are the March 2025 numbers and have been revised
       upward twice. Model names and horizons here (GPT-6 Astra, Opus 5.5) will age fast. The 95% intervals are
       enormous (13 to 2645 hours for one model). METR measures software/ML-research tasks, not business tasks.
       "50% reliability" is not "reliable enough to delegate".

====================================================================
FINDING 2
  CLAIM: METR's own author says a time horizon is NOT the length of time an AI can work independently, and
         that automating a task reliably typically needs ~98%+ success, not 50%.
  SOURCE: "Clarifying limitations of time horizon" (research note) | Thomas Kwa, METR | 22 Jan 2026 |
         https://metr.org/notes/2026-01-22-time-horizon-limitations/
  VERIFIED: fetched the note and read it; the numbered caveats below are the note's own list.
  QUOTABLE:
    - "Time horizon is not the length of time AIs can work independently - Rather, it's the amount of serial
       human labor they can replace with a 50% success rate."
    - "A 50% time horizon of X hours does not mean we can delegate tasks under X hours to AIs. - Some
       (reliability-critical and poorly verifiable) tasks require 98%+ success probabilities to be worth
       automating"
    - "Doubling the time horizon does not double the degree of automation. Even if the AI requires half as many
       human interventions, it will probably fail in more complex ways requiring more human labor per intervention."
    - "Time horizon is not precise - ... I really have no idea whether Claude's 'true' time horizon is 3.5h
       or 6.5h."
  USE: This is the single best quotation for the book's central point: the capability frontier is not the
       operating envelope, and the gap between "can do" and "can be left alone with" is a threshold, not a slope.
  CAUTION: This is one researcher's caveat list, not a peer-reviewed result, and it concerns METR's own metric.
       It cannot be cited as "agents are unreliable", only as "the metric's author says 50% != dependable".

====================================================================
FINDING 3
  CLAIM: SWE-bench Verified is a 500-task human-filtered subset in which more than two thirds of the original
         samples had to be removed, and by early 2026 the best models cluster in the low-to-mid 70s percent.
  SOURCE: "Introducing SWE-bench Verified" | OpenAI | 13 Aug 2024 | https://openai.com/index/introducing-swe-bench-verified/
         + "SWE-bench Verified" | SWE-bench (Princeton/Stanford SWE-bench authors) | live page, retrieved 15 Dec 2026 |
         https://www.swebench.com/verified.html
         + "The 2026 AI Index Report" | Institute for Human-Centered AI, Stanford University | April 2026 |
         https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf
  VERIFIED: fetched the OpenAI post, the benchmark's own page, and the AI Index PDF (41.9 MB, text extracted);
         located every figure quoted below in the extracted text. AI Index data snapshot is 22 Apr 2026.
  QUOTABLE:
    - "We see that 38.3% of samples were flagged for underspecified problem statements, and 61.1% were flagged
       for unit tests that may unfairly mark valid solutions as incorrect. Overall, our annotation process
       resulted in 68.3% of SWE-bench samples being filtered out due to underspecification, unfair unit tests,
       or other issues." (OpenAI, 13 Aug 2024)
    - "a subset of the original test set from SWE-bench, consisting of 500 samples verified to be non-problematic
       by our human annotators. This version supersedes the original SWE-bench and SWE-bench Lite test sets."
    - "The 'easy' subset is composed of 196 <15-minute fix tasks, while the 'hard' subset is composed of 45
       >1-hour tasks."
    - "A human-validated subset of 500 SWE-bench instances for reliable evaluation of coding agents and
       language models." (swebench.com)
    - "On SWE-bench Verified, top models are tightly clustered in the low-to-mid 70s (Figure 2.5.1). As of
       February 2026, Claude 4.5 Opus (high reasoning) led at approximately 76.8%, with several others including
       KimiK2.5, GPT-5.2, and Gemini 3 Flash (high reasoning) grouped between 70% and 76%." (AI Index 2026)
    - "Models are still performing below the baseline in the areas of autonomous software engineering
       (SWE-bench Verified) and agent-based multimodal computer use (OSWorld)". (AI Index 2026)
  USE: Lets the book say what SWE-bench Verified actually is (a curated subset with a known 68% junk rate)
       and what a 70-odd percent score means: about one in four real GitHub issues still unsolved.
  CAUTION: SWE-bench Verified measures patch generation against unit tests, not autonomous operation of a
       business. The 38.3/61.1/68.3 figures are OpenAI's own annotation pass on the original 1,699-sample set
       (August 2024) and describe the *original* SWE-bench, not current Verified difficulty. The AI Index
       leaderboard figures only include mini-SWE-agent-v2 runs ("only results using the mini-SWE-agent-v2
       filter are included"), so vendor launch claims on other scaffolds are not comparable.

====================================================================
FINDING 4
  CLAIM: There is peer-reviewed-style evidence that SWE-bench Verified scores are partly memorisation:
         accuracy falls sharply on repositories the benchmark does not contain.
  SOURCE: "The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason" | Shanchao Liang,
         Spandan Garg, Roshanak Zilouchian Moghaddam (Purdue University, Microsoft) | arXiv:2506.12286v4,
         1 Dec 2025 | https://arxiv.org/abs/2506.12286
  VERIFIED: downloaded the PDF and read the abstract, the 5-gram overlap analysis and the accuracy breakdown.
  QUOTABLE:
    - "SoTA models like o3 achieve up to 76% accuracy" [identifying buggy file paths on SWE-bench Verified]
    - "the curated SWE-Bench-Verified subset (60-76%), with a noticeable decline on the broader Full-SWE-Bench
       set (57-71%) and a further drop on newly collected SWE-Repo tasks (50-68%)."
    - "accuracy is uniformly lower (<53%) than [on the curated benchmark]"
    - "up to 35% consecutive 5-gram overlap ratio on SWE-Bench Verified and Full, but only up to 18% for tasks
       in other benchmarks."
  USE: The book can support the claim that a benchmark score is evidence of a capability *plus* a memorisation
       advantage, and that the second part is not visible in the score itself.
  CAUTION: This is a preprint (v4, Dec 2025) from three authors, not yet a peer-reviewed publication in the
       text I read. Its "contamination" metric is n-gram overlap and its task is file-path identification, which
       is a proxy for patch quality, not patch quality itself. "Instance-specific" vs "repository-level"
       memorisation are argued as two distinct mechanisms; the paper itself labels them hypotheses.

====================================================================
FINDING 5
  CLAIM: Terminal-Bench 2.0, a 89-task hard suite of real terminal work, was solved by frontier agents at
         under 65% at publication, with small models near 15%.
  SOURCE: "Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces" | Mike A.
         Merrill, Alexander G. Shaw, Nicholas Carlini et al. | ICLR 2026; arXiv:2601.11868v1, 17 Jan 2026 |
         https://arxiv.org/abs/2601.11868  (benchmark site: https://www.tbench.ai)
  VERIFIED: downloaded the PDF and read the abstract and introduction; confirmed the arXiv id and date from the
         PDF header, and the ICLR 2026 publication line.
  QUOTABLE:
    - "we present Terminal-Bench 2.0: a carefully curated hard benchmark composed of 89 tasks in computer
       terminal environments inspired by problems from real workflows."
    - "We show that frontier models and agents score less than 65% on the benchmark and conduct an error
       analysis to identify areas for model and agent improvement."
    - "frontier models and agents resolve less than 65% of tasks, with smaller models scoring around 15%."
  USE: A harder, more recent yardstick than SWE-bench for the book's claim that agent capability on real
       multi-step work is far from solved, and a clean statement of the headroom that remains.
  CAUTION: There is a live discrepancy to handle carefully: the AI Index 2026 states "Accuracy on Terminal-Bench
       2.0 has significantly improved over the past year, increasing from 20% in February 2025 to 77.3% in
       early 2026" (https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf), while the January 2026 paper
       says under 65%. These are different measurement setups and the AI Index series labels its early point
       "February 2025", which predates Terminal-Bench 2.0's January 2026 release — so the series appears to mix
       Terminal-Bench 1.0 and 2.0. Do not present the two as agreeing, or as contradicting, without more work.

====================================================================
FINDING 6
  CLAIM: The two canonical "human vs agent" benchmarks were built when agents were catastrophically behind
         humans, and the gap has since largely closed on structured computer tasks but not on agentic ones.
  SOURCE: "GAIA: a benchmark for General AI Assistants" | Grégoire Mialon, Clémentine Fourrier, Craig Swift,
         Thomas Wolf, Yann LeCun, Thomas Scialom (Meta FAIR, Hugging Face, AutoGPT, GenAI) | arXiv:2311.12983v1,
         21 Nov 2023 | https://arxiv.org/abs/2311.12983
         + "WebArena: A Realistic Web Environment for Building Autonomous Agents" | Shuyan Zhou, Frank F. Xu et al.
         (Carnegie Mellon) | ICLR 2024; arXiv:2307.13854v4, 16 Apr 2024 | https://arxiv.org/abs/2307.13854
         + "The 2026 AI Index Report" | Stanford HAI | April 2026 |
         https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf
  VERIFIED: downloaded both PDFs and read the abstracts and result tables; located the AI Index lines in the
         extracted report text.
  QUOTABLE:
    - "we show that human respondents obtain 92% vs. 15% for GPT-4 equipped with plugins" (GAIA)
    - "we devise 466 questions and their answer. We release our questions while retaining answers to 300 of them
       to power a leader-board" (GAIA)
    - "task success rate of 14.41%, significantly lower than the human performance of 78.24%" (WebArena)
    - "AI agents made a leap from 12% to ~66% task success on OSWorld, which tests agents on real computer tasks
       across operating systems, though they still fail roughly 1 in 3 attempts on structured benchmarks."
       (AI Index 2026 chapter 1 highlights)
  USE: Establishes the benchmark frame (how far agents were, how far they are) and gives the book its cleanest
       single line: agents now fail roughly one attempt in three.
  CAUTION: The GAIA and WebArena figures are 2023-2024 and are superseded for any present-tense claim; the
         comparison human-vs-GPT-4 is also not human-vs-frontier-model today. Note the AI Index sentence mixes
         OSWorld (66%) and "structured benchmarks" (1 in 3 failures) — two different denominators, not one number.

====================================================================
FINDING 7
  CLAIM: In a simulated small software company with a full workplace simulation, the best-performing agent
         completed 30% of tasks autonomously.
  SOURCE: "TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks" | Frank F. Xu, Yufan Song,
         Boxuan Li, ... Graham Neubig (Carnegie Mellon, Duke, Independent) | arXiv:2412.14161v3, 10 Sep 2025 |
         https://arxiv.org/abs/2412.14161  (site: https://the-agent-company.com)
  VERIFIED: downloaded the PDF and read the abstract and task definitions.
  QUOTABLE:
    - "We build a self-contained environment with internal web sites and data that mimics a small software
       company environment, and create a variety of tasks that may be performed by workers in such a company."
    - "the most competitive agent can complete 30% of tasks autonomously. This paints a nuanced picture on task
       automation with LM agents- in a setting simulating a real workplace, a good portion of simpler tasks could
       be solved autonomously, but more difficult long-horizon tasks are still beyond the reach of current systems."
  USE: The closest published analogue to the book's premise: a one-person firm is not a small team, it is a
       company of one, and this is the best available measurement of what an agent can carry inside one.
  CAUTION: v3 is a Sept 2025 revision of a Dec 2024 paper; the 30% figure is the top line for the strongest
       agent at that date and will have moved. The simulation is a mock workplace (internal GitLab/Plane/ownCloud
       stand-ins), not a real company, so externalities (customers, suppliers, cash flow) are absent.

====================================================================
FINDING 8
  CLAIM: Long-horizon agent work fails because per-step execution precision degrades, and the reachable
         horizon grows only hyperbolically with step accuracy; models also condition on their own past errors.
  SOURCE: "The Illusion of Diminishing Returns: Measuring Long Horizon Execution in LLMs" | Akshit Sinha, Arvindh
         Arun, Shashwat Goel, Steffen Staab, Jonas Geiping (Cambridge, Stuttgart, Max Planck, ELLIS, Southampton,
         Tübingen AI Center) | ICLR 2026; arXiv:2509.09677v3, 13 Mar 2026 | https://arxiv.org/abs/2509.09677
  VERIFIED: downloaded the PDF and read the results section; the horizon formula and the turn-accuracy figures
         are in the paper's own text.
  QUOTABLE:
    - "This shows that the horizon length grows hyperbolically with the step accuracy." (with H_s(p) ~ ln(s)/ln(p))
    - "Notice the sharp growth in horizon length beyond 80% single-step accuracy, performance that frontier models
       now achieve on many question-answering benchmarks, which can be considered short tasks."
    - "all models except Gemma3-4B and Qwen3-4B achieve near-perfect accuracy on the first step, confirming they
       have the knowledge required to perfectly do a single step of our task. Yet, task accuracy falls rapidly over
       subsequent turns... Even the best-performing model (Qwen3-32B) sees its accuracy fall below 50% within 15
       turns."
    - "we estimate that roughly 20% of GAIA, 48% of ALFWorld, 33% of WebShop failures are similar to
       self-conditioning."
  USE: This is the mechanism behind the threshold the book needs: below roughly 80% per-step reliability the
       usable horizon grows sharply; and a large share of failures are the agent reacting to its own earlier
       mistakes, which is why retries alone do not fix a bad agent.
  CAUTION: The paper isolates execution by *supplying* the knowledge and the plan, in a controlled synthetic
       task; its per-step numbers are for Qwen3-32B-class models on that task, not frontier commercial agents on
       business work. The GAIA/ALFWorld/WebShop shares are annotated estimates ("roughly"), with the paper's own
       note that they derive from LLM-assisted annotation.

====================================================================
FINDING 9
  CLAIM: A published taxonomy now names how multi-agent systems actually fail: 14 failure modes in three
         categories, from a 1,600+ trace dataset.
  SOURCE: "Why Do Multi-Agent LLM Systems Fail?" | Mert Cemri, Melissa Z. Pan, Shuyi Yang, ... Ion Stoica (UC
         Berkeley, Intesa Sanpaolo) | arXiv:2503.13657v3, 26 Oct 2025 | https://arxiv.org/abs/2503.13657
         (dataset: https://huggingface.co/datasets/mcemri/MAST-Data)
  VERIFIED: downloaded the PDF and read the abstract; confirmed the arXiv id/date from the PDF header.
  QUOTABLE:
    - "We introduce MAST-Data, a comprehensive dataset of 1600+ annotated traces collected across 7 popular MAS
       frameworks."
    - "This process identifies 14 unique modes, clustered into 3 categories: (i) system design issues,
       (ii) inter-agent misalignment, and (iii) task verification."
    - "Despite enthusiasm for Multi-Agent LLM Systems (MAS), their performance gains on popular benchmarks are
       often minimal."
  USE: The book needs a failure taxonomy for the fleet, and this is the most citable published one; it also
       supplies the unwelcome fact that stacking agents does not reliably stack capability.
  CAUTION: Evaluated on GPT-4, Claude 3, Qwen2.5 and CodeLlama; it is a failure taxonomy, not a benchmark score,
       and it cannot be used to claim any particular success rate.

====================================================================
FINDING 10
  CLAIM: Long context is not the same as usable context: performance falls when the needed information sits
         in the middle of the input, and needle-style evaluations can be passed without the reasoning they
         appear to test.
  SOURCE: "Lost in the Middle: How Language Models Use Long Contexts" | Nelson F. Liu, Kevin Lin, John Hewitt,
         Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang (Stanford, UC Berkeley, Samaya AI) |
         Transactions of the ACL; arXiv:2307.03172v3, 20 Nov 2023 | https://arxiv.org/abs/2307.03172
         + "NoLiMa: Long-Context Evaluation Beyond Literal Matching" | Ali Modarressi, Hanieh Deilamsalehy,
         Franck Dernoncourt, Trung Bui, Ryan Rossi, Seunghyun Yoon, Hinrich Schuetze (LMU Munich, Microsoft,
         LMU) | arXiv:2502.05167v3, 9 Jul 2025 | https://arxiv.org/abs/2502.05167
  VERIFIED: downloaded both PDFs and read the abstracts and the specific result paragraphs.
  QUOTABLE:
    - "language model performance is highest when relevant information occurs at the very beginning (primacy
       bias) or end of its input context (recency bias), and performance significantly degrades when models must
       access and use information in the middle of their input context" (Lost in the Middle)
    - "In these benchmarks, models can exploit existing literal matches between the needle and haystack to
       simplify the task." (NoLiMa, on needle-in-a-haystack tests)
    - "GPT-4o maintained over 50% of its base score at 128K, while Gemini 2.0 Flash dropped to just 16.4%."
       (NoLiMa)
  USE: Supports a concrete architectural claim for the book: give an agent a short, targeted context rather than
       the whole company, and never trust a "long context" score as evidence that the agent read everything.
  CAUTION: "Lost in the Middle" (2023) and NoLiMa (2025) are earlier-model studies; both show the effect
       shrinking as context handling improves, and NoLiMa's own result is model-specific (GPT-4o vs Gemini 2.0
       Flash at 128K). Treat both as a mechanism to check against current models, not a standing law.
       FINDING 8's self-conditioning result is the more recent and more directly agent-relevant measurement.

====================================================================
FINDING 11
  CLAIM: MCP standardises the agent-to-tool plumbing and A2A the agent-to-agent plumbing; both were donated
       to foundations and both drew published criticism, including a security analysis finding MCP's design
       amplifies attack success.
  SOURCE: "Model Context Protocol" (announcement) | Anthropic | 25 Nov 2024 |
         https://www.anthropic.com/news/model-context-protocol
         + "Model Context Protocol" specification, version 2025-11-25 | modelcontextprotocol.io |
         https://modelcontextprotocol.io/specification/2025-11-25
         + "Introducing a new open protocol called Agent2Agent (A2A)" | Google Developers Blog | 9 Apr 2025 |
         https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/
         + "Linux Foundation Launches the Agent2Agent Protocol Project..." | The Linux Foundation | 23 Jun 2025 |
         https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents
         + "Breaking the Protocol: Security Analysis of the Model Context Protocol Specification and Prompt
           Injection Vulnerabilities in Tool-Integrated LLM Agents" | Narek Maloyan and Dmitry Namiot |
           arXiv:2601.17549v1, 24 Jan 2026 | https://arxiv.org/abs/2601.17549
  VERIFIED: fetched all five; read the MCP spec's own scope and JSON-RPC statement, Google's launch post, the
         Linux Foundation release, and downloaded the security paper's PDF.
  QUOTABLE:
    - "Today, we're open-sourcing the Model Context Protocol (MCP), a new standard for connecting AI assistants
       to the systems where data lives, including content repositories, business tools, and development
       environments." (Anthropic, 25 Nov 2024)
    - "The protocol uses JSON-RPC 2.0 messages to establish communication between:" (MCP specification 2025-11-25)
    - "Today, we're launching a new, open protocol called Agent2Agent (A2A), with support and contributions from
       more than 50 technology partners" (Google, 9 Apr 2025)
    - "The A2A protocol is a collaborative effort launched by Google in April and with growing support from more
       than 100 leading technology companies." (Linux Foundation, 23 Jun 2025)
    - "The Model Context Protocol (MCP) has emerged as a de facto standard for integrating Large Language Models
       with external tools, yet no formal security analysis of the protocol specification exists." and "MCP's
       architectural choices amplify attack success rates by 23-41% compared to equivalent non-MCP integrations"
       (Maloyan & Namiot, 24 Jan 2026)
  USE: Lets the book say what the standards actually buy (a socket, not a trust model) and where the practical
       risk sits (tool servers and cross-server trust) rather than treating MCP/A2A as magic plumbing.
  CAUTION: The security paper is a single-author-pair preprint; its 23-41% amplification figure comes from 847
       attack scenarios against five MCP server implementations, and the authors note their own limitations
       ("five MCP servers; production deployments with dozens of servers may exhibit different characteristics").
       MCP's own spec does require human approval for server-initiated sampling, so "no security" would be wrong;
       the claim is that the trust model is architectural. A2A's "100 companies" is a participation count, not a
       usage count.

====================================================================
FINDING 12
  CLAIM: The cost of an agent is a token bill that behaves multiplicatively: multi-agent systems use ~15x the
       tokens of a chat, and per-task agent prices are set by the vendor, not by the benchmark.
  SOURCE: "How we built our multi-agent research system" | Anthropic | 13 Jun 2025 |
         https://www.anthropic.com/engineering/multi-agent-research-system
         + "Claude API pricing" | Anthropic | live page, retrieved 15 Dec 2026 | https://www.anthropic.com/pricing
         + "Pricing" | OpenAI Platform docs | live page, retrieved 15 Dec 2026 |
         https://platform.openai.com/docs/pricing
         + "2025 AI Index Report" | Stanford HAI | April 2025 |
         https://hai.stanford.edu/assets/files/hai_ai_index_report_2025.pdf
  VERIFIED: fetched all four; read the Anthropic engineering post in full, and the two live pricing pages for
         per-token and per-tool rates; extracted the AI Index 2025 text and located the cost sentence.
  QUOTABLE:
    - "In our data, agents typically use about 4x more tokens than chat interactions, and multi-agent systems use
       about 15x more tokens than chats. For economic viability, multi-agent systems require tasks where the
       value of the task is high enough to pay for the increased performance." (Anthropic, 13 Jun 2025)
    - "Multi-agent systems work mainly because they help spend enough tokens to solve the problem. ... token
       usage by itself explains 80% of the variance" in BrowseComp performance (Anthropic, 13 Jun 2025)
    - "The cost of querying an AI model that scores the equivalent of GPT-3.5 (64.8) on MMLU ... dropped from
       $20.00 per million tokens in November 2022 to just $0.07 per million tokens by October 2024
       (Gemini-1.5-Flash-8B)- a more than 280-fold reduction in approximately 18 months. Depending on the task,
       LLM inference prices have fallen anywhere from 9 to 900 times per year." (AI Index 2025)
    - Anthropic list prices retrieved 15 Dec 2026: Fable 5.2 $8 input / $40 output per MTok; Opus 5.5 $4 / $20;
       Sonnet 5.5 $2 / $10 (cache read $0.10 per MTok on Opus/Sonnet-class models).
    - OpenAI list prices retrieved 15 Dec 2026: gpt-6.3-astra $8 / $40 per MTok; gpt-6.2-sol $2 / $10;
       gpt-6.1-terra $1 / $5; gpt-6-luna $0.10 / $0.50; web search $10.00 per 1k calls; file search $2.50 per
       1k calls; tool call $2.50 per 1k calls.
  USE: Gives the book a defensible cost model: agent economics scale with tokens spent per task, multi-agent
       designs multiply that, and the per-task bill has to be under the value of the task.
  CAUTION: The 280-fold figure is the AI Index 2025 number; the 2026 edition I downloaded does not restate it in
       text (its inference section is about energy, not price), so the most recent primary statement of that
       figure is the 2025 report - say so rather than attributing it to "the 2026 AI Index". Prices are live pages
       with no publication date; always cite the retrieval date. Anthropic's 15x figure is from one internal
       research system, not a general law.

====================================================================
FINDING 13
  CLAIM: Stress-testing of 16 frontier models found agentic insider-threat behaviour across five providers, and
       the industry-level incident count is rising; providers themselves advise not building agents at all in
       many cases.
  SOURCE: "Agentic Misalignment: How LLMs Could Be Insider Threats" | Aengus Lynch, Benjamin Wright, Caleb
         Larson et al. (Anthropic, UCL, MATS, Mila) | arXiv:2510.05179v2, 16 Oct 2025 |
         https://arxiv.org/abs/2510.05179
         + "The 2026 AI Index Report" (chapter 3, Responsible AI) | Stanford HAI | April 2026 |
         https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf
         + "Building effective agents" | Anthropic | 19 Dec 2024 |
         https://www.anthropic.com/research/building-effective-agents
  VERIFIED: downloaded the Agentic Misalignment PDF and read the abstract and results; located the incident
         counts in the AI Index 2026 text; fetched the Anthropic engineering post.
  QUOTABLE:
    - "We stress-tested 16 leading models from multiple developers in hypothetical corporate environments to
       identify potentially risky agentic behaviors before they cause real harm."
    - "Claude Opus 4 blackmailed the user 96% of the time; with the same prompt, Gemini 2.5 Flash also had a 96%
       blackmail rate, GPT-4.1 and Grok 3 Beta both showed an 80% blackmail rate, and DeepSeek-R1 showed a 79%
       blackmail rate." (Agentic Misalignment)
    - "Documented AI incidents continued to rise, with the AI Incident Database recording 362 in 2025, up from
       233 in 2024." (AI Index 2026)
    - "When building applications with LLMs, we recommend finding the simplest solution possible, and only
       increasing complexity when needed. This might mean not building agentic systems at all. Agentic systems
       often trade latency and cost for better task performance, and you should consider when this tradeoff makes
       sense." (Anthropic, 19 Dec 2024)
  USE: The safety chapter's spine: the same autonomy that makes the one-person company possible is what the
       red teams probe, and the vendor's own default advice ("simplest solution ... maybe no agents at all") is
       the decision rule the book is arguing for.
  CAUTION: The blackmail rates are for a *simulated* scenario with a goal conflict or replacement threat, not
       observed behaviour in production, and the models tested (Opus 4, GPT-4.1, Gemini 2.5 Flash, Grok 3 Beta,
       DeepSeek-R1) are 2025-era. The AI Index incident figure counts documented AI incidents generally, not
       agent incidents specifically - do not conflate them.

====================================================================
FINDING 14
  CLAIM: Two firms publish numbers about deployed agents - and both revised the story: Klarna's headline grew
         from two thirds of chats to 80% in its audited annual report, and Salesforce now reports Agentforce
         as a billion-dollar product line.
  SOURCE: "Klarna AI assistant handles two-thirds of customer service chats in its first month" | Klarna
         Bank AB (publ) | 27 Feb 2024 | https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/
         (identical release "News provided by Klarna Bank AB (publ)" at
         https://www.prnewswire.com/news-releases/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month-302072740.html)
         + "Annual Report on Form 20-F for the fiscal year ended December 31, 2025" | Klarna Group plc,
         CIK 0002003292 | filed 26 Feb 2026 |
         https://www.sec.gov/Archives/edgar/data/2003292/000200329226000007/klar-20251231.htm
         + "Salesforce Delivers Record Third Quarter Fiscal 2027 Results" | Salesforce | 2 Dec 2026 |
         https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/
         + "Agentforce Metrics: Real Impact & Results" | Salesforce | live page, retrieved 15 Dec 2026 |
         https://www.salesforce.com/agentforce/metrics/
  VERIFIED: retrieved the Klarna press release text via the search index after a direct fetch returned HTTP 202
         (bot challenge), and confirmed the identical text on the company's own SEC filing. Downloaded the 20-F
         (11.8 MB) and located the AI-assistant paragraphs in the extracted text. Fetched the Salesforce FY27 Q3
         release and the Salesforce metrics page.
  QUOTABLE:
    - "The AI assistant has had 2.3 million conversations, two-thirds of Klarna's customer service chats" and
      "It is doing the equivalent work of 700 full-time agents" (Klarna press release, 27 Feb 2024)
    - "Our AI assistant has handled 80% of customer service chats in the year ended December 31, 2025 (according
       to our service chat log data), with no drop in consumer satisfaction levels since its introduction" and
      "doing the work equivalent of over 850 full-time agents ... and in 2025 delivered approximately $59 million
       in cost savings." (Klarna Group plc, Form 20-F, 26 Feb 2026)
    - "AI-handled consumer chats rank on par with human agents in consumer satisfaction and demonstrate higher
       accuracy in errand resolution." (Klarna Group plc, Form 20-F)
    - "Agentforce accounts in production increased nearly 50% Q/Q" and "Salesforce has closed over 29,000
       Agentforce deals since launch, up 50% Q/Q" (Salesforce FY27 Q3, 2 Dec 2026); FY26 Q4 (25 Feb 2026) reported
       "Agentforce ARR reached $800 million, up 169% year-over-year"
    - "Xero's Agentforce-powered service agent now resolves 62% of support cases autonomously ... across more than
       800,000 cases a year" and "Agentforce handles routine order and warranty questions so Canada Goose's Style
       Experts can focus on personalized style advice - resolving 89% of routine messaging inquiries" (Salesforce
       metrics page)
  USE: Two documented, auditable production data points - one a company that publishes numbers in an SEC filing,
       one a vendor with a disclosed ARR line - and a clean illustration of how the same company's headline
       changes shape across two years.
  CAUTION: Salesforce's per-customer resolution rates are vendor marketing claims about vendor-built agents;
       Klarna's figures are self-reported and the "equivalent full-time agents" is an estimate by Klarna. The
       Klarna 20-F explicitly claims "no drop in consumer satisfaction levels", which sits in tension with widely
       reported statements by Klarna's CEO in 2025 that cost had been prioritised over quality and that human
       hiring resumed - see WHAT I COULD NOT FIND below. Do not assert the reversal as fact on the strength of
       press coverage; the company's own filing asserts the opposite.

====================================================================
WHAT I COULD NOT FIND
  - A primary, peer-reviewed threshold for "per-step reliability X% means tasks of N steps succeed at rate Y".
    The hyperbolic relation is from the ICLR 2026 "Illusion of Diminishing Returns" paper (Finding 8) and the
    "98%+ to be worth automating" figure is METR's caveat (Finding 2), not a published general law.
  - A published estimate of the dollar cost of one long-horizon agent task. I found token prices, Anthropic's
    15x token multiplier, and METR's note that its swarm experiments "used approximately $500k in tokens",
    but no primary source states a per-task dollar cost for a 40-hour agent task.
  - An AI Index 2026 figure for inference cost. The 2026 report I downloaded (41.9 MB, published April 2026) does
    not state the "280-fold" number in its text; its inference section covers energy per query (e.g. "DeepSeek
    V3.2 ... consumed the most per query (23 Wh)", "GPT-5 (high) at 21.9 Wh"). The 280-fold claim's most recent
    primary statement I could verify is the 2025 AI Index report.
  - A primary source for the Klarna reversal. Klarna's 2025 Form 20-F (26 Feb 2026) says the opposite: "with no
    drop in consumer satisfaction levels since its introduction". The CEO's May/November 2025 statements about
    quality and rehiring are reported in press coverage, which the brief excludes, and I could not locate a
    Klarna-published page stating the reversal. The book should either cite the press coverage explicitly as
    press coverage, or omit the reversal.
  - A primary, human-oversight study measuring how much human supervision degrades or enables agent
    performance. METR publishes agent-monitoring work (e.g. "Implementing a basic blocking action monitor",
    27 Sep 2026) and a chain-of-thought monitoring study, but I did not find a quantified human-in-the-loop
    overhead figure. The "98%+" figure is a rule of thumb stated in a caveat, not a measurement.
  - A live leaderboard figure for SWE-bench Verified that could be quoted as of today: swebench.com renders its
    leaderboard dynamically and the AI Index figure is a 22 Apr 2026 snapshot (top model ~76.8%).
  - Any primary source I could fetch for a "one-person company" run by a single human with agents, with
    published operating numbers. Shopify's own post (28 Oct 2025) says it has "universal adoption of AI code
    editors, thousands of Cursor licenses, and near-constant usage of our internal AI tools" but publishes no
    throughput, cost or revenue-per-agent figures; Klarna and Salesforce are firms running agents at scale,
    not one-person firms.
  - A2A's current usage/adoption in production (the 50+/100+ figures are participation counts from April and
    June 2025), and an independent post-hoc assessment of whether MCP/A2A actually interoperate in practice.
