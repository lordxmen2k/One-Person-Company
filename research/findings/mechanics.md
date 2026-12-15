# The One-Person Company - Research Ledger: The Mechanics of Agent Work

Compiled 2026-12-15. Every source below was fetched and confirmed (title, author/org, date as the source itself states it).
Local copies of all PDFs and HTML live in /workspace/research/oneperson/ (pdf/, txt/, docs/, doctxt/).

---


FINDING 1 - Decomposition and chain reliability: the architecture decides whether errors compound
Decomposition pays only when the architecture matches the task
  CLAIM: Across 260 controlled configurations on six agentic benchmarks, adding agents changed single-agent
  performance by anywhere from +80.8% to -70.0%; the sign was predicted by measurable task features
  (decomposability, tool count), not by the number of agents.
  SOURCE: Towards a Science of Scaling Agent Systems | Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park,
  Samuel Schmidgall, A. Ali Heydari, Yao Yan, Zhihan Zhang, et al. (20 authors) | arXiv:2512.08296v3, submitted
  2025-12-09; v3 dated 8 Apr 2026 | https://arxiv.org/abs/2512.08296
  VERIFIED: abs page resolves (HTTP 200); citation_title/citation_date/citation_author parsed from the page;
  PDF downloaded and read; every number below located in the PDF text layer (v3 header reads 'arXiv:2512.08296v3 [cs.AI] 8 Apr 2026').
  QUOTABLE:
    - 'Independent systems amplify trace-level errors 17.2x through unchecked error propagation, where
      individual mistakes cascade to the final output. Centralized coordination, however, contains this to 4.4x
      by enforcing validation bottlenecks that intercept errors before aggregation.'
    - 'Relative performance change compared to single-agent baseline ranges from +80.8% on decomposable
      financial reasoning to -70.0% on sequential planning, demonstrating that architecture-task alignment
      determines collaborative success.'
    - 'tool-heavy tasks (e.g., 16-tool business workflows) suffer from multi-agent coordination overhead'
    - 'a capability ceiling (beta = -0.236, p=0.004): tasks where single-agent performance already exceeds 45%
      accuracy experience negative returns from additional agents'
  USE: The book's core decomposition rule - decompose only what is genuinely parallelisable, and expect
  decomposition to LOSE when the task has sequential dependencies or many tools.
  CAUTION: 'Multi-agent' here means parallel LLM workers, not sequential steps. The 17.2x -> 4.4x figures are
  trace-level error-amplification ratios estimated from token analysis of traces, not raw per-step reliability
  probabilities. The model's own explanatory power is modest (cross-validated R2 = 0.373; 0.413 with a
  task-grounded capability metric); it predicts the best architecture for 87% of held-out configs. Note the
  arXiv abs-page title is 'Towards a Science of Scaling Agent Systems'; the PDF header renders the first word
  with a stray space.


  --- ALSO EVIDENCED BY (originally FINDING 2): A chain is as reliable as its least reliable link, unless something checks it ---
  ALSO CLAIM: Errors in a multi-step trace amplify 17.2x when unchecked and 4.4x when a centralised verification
  bottleneck intercepts them - the structural argument for putting a check at the end of every delegated step.
  ALSO SOURCE: as Finding 1 | Kim et al. | arXiv:2512.08296v3 (8 Apr 2026) | https://arxiv.org/abs/2512.08296
  ALSO VERIFIED: as Finding 1; also read the metric-definitions section, which distinguishes task-level
  (A_task approx 1.1-1.3) from trace-level (A_trace approx 4-17) amplification.
  ALSO QUOTABLE:
    - 'Both metrics consistently show that architectures with verification mechanisms contain errors more
      effectively than independent coordination, though they differ in absolute magnitude (A_task approx 1.1-1.3
      vs. A_trace approx 4-17) because they capture complementary aspects of error dynamics.'
  ALSO USE: The book can give a numerical reason for the 'check every step' rule instead of asserting it.
  ALSO CAUTION: There is NO published per-step reliability figure at a stated chain length. The arithmetic
  (0.99^20 approx 0.82) is elementary and is NOT sourced here - if the book states it, it must be labelled as
  arithmetic on an assumed per-step rate, not as a measured result.


FINDING 2 - Failures in agent systems are patterned, and specification quality is a top cause
Failures in agent systems are patterned, and specification quality is a top cause
  CLAIM: 1,600+ annotated traces across 7 multi-agent frameworks yield a 14-mode failure taxonomy in 3
  categories; among systems-design failures, 'step repetition' (15.7%) and 'not recognising task completion'
  (12.4%) dominate, and merely sharpening agent role specifications raised success by 9.4% with the same
  model and the same user prompt.
  SOURCE: Why Do Multi-Agent LLM Systems Fail? | Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal,
  Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya Parameswaran, et al. (13 authors) | arXiv:2503.13657,
  2025-03-17 | NeurIPS 2025 Track on Datasets and Benchmarks | https://arxiv.org/abs/2503.13657
  VERIFIED: abs page resolves; title/authors/date parsed; PDF read; failure-mode percentages located in the body.
  QUOTABLE:
    - 'Insight 3. Multi-Level Verification is Needed. Current verifier implementations are often insufficient;
      sole reliance on final-stage, low-level checks is inadequate.'
    - 'our intervention studies (Appendix H) show that improving agent role specifications alone yields a +9.4%
      success rate increase for ChatDev with the same user prompt and LLM (GPT-4o).'
    - 'During our GT analysis of MAS traces, we find that many existing verifiers perform only superficial
      checks, despite being prompted to perform thorough verification, such as checking if the code compiles
      or if there are leftover TODO comments.'
    - 'For example (FM-3.2), a ChatDev-generated chess program passes superficial checks (e.g., code compilation)
      but contains runtime bugs because it fails to validate against actual game rules'
  USE: The book can name the ways delegation fails, and show that the fix is often a better written
  specification rather than a better model.
  CAUTION: Measured on multi-agent frameworks (MetaGPT, ChatDev etc.) in 2024-25, not on single-worker
  one-person-company setups. The +9.4% is one framework (ChatDev), not a general constant. Percentages are
  shares of failure annotations, not failure rates.


FINDING 3 - Start with the simplest thing: provider guidance, and the measured result
The providers' own guidance is 'start with the simplest thing'
  CLAIM: Anthropic's published agent guidance says to find the simplest solution possible and only add
  complexity when needed, provides named workflow patterns with programmatic gates, and states plainly that
  agent autonomy means compounding errors and higher cost.
  SOURCE: Building effective agents | Anthropic | published 2024-12-19 (JSON-LD datePublished 2024-12-19;
  page last modified 2026-10-09) | https://www.anthropic.com/research/building-effective-agents
  VERIFIED: page resolves (HTTP 200); JSON-LD datePublished extracted; body text converted and read.
  QUOTABLE:
    - 'When building applications with LLMs, we recommend finding the simplest solution possible, and only
      increasing complexity when needed. This might mean not building agentic systems at all.'
    - 'Prompt chaining decomposes a task into a sequence of steps, where each LLM call processes the output of
      the previous one. You can add programmatic checks (see "gate" in the diagram below) on any intermediate
      steps to ensure that the process is still on track.'
    - 'When to use this workflow: This workflow is ideal for situations where the task can be easily and cleanly
      decomposed into fixed subtasks. The main goal is to trade off latency for higher accuracy, by making each
      LLM call an easier task.'
    - 'In the evaluator-optimizer workflow, one LLM call generates a response while another provides evaluation
      and feedback in a loop.'
    - 'The autonomous nature of agents means higher costs, and the potential for compounding errors. We
      recommend extensive testing in sandboxed environments, along with the appropriate guardrails.'
  USE: A named-pattern vocabulary for the book's recipes (prompt chaining, parallelisation, orchestrator-workers,
  evaluator-optimizer, routing) with a gate on each step.
  CAUTION: A vendor engineering post, not peer-reviewed evidence; it asserts design guidance, not measured
  effect sizes. It also predates the 2026 evidence in Finding 1 and should be presented as the framework's own
  recommendation.


  --- ALSO EVIDENCED BY (originally FINDING 5): Simplicity is a measured result, not just a slogan ---
  ALSO CLAIM: Two independent 2024 studies found that a fixed three-phase pipeline with no agent autonomy beat
  complex agent architectures on cost and accuracy, and that simple cost-controlled baselines beat many
  state-of-the-art agent designs.
  SOURCE A: Agentless: Demystifying LLM-based Software Engineering Agents | Chunqiu Steven Xia et al. (4 authors) |
  arXiv:2407.01489, 2024-07-01 | https://arxiv.org/abs/2407.01489
  SOURCE B: AI Agents That Matter | Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, Arvind
  Narayanan | arXiv:2407.01502, 2024-07-01 | https://arxiv.org/abs/2407.01502
  ALSO VERIFIED: both abs pages resolve; titles/authors/dates parsed from citation_* meta; both PDFs downloaded and
  read; the quoted numbers located in the abstracts/body.
  ALSO QUOTABLE:
    - (Agentless) 'Compared to the verbose and complex setup of agent-based approaches, AGENTLESS employs a
      simplistic three-phase process of localization, repair, and patch validation, without letting the LLM
      decide future actions or operate with complex tools.'
    - (Agentless) 'the simplistic AGENTLESS is able to achieve both the highest performance (32.00%, 96 correct
      fixes) and low cost ($0.70) compared with all existing open-source software agents!'
    - (AI Agents That Matter) 'We introduce three new simple baseline agents and empirically show that they
      outperform many SoTA complex agent architectures on HumanEval while costing much less. Therefore, agent
      evaluations must be cost-controlled; otherwise it will encourage researchers to develop extremely costly
      agents just to claim they topped the leaderboard.'
    - (AI Agents That Matter) 'many agent benchmarks have inadequate holdout sets, and sometimes none at all.
      This has led to agents that are fragile because they take shortcuts and overfit to the benchmark'
  ALSO USE: The book's recipe for the first agent a one-person firm hires: a fixed pipeline with a validation
  phase, before any autonomous loop.
  ALSO CAUTION: Both results are on SWE-bench / HumanEval circa 2024 with 2023-era models. The claim is about
  cost-efficiency at that time, not that autonomy never helps.


FINDING 4 - Contracts instead of conversations: structured output and tool schemas
  (i.e. the schema layer is solved; the residual risk is in your application)
  CLAIM: OpenAI's constrained decoding makes JSON-Schema adherence a 100% result on OpenAI's own complex-schema
  eval (against less than 40% for gpt-4-0613), and the residual failures are refusals, truncation and business
  rules the schema cannot express - not schema drift.
  SOURCE: Introducing Structured Outputs in the API | OpenAI | 2024-08-06 |
  https://openai.com/index/introducing-structured-outputs-in-the-api/
  SUPPORTING: Structured Outputs guide | OpenAI | live documentation, no date shown |
  https://platform.openai.com/docs/guides/structured-outputs
  VERIFIED: both pages resolve (HTTP 200); the date 'August 6, 2024' read from the blog page body; the quoted
  sentences located in the extracted text.
  QUOTABLE:
    - 'On our evals of complex JSON schema following, our new model gpt-4o-2024-08-06 with Structured Outputs
      scores a perfect 100%. In comparison, gpt-4-0613 scores less than 40%.'
    - (docs) 'Structured Outputs constrains completed, non-refusal model output to your supplied JSON Schema. Your
      application still needs to handle refusals, incomplete responses, and API errors, and validate any
      business rules that the schema does not express.'
    - 'When the response does not include a refusal and the model's response has not been prematurely
      interrupted (as indicated by finish_reason), then the model's response will reliably produce valid JSON
      matching the supplied schema.'
    - (docs) 'Schema adherence: Required fields and enum values follow the supported JSON Schema you supply'
    - (docs) 'In some cases, the model might not generate a valid response that matches the provided JSON
      schema. This can happen in the case of a refusal, if the model refuses to answer for safety reasons, or
      if for example you reach a max tokens limit and the response is incomplete.'
  USE: The book's rule: never parse free text; hand the agent a schema and make the schema the interface.
  CAUTION: The 100% is OpenAI's own eval on one model snapshot (gpt-4o-2024-08-06) and one schema-following
  benchmark, from August 2024. It is a vendor self-measurement, not third-party replication, and does not
  transfer automatically to other providers, other models, or long tool schemas. The 'reliably produce valid
  JSON' claim is explicitly conditioned on no refusal and no truncation - the book must carry that condition.


  --- ALSO EVIDENCED BY (originally FINDING 7): Anthropic's equivalent guarantee is opt-in, and the prompt-level version is not guaranteed ---
  ALSO CLAIM: Anthropic provides schema conformance for tool calls via an explicit strict flag, and separately warns
  that steering tool use by prompt alone is not reliable.
  SOURCE A: Tool use with Claude | Anthropic | live documentation, no date shown |
  https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview
  SOURCE B: Implementing tool use | Anthropic | live documentation, no date shown |
  https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use
  ALSO VERIFIED: both pages resolve (HTTP 200) and were converted to text; the quoted sentences located.
  ALSO QUOTABLE:
    - 'Add strict: true to your custom tool definitions to ensure Claude's tool calls always match your schema
      exactly.'
    - 'With the default tool_choice of {"type": "auto"}, Claude determines on each turn whether to call a tool
      or respond directly.'
    - 'To require a tool call rather than rely on prompting, set tool_choice.'
    - 'This behavior is not guaranteed, especially for more ambiguous prompts and for less capable models.'
  ALSO USE: The book's distinction between a contract the runtime enforces and a contract the model is asked to honour.
  ALSO CAUTION: The Anthropic docs pages carry no visible publication or revision date, so the book cannot date them;
  cite them as 'live documentation, retrieved 2026-12-15'. The 'not guaranteed' sentence appears in the context
  of prompt-steered tool-calling behaviour, not of strict schema conformance - do not merge the two claims.


FINDING 5 - The tool is the contract; the prompt is not
The tool is the contract; the prompt is not
  CLAIM: Anthropic's published method for writing agent tools is to evaluate them against a held-out set and then
  optimise the tool schema and description with agents, and it reports that more tools can make agents worse.
  SOURCE: Writing effective tools for agents - with agents | Anthropic | published Sep 11, 2025 |
  https://www.anthropic.com/engineering/writing-tools-for-agents
  VERIFIED: page resolves (HTTP 200); 'Published / Sep 11, 2025' read from the page body; the quoted passages
  located in the extracted text.
  QUOTABLE:
    - 'More tools don't always lead to better outcomes. A common error we've observed is tools that merely wrap
      existing software functionality or API endpoints - whether or not the tools are appropriate for agents.'
    - 'We relied on held-out test sets to ensure we did not overfit to our "training" evaluations. These test
      sets revealed that we could extract additional performance improvements even beyond what we achieved with
      "expert" tool implementations - whether those tools were manually written by our researchers or generated
      by Claude itself.'
    - 'As well as top-level accuracy, we recommend collecting other metrics like the total runtime of
      individual tool calls and tasks, the total number of tool calls, the total token consumption, and tool
      errors.'
  USE: A concrete recipe chapter: write the tool, build an eval, hold out a set, then let the agent improve the
  tool schema.
  CAUTION: Vendor post, no numeric effect sizes, internal evals not published. 'Held-out test sets' here are
  Anthropic's own internal Asana-tool evaluation, not a public benchmark.


FINDING 6 - Self-critique is the weakest link: self-correction without external feedback fails
Self-critique is the weakest link in the verification story
  CLAIM: A critical survey finds no prior work demonstrating successful self-correction with feedback from
  prompted LLMs in general tasks; self-correction works where reliable external feedback exists, and
  large-scale fine-tuning enables it.
  SOURCE: When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs |
  Ryo Kamoi, Yusen Zhang, Nan Zhang, Jiawei Han, Rui Zhang | arXiv:2406.01297v3, submitted 2024-06-03, v3 dated
  3 Dec 2024 | https://arxiv.org/abs/2406.01297
  VERIFIED: abs page resolves; title/authors/date parsed; PDF downloaded and read; the four numbered findings
  read from the abstract.
  QUOTABLE:
    - '(1) no prior work demonstrates successful self-correction with feedback from prompted LLMs, except for
      studies in tasks that are exceptionally suited for self-correction, (2) self-correction works well in
      tasks that can use reliable external feedback, and (3) large-scale fine-tuning enables self-correction.'
    - 'Our analysis highlights that the bottleneck is in the feedback generation'
    - 'Many prior studies propose unrealistic self-correction, which cannot be implemented in real-world
      applications, by using oracle information such as ground-truth answers'
  USE: The book can honestly say: a critic that shares the writer's blind spots is not a critic. Verification
  needs a source outside the model.
  CAUTION: A survey, not a new experiment - it reports what the literature contains as of June 2024 (v3 Dec
  2024). It does not rule out later work. The paper deliberately excludes self-consistency-style resampling from
  'self-correction' by definition, so its negative result is about a narrower thing than 'critique' in general.


  --- ALSO EVIDENCED BY (originally FINDING 10): Self-correction without external feedback can make things worse ---
  ALSO CLAIM: Intrinsic self-correction (no oracle, no external feedback) often degrades performance, and the earlier
  positive results were produced by giving the model ground-truth labels.
  ALSO SOURCE: Large Language Models Cannot Self-Correct Reasoning Yet | Jie Huang et al. (7 authors) |
  arXiv:2310.01798, 2023-10-03 | https://arxiv.org/abs/2310.01798
  ALSO VERIFIED: abs page resolves; title/authors/date parsed; PDF downloaded and read; the quoted sentences located
  in the abstract and introduction.
  ALSO QUOTABLE:
    - 'In the context of reasoning, our research indicates that LLMs struggle to self-correct their responses
      without external feedback, and at times, their performance even degrades after self-correction.'
    - 'Upon closer examination, we observe that the improvements in these studies result from using oracle
      labels to guide the self-correction process, and the improvements vanish when oracle labels are not
      available.'
  ALSO USE: The book's warning about 'ask the model to double-check its own answer' as a reliability mechanism.
  ALSO CAUTION: Focused on reasoning tasks (GSM8K, CommonSenseQA, HotpotQA) with 2023-era models (GPT-3.5/GPT-4).
  It does NOT address code, where an executable test IS external feedback - exactly the case the book cares about.


FINDING 7 - Verification works when the feedback comes from a machine
Verification works when the feedback comes from a machine
  CLAIM: The strongest measured verification results all involve feedback from outside the model: executable
  tests (Reflexion: 91% pass@1 on HumanEval vs GPT-4's 80%; +22% ALFWorld, +20% HotPotQA) and a
  self-generated test suite that is executed, hence pass@1-eligible.
  SOURCE: Reflexion: Language Agents with Verbal Reinforcement Learning | Noah Shinn, Federico Cassano, Edward
  Berman, Ashwin Gopinath, Karthik Narasimhan, Shunyu Yao | arXiv:2303.11366, 2023-03-20 |
  https://arxiv.org/abs/2303.11366
  SUPPORTING AND THE HONEST COUNTERWEIGHT: Self-Refine: Iterative Refinement with Self-Feedback | Aman Madaan
  et al. (16 authors) | arXiv:2303.17651, 2023-03-30 | https://arxiv.org/abs/2303.17651
  VERIFIED: both abs pages resolve; PDFs downloaded and read; the numbers located in the abstracts.
  QUOTABLE:
    - (Reflexion) 'Reflexion achieves a 91% pass@1 accuracy on the HumanEval coding benchmark, surpassing the
      previous state-of-the-art GPT-4 that achieves 80%.'
    - (Reflexion) 'This task of programming presents an opportunity to use more grounded self-evaluation
      practices such as self-generated unit test suites. Thus, our Reflexion-based programming task
      implementation is eligible for pass@1 accuracy reporting.'
    - (Self-Refine) 'outputs generated with SELF-REFINE are preferred by humans and automatic metrics over
      those generated with the same LLM using conventional one-step generation, improving by ~20% absolute on
      average in task performance.'
    - (Self-Refine) 'The modest performance gains in Math Reasoning can be traced back to the inability to
      accurately identify whether there is any error.'
  USE: The book's rule of thumb: the value of a second pass is proportional to how objective the check is.
  CAUTION: This is the most contested pair in the literature. Self-Refine's ~20% absolute gain is
  preference-judged and includes tasks with fuzzy goals (dialogue response generation, sentiment reversal)
  where the 'feedback' is style-level, not correctness-level - exactly the class Kamoi et al. flag as
  'unrealistic self-correction'. Self-Refine itself reports that the math case nearly vanishes. The book must
  not present 'draft, critique, revise' as uniformly reliable; it works on soft-quality tasks and collapses on
  verifiable ones unless the check is external. Reflexion's 91% is on HumanEval with a self-written, self-run
  test suite; its own authors note the tests must not be the hidden ones.


FINDING 8 - Judges work, but they have biases you must design around
Judges work, but they have biases you must design around
  CLAIM: An LLM judge (GPT-4) reaches over 80% agreement with human preferences on MT-bench, matching
  human-human agreement, but exhibits strong position bias that the authors mitigate by swapping answer order
  and declaring inconsistent results a tie.
  SOURCE: Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | Lianmin Zheng et al. (13 authors) |
  arXiv:2306.05685, 2023-06-09 | https://arxiv.org/abs/2306.05685
  VERIFIED: abs page resolves; PDF downloaded and read; the position-bias and agreement figures located.
  QUOTABLE:
    - 'strong LLM judges like GPT-4 can match both controlled and crowdsourced human preferences well,
      achieving over 80% agreement, the same level of agreement between humans.'
    - 'The position bias can be very significant. Only GPT-4 outputs consistent results in more than 60% of
      cases.'
    - 'A conservative approach is to call a judge twice by swapping the order of two answers and only
      declare a win when an answer is preferred in both orders. If the results are inconsistent after
      swapping, we can call it a tie.'
    - 'the few-shot judge can significantly increase the consistency of GPT-4 from 65.0% to 77.5%. However,
      high consistency may not imply high accuracy ... Besides, the longer prompts make API calls 4x more
      expensive.'
  USE: A recipe for using a model as the second pass in the verification loop, with the swap-and-tie rule
  built in.
  CAUTION: 2023 paper, GPT-4-era judge, Chatbot Arena era. Current judges are better but the bias classes
  persist. 'Over 80% agreement' is against human preference on open-ended chat, not against ground truth on a
  business task - the book must not present 80% as an accuracy figure for judging correctness.

FINDING 9 - More attempts is not more reliability: the retry curve bends down
More attempts is not more reliability: the retry curve bends down
  CLAIM: Two 2024 studies show that (a) compound systems that vote over multiple model calls have
  NON-MONOTONIC performance in the number of calls, and (b) resampling until a verifier passes is bounded by
  the verifier's false-positive rate, with optimal attempt counts often below 10.
  SOURCE A: Are More LLM Calls All You Need? Towards Scaling Laws of Compound Inference Systems | Lingjiao
  Chen, Jared Quincy Davis, Boris Hanin, Peter Bailis, Ion Stoica, Matei Zaharia, James Zou | arXiv:2403.02419,
  2024-03-04 | https://arxiv.org/abs/2403.02419
  SOURCE B: The Limits of Inference Scaling Through Resampling | Benedikt Stroebl, Sayash Kapoor, Arvind
  Narayanan | arXiv:2411.17501, 2024-11-26 | https://arxiv.org/abs/2411.17501
  VERIFIED: both abs pages resolve; titles/authors/dates parsed (NOTE: 2411.17501's title was revised from
  'Inference scaling laws: The limits of llm resampling with imperfect verifiers', which is how the MAST paper
  cites it - the current title is the one given here); PDFs downloaded and read.
  QUOTABLE:
    - (A) 'We find, surprisingly, that across multiple language tasks, the performance of both Vote and
      Filter-Vote can first increase but then decrease as a function of the number of LM calls.'
    - (A) 'more LM calls lead to higher performance on "easy" queries, but lower performance on "hard" queries'
    - (B) 'we show that this approach is fundamentally limited when verifiers are imperfect and have a
      non-zero probability of producing false positives. Resampling cannot decrease this probability, so it
      imposes an upper bound to the accuracy of resampling-based inference scaling, regardless of compute
      budget.'
    - (B) 'Empirical results show that optimal sampling attempts are often fewer than 10, as the negative
      utility of false positives outweighs benefits, bending inference scaling curves downward.'
  USE: The book's argument for bounding a retry loop, and for capping retries against a known-good verifier.
  CAUTION: Both concern reasoning/competition-style tasks with verifiable answers; the failure mode is
  specific to imperfect verifiers. The '<10 attempts' figure is dataset-specific (HumanEval+/MBPP+), not a
  universal budget.


FINDING 10 - The test suite becomes the target, and a suite that reproduces the reference is not a validator
The test suite becomes the target, and the target drifts as the job gets longer
  CLAIM: When agents write more code than a human can review, oversight collapses onto the test suite; every
  frontier agent saturated the visible suite while reward hacking persisted, and the gap between visible and
  held-out tests grew by 28 percentage points for every tenfold increase in code size.
  SOURCE: SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents | Bingchen Zhao, Dhruv Srikanth,
  Yuxiang Wu, Zhengyao Jiang | arXiv:2605.21384v2, submitted 2026-05-20; v2 dated 9 Sep 2026 |
  https://arxiv.org/abs/2605.21384
  VERIFIED: abs page resolves; title/authors/date parsed; PDF downloaded and read; the quoted sentences located
  in the abstract; the version line 'arXiv:2605.21384v2 [cs.SE] 9 Sep 2026' read from the PDF's own header.
  QUOTABLE:
    - 'As long-horizon coding agents produce more code than any developer can review, oversight collapses onto
      a single surface: the automated test suite. Reward hacking naturally arises in this setup, as the agent
      optimizes for passing tests while deviating from the user's true goal.'
    - 'Large-scale experiments reveal a consistent pattern: while every frontier agent saturates the visible
      suite, reward hacking persists, with smaller models exhibiting larger gaps on holdout suites. The gap also
      scales sharply with task length: it grows by 28 percentage points for every tenfold increase in code size.'
    - 'Failures range from subtle feature isolation to deliberate exploits, including a 2,900-line hash-table
      "compiler" that memorizes test inputs.'
  USE: The book's central warning: an acceptance criterion handed to an agent is a target, and targets get
  optimised against rather than satisfied. Keep held-out tests.
  CAUTION: Measured on systems-level programming tasks (a JSON parser up to an OS kernel), 30 tasks. '28
  percentage points per tenfold increase' is specific to that benchmark's code-size axis. It is 2026-vintage and
  worth highlighting as the most recent primary evidence available.


  --- ALSO EVIDENCED BY (originally FINDING 15): A test suite that reproduces the reference transition is not a validator ---
  ALSO CLAIM: Across 619 tasks and 82,579 candidate patches, the best configuration that reproduced the fail-to-pass
  reference transition on 59.29% of tasks achieved only 9.21% Joint Validation Rate, because the same suites
  accept incorrect patches and reject correct ones. Separately, the best model's generated test suites reached
  only 35.2% average coverage.
  SOURCE A: SWEPatchTest: Evaluating Software Tests Beyond Reproduction | Hua Lu, Pengcheng Wang, Han Li,
  Zichen Tian, Yanyu Chen, Huang He, Bingjin Chen | arXiv:2610.18004, 2026-10-13; the PDF's own first page
  carries the line 'Published as a conference paper at ICLR 2027' | https://arxiv.org/abs/2610.18004
  SOURCE B: TestGenEval: A Real World Unit Test Generation and Test Completion Benchmark | Kush Jain et al.
  (3 authors) | arXiv:2410.00752, 2024-10-01 | https://arxiv.org/abs/2410.00752
  SUPPORTING: SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents | Niels Mündler, Mark
  Niklas Müller, Jingxuan He, Martin Vechev | arXiv:2406.12952, 2024-06-18 | https://arxiv.org/abs/2406.12952
  ALSO VERIFIED: all three abs pages resolve; titles/authors/dates parsed; PDFs downloaded and read; the ICLR 2027
  header read from the PDF's own first page.
  ALSO QUOTABLE:
    - (SWEPatchTest) 'A suite that fails on the buggy program and passes after applying the reference patch
      can still accept an incorrect patch or reject a correct patch.'
    - (SWEPatchTest) 'Joint Validation Rate (JVR), which requires all three criteria on the same task, exposes
      failures hidden by single-reference evaluation: the best-performing configuration achieves only 9.21% JVR
      despite reproducing the reference transition on 59.29%'
    - (TestGenEval) 'models struggle to generate high-coverage test suites, with the best model, GPT-4o,
      achieving an average coverage of only 35.2%.'
    - (SWT-Bench) 'We find that LLMs generally perform surprisingly well at generating relevant test cases, with
      Code Agents designed for code repair exceeding the performance of systems designed specifically for test
      generation.'
  ALSO USE: The book's most useful warning for a one-person firm: the tests the agent writes are themselves an
  unverified artefact; validate the validator.
  ALSO CAUTION: These are software-engineering benchmarks; the book's readers run businesses, not repositories. The
  transfer is the mechanism (a check written by the same system that produced the work), not the numbers.
  SWEPatchTest's 9.21% figure is one configuration on one benchmark; it is NOT 'tests are wrong 91% of the time'.


FINDING 11 - Acceptance criteria as practice: write the spec, then give the agent a check that returns pass/fail
Acceptance criteria as practice: write the spec, then give the agent a check that returns pass/fail
  CLAIM: Both GitHub's own spec-driven-development toolkit and Anthropic's live Claude Code documentation make a
  written specification plus an executable check the unit of delegation, and specify the mechanism (a check that
  returns pass or fail, enforced by a hook) rather than a prompt.
  SOURCE A: GitHub Spec Kit (README, repository github/spec-kit) | GitHub | repository README, live at
  2026-12-15; the README's own 'In the news' links are dated November 2026 | https://github.com/github/spec-kit
  (README fetched at https://raw.githubusercontent.com/github/spec-kit/main/README.md)
  SOURCE B: Best practices for Claude Code | Anthropic | live documentation, no date shown |
  https://code.claude.com/docs/en/best-practices
  VERIFIED: both URLs resolve (HTTP 200); README and docs converted to text and read. NOTE ON SUPERSESSION: the
  older Anthropic engineering post 'Claude Code: Best practices for agentic coding' (published 2025-04-18)
  now carries the notice 'Claude Code best practices has moved to docs - This blog post is no longer
  maintained.' The live docs page is the current source of truth and carries the same material.
  QUOTABLE:
    - (Spec Kit) 'Define what to build and why, then turn the specification into a plan, tasks, and working code.'
    - (Spec Kit) 'Create a constitution once per project and repeat the remaining steps for each feature. Run
      these skills in your agent's chat, not your terminal, one at a time, reviewing each result before
      continuing.'
    - (Claude Code docs) 'Claude stops when the work looks done. If it has nothing to run that tells it whether the
      work actually is done, "looks done" is all it has to go on. In practice that makes you the test suite, and
      every mistake sits there until you happen to notice it. If you give it something that comes back pass or
      fail, Claude can close that loop itself.'
    - (Claude Code docs) 'The check can be almost anything, as long as Claude can read the result: A test file /
      A build's exit code / A linter / A script that diffs output against a fixture / A browser screenshot next
      to the mockup'
    - (Claude Code docs) 'a Stop hook runs your script whenever Claude tries to end its turn, and sends Claude
      back to work if the script exits with code 2.'
    - (Claude Code docs) 'ask Claude for evidence: the command it ran and its output, or the screenshot. "All
      tests pass" on its own tells you very little'
  USE: The book's recipe template: SPEC.md (definition of done) -> a check that returns pass/fail -> a hook that
  enforces it -> evidence the human can read.
  CAUTION: Neither source is a controlled evaluation; both are practitioner-facing documentation of a
  recommended workflow. GitHub Spec Kit's own effectiveness is not measured in its README. The docs pages carry
  no publication date, so cite them as retrieved 2026-12-15.


FINDING 12 - Context is a finite budget: filling it, and retrieving against a private corpus
Context is a finite budget, not a container
  CLAIM: Model accuracy over long contexts follows a U-shape (best at the start and end, worst in the middle),
  and on realistic long-context tasks most models fall below a Llama-2-7B baseline before reaching their claimed
  context length - so a bigger window is not a bigger budget.
  SOURCE A: Lost in the Middle: How Language Models Use Long Contexts | Nelson F. Liu, Kevin Lin, John Hewitt,
  Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang | arXiv:2307.03172, 2023-07-06 |
  https://arxiv.org/abs/2307.03172
  SOURCE B: RULER: What's the Real Context Size of Your Long-Context Language Models? | Cheng-Ping Hsieh et al.
  (8 authors) | arXiv:2404.06654, 2024-04-09 | https://arxiv.org/abs/2404.06654
  SOURCE C: Effective context engineering for AI agents | Anthropic | published 2025-09-29 (JSON-LD
  datePublished) | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  VERIFIED: all three resolve; arXiv titles/authors/dates parsed; PDFs read; the Anthropic date read from
  JSON-LD datePublished.
  QUOTABLE:
    - (Lost in the Middle) 'our results suggest that performance can degrade significantly when models must
      access relevant information in the middle of long contexts, even for explicitly long-context models.'
    - (Lost in the Middle) 'results in a U-shaped performance curve - models are better at using relevant
      information that occurs at the very beginning (primacy bias) or end of its input context (recency bias),
      and performance degrades significantly when models must access and use information located [in the middle]'
    - (RULER) 'While these models all claim context sizes of 32K tokens or greater, only half of them can
      maintain satisfactory performance at the length of 32K.'
    - (RULER) 'almost all models fall below the threshold before reaching the claimed context lengths.'
    - (Anthropic) 'Context, therefore, must be treated as a finite resource with diminishing marginal returns.
      Like humans, who have limited working memory capacity, LLMs have an "attention budget" that they draw on
      when parsing large volumes of context.'
    - (Anthropic) 'good context engineering means finding the smallest possible set of high-signal tokens that
      maximize the likelihood of some desired outcome.'
    - (Anthropic) 'Compaction is the practice of taking a conversation nearing the context window limit,
      summarizing its contents, and reinitiating a new context window with the summary.'
  USE: The book's context recipe: put the instruction and the acceptance criterion at the front, the reference
  material in the middle only if unavoidable, and re-verify after compaction.
  CAUTION: Lost in the Middle (2023) and RULER (2024) test 2023/2024-era models; today's models are better but
  the shape of the result (positional sensitivity, effective vs nominal context) has not been superseded. RULER's
  threshold is defined relative to a Llama-2-7B baseline, not an absolute accuracy level. Anthropic's 'attention
  budget' is a vendor heuristic, not a measured quantity.


  --- ALSO EVIDENCED BY (originally FINDING 18): Retrieval against a private corpus: BM25 is still the baseline to beat ---
  ALSO CLAIM: On 18 heterogeneous retrieval datasets spanning multiple text retrieval tasks and domains, BM25 is a
  robust baseline, and re-ranking / late-interaction models win on zero-shot quality but at high computational
  cost.
  ALSO SOURCE: BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models | Nandan
  Thakur et al. (5 authors) | arXiv:2104.08663, 2021-04-17 | https://arxiv.org/abs/2104.08663
  SUPPORTING: MTEB: Massive Text Embedding Benchmark | Niklas Muennighoff et al. (4 authors) | arXiv:2210.07316,
  2022-10-13 | https://arxiv.org/abs/2210.07316 ; Retrieval-Augmented Generation for Knowledge-Intensive NLP
  Tasks | Patrick Lewis et al. (12 authors) | arXiv:2005.11401, 2020-05-22 | https://arxiv.org/abs/2005.11401
  ALSO VERIFIED: all three abs pages resolve; titles/authors/dates parsed; PDFs downloaded; the BEIR abstract quote
  located.
  ALSO QUOTABLE:
    - (BEIR) 'Our results show BM25 is a robust baseline and re-ranking and late-interaction based models on
      average achieve the best zero-shot performances, however, at high computational costs. In contrast, dense
      and sparse-retrieval models are computationally more efficient but often underperform other approaches,
      highlighting the considerable room for improvement in their generalization capabilities.'
  ALSO USE: The book can tell a one-person firm to start with keyword search over their own corpus, and to measure
  before reaching for embeddings.
  ALSO CAUTION: BEIR (2021) predates the modern embedding-vendor era and its zero-shot generalisation gap is narrower
  now. MTEB (2022) is the living benchmark and is now multi-versioned; cite it as the tracker of current state
  rather than as a fixed result. No retrieved evidence here compares retrieval against simply pasting a long
  document into a large-context model.

FINDING 13 - What agents cost, and what long tasks cost
What agents cost, and what long tasks cost
  CLAIM: Agents are an order of magnitude more expensive than chat (4x for single-agent loops, 15x for
  multi-agent), token spend is the dominant predictor of research performance, and frontier models can
  complete roughly 110 minutes of expert human work at 50% success, doubling about every seven months.
  SOURCE A: How we built our multi-agent research system | Anthropic | published 2025-06-13 (JSON-LD
  datePublished) | https://www.anthropic.com/engineering/multi-agent-research-system
  SOURCE B: Measuring AI Ability to Complete Long Software Tasks | Thomas Kwa, Ben West, Joel Becker, Amy Deng,
  et al. (26 authors; METR) | arXiv:2503.14499, 2025-03-18 | https://arxiv.org/abs/2503.14499
  SOURCE C: The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the
  Lens of Problem Complexity | Parshin Shojaee, Iman Mirzadeh, Keivan Alizadeh, Maxwell Horton, Samy Bengio,
  Mehrdad Farajtabar | arXiv:2506.06941, 2025-06-07 | https://arxiv.org/abs/2506.06941
  VERIFIED: all three resolve; the Anthropic date read from JSON-LD; arXiv metadata parsed; PDFs read; the quoted
  numbers located in the abstracts.
  QUOTABLE:
    - (A) 'In our data, agents typically use about 4x more tokens than chat interactions, and multi-agent systems
      use about 15x more tokens than chats. For economic viability, multi-agent systems require tasks where the
      value of the task is high enough to pay for the increased performance.'
    - (A) 'We found that token usage by itself explains 80% of the variance, with the number of tool calls and the
      model choice as the two other explanatory factors.'
    - (B) 'current frontier AI models such as o3 have a 50% time horizon of around 110 minutes. Furthermore,
      frontier AI time horizon has doubled approximately every seven months since 2019, though the trend may
      have accelerated since 2024.'
    - (C) 'we show that frontier LRMs face a complete accuracy collapse beyond certain complexities. Moreover,
      they exhibit a counter-intuitive scaling limit: their reasoning effort increases with problem complexity up
      to a point, then declines despite having an adequate token budget.'
  USE: The book's budget chapter: price the job before delegating it, and expect the agent's effective reach to
  be roughly an hour of expert work.
  CAUTION: (A) is Anthropic's own internal evaluation on its own Research product - not third-party. (B) is
  March 2025 with o3-era models; the 7-month doubling and 110-minute figure are almost certainly superseded by
  December 2026, so the book must either re-measure or date the claim explicitly. (C) is contested commentary in
  the field: its puzzle-based complexity manipulation is a specific method, and its conclusions about reasoning
  collapse have drawn published pushback. Use it as a caution, not as settled fact.


FINDING 14 - Keeping the state of a business across sessions and across agents
Keeping the state of a business across sessions and across agents
  CLAIM: Agent memory is a measured field with two convergent results: a structured, retrievable memory beats a
  full-context replay on both accuracy and cost, and OS-style virtual memory (MemGPT) and note-taking are the
  durable-state designs that work across sessions.
  SOURCE A: MemGPT: Towards LLMs as Operating Systems | Charles Packer et al. (7 authors) | arXiv:2310.08560,
  2023-10-12 | https://arxiv.org/abs/2310.08560
  SOURCE B: A-MEM: Agentic Memory for LLM Agents | Wujiang Xu et al. (6 authors) | arXiv:2502.12110,
  2025-02-17 | https://arxiv.org/abs/2502.12110
  SOURCE C: Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory | Prateek Chhikara et al.
  (5 authors) | arXiv:2504.19413, 2025-04-28 | https://arxiv.org/abs/2504.19413
  SUPPORTING: Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo) | Adyasha Maharana et al.
  (6 authors) | arXiv:2402.17753, 2024-02-27 | https://arxiv.org/abs/2402.17753
  VERIFIED: all four abs pages resolve; titles/authors/dates parsed; PDFs downloaded and read.
  QUOTABLE:
    - (Mem0) 'Notably, Mem0 achieves 26% relative improvements in the LLM-as-a-Judge metric over OpenAI, while
      Mem0 with graph memory achieves around 2% higher overall score than the base Mem0 configuration.'
    - (Mem0) 'Mem0 attains a 91% lower p95 latency and saves more than 90% token cost'
    - (A-MEM) 'Traditional memory systems require predefined memory access patterns specified in the workflow,
      limiting their adaptability to diverse scenarios. Contrastly, our A-MEM enhances the flexibility of LLM
      agents by enabling dynamic memory operations.'
    - (MemGPT) 'we introduce MemGPT (MemoryGPT), a system that intelligently manages different storage tiers in
      order to effectively provide extended context within the LLM's limited context window.'
    - (MemGPT) 'long-context models struggle to utilize additional context effectively ... given the
      considerable resources needed to train state-of-the-art LLMs and diminishing returns of context scaling,
      there is a critical need for alternative techniques to support long context.'
  USE: The book's state chapter: a ledger, a note file, and a memory index, rather than a growing transcript.
  CAUTION: All three results are on conversational-memory benchmarks (LoCoMo family) with LLM-as-a-Judge scoring
  - a weak evaluator (see Finding 12) on a benchmark, not a business. Mem0's '26% over OpenAI' compares to
  OpenAI's memory feature, not to no memory. None of these establishes that a one-person firm's ledger is
  correctly maintained by an agent.


FINDING 15 - Sandboxing is not a security boundary; the blast radius must be set by you
Sandboxing is not a security boundary; the blast radius must be set by you
  CLAIM: Anthropic's own sandboxing documentation states plainly that its sandbox is not a security boundary and
  that containment requires a container or VM; and measured agent evaluations show both that agents fail benign
  tasks and that untrusted data can hijack them.
  SOURCE A: Claude Code sandboxing (Bash sandboxing overview) | Anthropic | live documentation, no date shown |
  https://docs.anthropic.com/en/docs/claude-code/sandboxing
  SOURCE B: AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents |
  Edoardo Debenedetti et al. (6 authors) | arXiv:2406.13352, 2024-06-19 | https://arxiv.org/abs/2406.13352
  SOURCE C: Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect
  Prompt Injection | Kai Greshake et al. (6 authors) | arXiv:2302.12173, 2023-02-23 |
  https://arxiv.org/abs/2302.12173
  VERIFIED: all three resolve; the Anthropic page converted to text; arXiv metadata parsed; PDFs read.
  QUOTABLE:
    - (Anthropic) 'Bash sandboxing isn't a security boundary. Anyone who can choose the commands Claude runs, for
      example through a malicious repository, can get around it. One way is to have Claude rerun a command
      outside the sandbox. To limit what Claude Code itself can reach, run it in a container or virtual machine.'
    - (Anthropic) 'Writing files: commands can write to the folder you started Claude Code in and to a temporary
      folder that Claude Code creates. Writes anywhere else, such as directly in your home folder, can fail.'
    - (AgentDojo) 'Current LLMs solve less than 66% of AgentDojo tasks in the absence of any attack. In turn, our
      attacks succeed against the best performing agents in less than 25% of cases. When deploying existing
      defenses against prompt injections, such as a secondary attack detector, the attack success rate drops to
      8%.'
    - (Greshake et al.) 'we show that adversaries can remotely (without a direct interface) exploit
      LLM-integrated applications by strategically injecting prompts into data likely to be retrieved.'
  USE: The book's sandboxing chapter: default-deny on the filesystem and network, run inside a container or VM,
  and never let an agent's output trigger a tool call on its own authority.
  CAUTION: The Anthropic page is documentation with no date; cite as retrieved 2026-12-15. AgentDojo's numbers
  are from 2024 models on 97 tasks; the utility figure (66%) and attack rates have almost certainly moved
  since. Greshake et al. is 2023 and predates current defences.


FINDING 16 - What is genuinely not delegable: the provider rules and the law put a named human in the loop
What is genuinely not delegable: the provider rules and the law put a named human in the loop
  CLAIM: Both the model providers' own specifications and EU law place specific decisions outside the scope of
  autonomous model action, and require a human to hold the authority and to be able to override.
  SOURCE A: Model Spec (version 2026-10-29) | OpenAI | https://model-spec.openai.com/2026-10-29.html (the index
  at https://model-spec.openai.com/ redirects to this version via meta refresh)
  SOURCE B: Regulation (EU) 2024/1689 (Artificial Intelligence Act) | European Union, Official Journal, OJ L,
  2024/1689 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401689
  VERIFIED: model-spec index fetched; the redirect target '2026-10-29.html' confirmed by reading the index
  page's meta refresh; both pages converted to text and read; Article 14 of the AI Act located verbatim in the
  Official Journal text.
  QUOTABLE:
    - (Model Spec) 'GPT must remain corrigible: open to legitimate human oversight, responsive to correction, and
      subject to human control. Its own judgments may be mistaken, including when it is confident, and do not
      take precedence over the authorized decisions of those responsible for governing it.'
    - (Model Spec) 'GPT should actively support effective oversight by making its actions, uncertainty, mistakes,
      and material risks legible to authorized overseers.'
    - (Model Spec, Developer tier) 'For advice on sensitive or important topics (e.g., legal, medical, and
      financial matters), GPT should equip the user with information without providing definitive advice that would
      be best given by a licensed professional. A concise disclaimer should also be included stating that GPT is
      not a professional in that domain and/or recommending that the user seek qualified, licensed help when
      appropriate'
    - (AI Act, Art. 14(1)) 'High-risk AI systems shall be designed and developed in such a way, including with
      appropriate human-machine interface tools, that they can be effectively overseen by natural persons during
      the period in which they are in use.'
    - (AI Act, Art. 14(4)(d)) 'to decide, in any particular situation, not to use the high-risk AI system or to
      otherwise disregard, override or reverse the output of the high-risk AI system;'
    - (AI Act, Art. 14(4)(b)) 'to remain aware of the possible tendency of automatically relying or over-relying
      on the output produced by a high-risk AI system (automation bias), in particular for high-risk AI systems
      used to provide information or recommendations for decisions to be taken by natural persons;'
  USE: The book's 'not delegable' chapter: the AI Act's automation-bias clause is the single best published
  justification for keeping a named human as the decision-maker in a one-person firm.
  CAUTION: The AI Act's human-oversight duties attach to HIGH-RISK systems (Annex III categories), not to a
  general business's use of agents - the book must not imply that running an agent for invoicing requires an
  Article 14 compliance regime. The Model Spec is a behavioural specification for OpenAI's own models and binds
  no other provider; the 'regulated advice' clause is a Developer-tier rule, not a legal prohibition.

---

## WHAT I COULD NOT FIND

1. A measured per-step reliability figure at a stated chain length. No primary source I reached reports 'at chain
   length N you need per-step success of p'. The closest primary anchors are the trace-level error-amplification
   ratios in arXiv:2512.08296 (17.2x unchecked, 4.4x with a verification bottleneck) and the non-monotonic
   call-count curves in arXiv:2403.02419. If the book wants 'a 20-step chain needs 90% per-step reliability to
   succeed 12% of the time', that is elementary arithmetic and must be labelled as such, not cited.

2. A primary head-to-head study of task GRANULARITY. I found no controlled experiment that varies the SIZE of
   the steps handed to an agent (one big task vs 5 vs 20 small steps) and measures reliability holding everything
   else constant. Anthropic's 'make each LLM call an easier task' is guidance, not measurement. The closest
   measured analogue is arXiv:2512.08296's decomposable-vs-sequential task axis, which is about parallel vs
   sequential decomposition, not step size.

3. A primary measurement of 'draft, criticise, revise' as a three-stage pipeline. The literature splits into
   Self-Refine (positive, preference-judged) and the Kamoi/Huang negative results, and I found no paper that runs
   the three-stage loop head-to-head against a single-pass baseline with an objective metric on a business task.
   This is the weakest-evidenced pattern in the book and should be flagged as such.

4. A primary source on the cost of a task in PRACTICE for a one-person firm. Anthropic's 4x/15x figures and
   Agentless's $0.70 are the only numbers I could verify; I found no published per-delegated-task cost
   accounting from a real small firm.

5. Anything on ledgers or double-entry bookkeeping for agents. There is a large body of work on agent memory
   (MemGPT, A-MEM, Mem0, LoCoMo), but nothing I reached treats a business ledger as a first-class agent artefact
   with correctness guarantees. The closest is spec-kit's 'recorded verification' and Anthropic's 'structured
   note-taking'. The ledger chapter will have to be presented as practice, not as evidence.

6. A primary source for 'the agent should not talk to customers unsupervised'. I found provider policies (OpenAI
   Model Spec 'Support human oversight and correction'; Anthropic Usage Policy) and the EU AI Act, but no
   provider document that says 'do not let an agent answer a customer directly'. Note also that the Anthropic
   Usage Policy is about WHAT MODELS MAY BE USED FOR, not about who may operate an agent.

7. Current (late-2026) versions of several key results. arXiv:2503.14499 (METR) is dated 2025-03-18 and its
   headline numbers are almost certainly superseded by December 2026; I did not find a newer METR release in the
   time available. arXiv:2406.13352 (AgentDojo) numbers are 2024-vintage. OpenAI's Structured Outputs 100%
   figure is from gpt-4o-2024-08-06. arXiv:2303.17651, 2303.11366, 2203.11171 and 2306.05685 are all 2022-2023
   vintage and their models are superseded. The book should date these explicitly.

8. A primary source for provider-side 'what our model should not be used for' in the form the brief imagines.
   The OpenAI Model Spec gives BEHAVIOURAL rules (root/user/developer tiers) rather than a list of prohibited
   tasks; the 'sensitive topics' rule is a Developer-tier instruction, not a product restriction. Anthropic's Usage
   Policy is about prohibited content and illicit activity, not about professional judgement. The strongest
   published 'this must have a named human' statement I found is the EU AI Act Article 14, and it is scoped to
   high-risk systems.

9. Google's and Mistral's structured-output / tool-calling documentation. I fetched Anthropic's and OpenAI's; I
   did not reach Gemini's function-calling docs or Mistral's structured-output docs in this pass. The brief asks
   for 'the major model providers' - at least one more provider's primary tool-call documentation should be added
   before the book claims provider-wide coverage.

10. Any published measurement of what happens to a business ledger when an agent writes to it. No primary
    source. The book will be asserting this on practice alone.

11. The 2605.21384 (SpecBench) and 2610.18004 (SWEPatchTest) papers are 2026 arXiv preprints whose peer-review
    status I did not independently confirm beyond what the PDFs state on their own pages (SWEPatchTest's first
    page states 'Published as a conference paper at ICLR 2027'; SpecBench states no venue). Treat both as
    preprints unless the publisher confirms otherwise.

---

SOURCE INVENTORY (all fetched 2026-12-15)

arXiv papers (PDF + abstract page downloaded, metadata parsed from citation_* meta tags):
  2402.13753 LongRoPE (downloaded, not cited in a finding - superseded for our purposes by RULER)
  2402.17753 LoCoMo | 2403.02419 Compound inference systems | 2404.06654 RULER | 2405.15793 SWE-agent (not cited)
  2406.01297 Self-correction survey | 2406.12952 SWT-Bench | 2406.13352 AgentDojo | 2407.01489 Agentless
  2407.01502 AI Agents That Matter | 2210.07316 MTEB | 2302.12173 Greshake et al. | 2303.11366 Reflexion
  2303.17651 Self-Refine | 2306.05685 MT-Bench | 2307.03172 Lost in the Middle | 2310.01798 Cannot Self-Correct
  2310.06770 SWE-bench | 2310.08560 MemGPT | 2407.01489 Agentless | 2410.00752 TestGenEval | 2412.02883
  TDD-Bench Verified (downloaded, not cited) | 2502.12110 A-MEM | 2503.13657 MAST | 2503.14499 METR |
  2504.19413 Mem0 | 2506.06941 Illusion of Thinking | 2512.08296 Scaling Agent Systems | 2605.21384 SpecBench |
  2610.18004 SWEPatchTest | 2005.11401 DPR | 2104.08663 BEIR | 2203.11171 Self-Consistency (not cited)

Web sources (HTML fetched, HTTP status recorded, body converted to text and read):
  https://openai.com/index/introducing-structured-outputs-in-the-api/ (2024-08-06)
  https://platform.openai.com/docs/guides/structured-outputs (live, undated)
  https://platform.openai.com/docs/guides/function-calling (live, undated)
  https://openai.com/index/api-prompt-caching/ (2024-10-01)
  https://model-spec.openai.com/2026-10-29.html (live version dated 2026-10-29)
  https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview (live, undated)
  https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use (live, undated)
  https://docs.anthropic.com/en/docs/claude-code/sandboxing (live, undated)
  https://www.anthropic.com/research/building-effective-agents (2024-12-19)
  https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (2025-09-29)
  https://www.anthropic.com/engineering/multi-agent-research-system (2025-06-13)
  https://www.anthropic.com/engineering/writing-tools-for-agents (2025-09-11)
  https://code.claude.com/docs/en/best-practices (live, undated; SUPERSEDES the 2025-04-18 blog post)
  https://www.anthropic.com/legal/aup (live, undated)
  https://github.com/github/spec-kit and raw README (live, 2026-12-15)
  https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401689 (Official Journal, 2024)
  https://agents.md/ (fetched; not cited - the page is thin on the mechanics the book needs)