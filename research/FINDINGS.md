# The findings

Consolidated from the eight research reports in `research/findings/`. Every
source is in `research/source_ledger.md`, with the way it was checked.

This document says what the evidence supports, what it does not, and what
the book must therefore not claim. It is the argument the book will be
built from, written before the book, so that the book follows the evidence
rather than the other way round.

## The working hypothesis

The book opens from a proposition the owner gave it: that agents are the
new workers, and that the unit of analysis is the one-person business.
The research was commissioned to test that proposition, not to defend it.

**The proposition survives, but not in the form it was offered.** A single
person operating a fleet of agents can do work that was previously the
preserve of a firm — this is measurable, and the effect is largest exactly
where the evidence is strongest. But three of the load-bearing parts of the
popular version of the story do not survive contact with the primary
record: there is no count of one-person companies anyone has published, the
buyers of agent-assisted work do not get a discount for it, and the
measured frontier of what an agent can finish unaided is roughly forty hours
at half reliability — which is not the same as *reliably*.

The book will therefore be about a narrower and more useful thing: **what a
person actually has to do to make a fleet of agents into a business**, and
where that stops being possible.

## 1. The firm: the form is settled, the odds are not

The legal plumbing for a single owner is well understood and cheap in most
jurisdictions, and the primary sources are unambiguous about it.

- The EU's Single-Member Directive (89/667/EEC, 21 December 1989) is a
  1989 company-law coordination instrument for single-member private
  limited companies — not a device for AI startups, and not a claim about
  one-person companies. It is the reason a one-member SARL, BV, Sp. z o.o.
  and GmbH all exist.
- Germany offers the GmbH (EUR 25,000 notarial capital) or the UG
  (capital that must be paid in, with a statutory reserve of a quarter of
  the annual surplus). France offers the SASU and the SARL/EURL. Estonia
  offers the cheapest: EUR 2,500 minimum capital, reachable from outside
  the country through e-Residency. The UK allows one person to incorporate,
  at GBP 100 online, plus GBP 50 a year for the confirmation statement.
- In the United States a one-member LLC is a legal person distinct from its
  member — Wyoming's statute says so in one line — and is disregarded for
  federal tax by default, so it is not a separate taxpayer at all unless
  the owner elects otherwise. Entry costs USD 100 and USD 60 a year.

**The uncomfortable fact is in the business demography, not in the law.**
In 2023 the EU had **21,479,915 enterprises with zero employees** — 64.5% of
all **33,311,582** enterprises in the business economy. Those firms churned
far harder than the average firm: **2,916,161 births** and **2,235,301
deaths**, a combined rate of **23.98%** against **18.57%** for all
enterprises. Cohort survival for EU one-person enterprises was **78.9%**
after one year and **64.44%** after two. Eurostat's size-class series says
the same thing: one-year survival of the 2022 cohort was **79.96%** for
zero-employee enterprises, **86.61%** for one-to-four, **90.44%** for
five-to-nine, **89.77%** for ten or more, **81.17%** for all sizes. The
death rate of zero-employee enterprises rose from 10.41% to 11.73% between
2023 and 2024 while the one-to-four class rose from 5.05% to 5.98% and the
all-sizes rate from 8.07% to 9.20%. Firms with no employees are the *least*
likely to survive and the *most* likely to die, of any size class.

(The two survival figures are not in conflict: they are two indicators of
the same Eurostat dataset. The 78.9% and 64.44% are cohort survival — the
survivors of a given birth year at one and two years of age. The 79.96% and
its neighbours are the survival rate of the 2022 cohort. The book will use
the cohort figures for the one-person case, because a reader asking
"will my firm still exist in two years" is asking a cohort question, and
will print the size-class table beside it.)

Micro firms are 94.4% of EU enterprises and account for about 19.5% of
business-economy value added. That gap is what a one-person firm is trying
to close, and nothing found here says agent labour closes it faster than
the owner does.

**And the United States will not give you the failure rate.** The Census
Bureau's own definition is precise and restrictive — no paid employees,
annual receipts of $1,000 or more, subject to federal income tax — but
official US statistics do not currently publish reliable entry, exit or
survival rates for nonemployer businesses. The book's US survival
statements therefore have to be absent, not inferred.

This is the single most important correction the book has to make to the
story it was commissioned to tell. It does not mean a one-person firm is a
bad idea; it means the failure rate of the thing being proposed is higher
than the failure rate of the alternative, and no evidence found here says
agents change that.

**How many one-person companies there are: nobody has published it.** The
closest measured facts are the census nonemployer statistics for the
United States (individual proprietorships 27,644,187, of 31,985,874
businesses with no paid employees) and the UK business population estimate
(4.27 million of 5.69 million private-sector businesses employ nobody, and
the statistical convention counts a company with one employee director as
having no employees). These are *no-employee* counts, not *one-person-owner*
counts, and the book must not present them as the latter.

**The one-person-firm datasets that do exist are vendor data, and they
point the wrong way for the thesis.** Stripe Atlas: solo founders were 63%
of the C corporations it formed in the second quarter of 2026, an all-time
high, and yet median initial six-month revenue in 2025 *fell* 23% year on
year while the top decile rose 19% — and the gap between them widened from
34 times to 61 times. Carta: solo founders formed 35% of the companies
incorporated on Carta in 2024 but only 17% of those that raised a venture
round. Both are the customers of one software vendor.

**And the essay that carries the claim is one sentence.** The June 2025
piece is Sam Altman's *The Gentle Singularity*, and the claim in it is a
single sentence about individual leverage by 2030. There is no memo, no
count, and no programme behind it.

## 2. The workers: what an agent is actually good for

This is the strongest evidence in the whole project, and it is measured.

- **Time horizon.** The measured frontier at the end of 2026 is roughly
  **40 hours** of human-equivalent work at **50%** reliability, doubling
  roughly every **3.6 months**. But METR's own author says a time horizon
  is *not* the length of time an AI can work independently, and that
  automating a task reliably typically needs about **98%+** success, not
  50%. The book will teach the distinction, because the forty-hour figure
  is the number that will be quoted out of context.
- **A reconciliation the ledger forced.** Two research passes reached the
  same paper and reported different frontiers: the arXiv abstract still
  prints the March 2025 figures — about 110 minutes, doubling every seven
  months — while METR's own Q4 2026 update reports a doubling every
  **3.61 months** and a pooled 50% horizon of **40 hours** for GPT-6 Astra
  and 39 hours for Opus 5.5. Both are primary; only one is current. The
  book prints the current figure and says where the stale one still
  circulates.
- **The simulated company.** In the best-performing run of a full workplace
  simulation, the agent completed **30%** of tasks autonomously.
- **The frontier is a cliff, not a slope.** Among 758 consultants, GPT-4
  users completed **12.2% more tasks** and were **25.1% faster** with
  better quality on tasks *inside* the model's capability frontier — and
  were **19% less likely** to be correct outside it. The book's operational
  rule follows from this: the operator's job is to find the frontier for
  each task, not to use the tool more.
- **Experience, not tools, is the scarce input.** In a randomised trial of
  16 experienced open-source developers, allowing early-2025 AI made them
  **19% slower per task** while they believed they had been sped up by
  **20%** — and outside experts predicted the slowdown. In a separate
  trial, ChatGPT cut time on mid-level professional writing by **40%** and
  raised assessed quality by **18%**, with the larger effect on the
  *less* experienced. Both point the same way: the tool compresses the
  experience curve, and only for people who have the experience to
  supervise it.
- **A single agent with no employees is not the same as a swarm.** Across
  260 controlled configurations on six benchmarks, adding agents moved
  single-agent performance anywhere from **+80.8%** to **−70.0%**, and the
  sign was predicted by measurable task features — decomposability and tool
  count — not by the number of agents. Tasks where single-agent accuracy
  already exceeds 45% get *negative* returns from more agents.
- **Multi-agent failure is catalogued.** 1,600+ annotated traces across
  seven frameworks yield a 14-mode taxonomy in three categories;
  *step repetition* is 15.7% of systems-design failures.
- **Self-critique without external feedback does not work.** The strongest
  measured verification results all involve feedback from *outside* the
  model: executable tests beat the model itself (Reflexion 91% pass@1 on
  HumanEval against GPT-4's 80%). More attempts is not more reliability —
  the retry curve bends down.

**The cost is multiplicative and the vendor sets the price.** Agents cost
roughly **4× a chat** for a single-agent loop and **15× for multi-agent**
systems, token spend is the dominant predictor of research performance,
and per-task agent prices are set by the vendor rather than by the
beneficiary. A published dollar cost for one *long-horizon* agent task does
not exist. What does exist is close: one published agent run on SWE-bench
Lite solved **32.00%** of real GitHub issues at **$0.70 per task** — so the
price of an agent task is a fraction of a dollar while two-thirds of tasks
still went undone. List token prices for current frontier models put a
single long agent run at cents to a few dollars, which makes inference a
trivial cost line next to the owner's own time. The book will show that
arithmetic from published per-token prices and say plainly that no
published figure exists for a long-horizon task.

## 3. The economics: nobody is being given a discount

This is the sharpest result in the project, and it is the one the book
will lead with in its second part.

- **Legal services.** Clio's operating data: among firms that adopted AI,
  *recorded billable time did not fall*. Adopters show utilisation 1.3
  percentage points higher, about 6% more billable activity across the
  hourly matters already on the books — and **solo and small firms gained
  most, more than 4% above comparable non-adopters**. The report itself
  labels this observational. A buyer of agent-assisted legal work pays
  the same or more, not less.
- **Creative work.** In an incentive-compatible experiment with 1,025
  participants, consumers paid *more* for AI-designed games ($0.47 against
  $0.37), and disclosing which was which made no difference.
- **Freelance work, measured at the point of purchase.** Fixed-price
  budgets for AI-related freelance postings were about **52% higher** after
  controlling for work subcategory and skill, hourly rates only about
  **1.5% higher**, and clients bought **41% more hours** per contract. The
  buyer does not get a discount; the buyer gets more of the work.
- **Accounting.** Among 486 accounting and bookkeeping firms, **95%** are
  using or exploring AI and **27%** are solo practitioners — but only **one
  in five** can point to a measurable return.
- **Recruitment.** AI-written application material raised the chance of a
  hire by **8%**; an AI interview got recruiters to shortlist 17.5 to 20
  percentage points more candidates — and **75% of candidates dropped out**
  of that process.

**And the balance of use is augmentation, not automation.** In Anthropic's
own task-level usage data, **57%** of conversations are classified as
augmentation and **43%** as automation. That is a better description of what
a one-person firm with agents is doing than "replacing staff", and it is
consistent with the exposure numbers: about **15%** of all US worker tasks
could be completed significantly faster at the same quality with an LLM,
rising to between **47% and 56%** of tasks once software is in the loop. In
a field experiment across **66 firms and 7,137 knowledge workers**,
generative AI saved about **two hours of email per week per user** and cut
out-of-hours work, but did not measurably change customer satisfaction.

**The one-person gradient in adoption.** Nationally representative data:
AI use among businesses with four or fewer employees is **under 20%**,
against **37%** among firms with 250 or more. And in construction and
design, 41% of 601 firms use AI for everyday business tasks, but only
**1.7%** of businesses report AI in the production of goods.

## 4. The law: the human is the author, the licensee and the supervisor

Every professional body says the same thing in the same words: the
licensed human remains responsible for the output, must verify it, and must
supervise the agents set to work. ABA Formal Opinion 512, AMA Resolution
246, AICPA & CIMA. For a one-person firm the supervision duty cannot be
scaled down — the owner is the only supervisor, so review is a fixed cost
rather than a variable one. That is a structural fact of the arrangement and
the book will treat it as one.

- **Authorship.** In the United States a work must be authored by a human
  to attract copyright, and the human who prompts, operates or runs the
  model is the candidate author. A sole proprietor cannot claim *work made
  for hire* for work it commissions from a human freelancer without a
  written instrument covering one of nine listed categories. The United
  Kingdom is the outlier in the reader's favour: computer-generated works
  are protected, with the person who set up the arrangements deemed the
  author — and as of March 2026 the government has still not chosen which
  of its three options to adopt.
- **Output ownership is set by the provider, not by the law.** The terms
  usually assign output to the user while forbidding any claim that the
  output was human-made, and disclaim reliance on it as a sole source of
  truth.
- **The chatbot is the company.** In *Moffatt v. Air Canada* the tribunal
  said it in terms: it is the company that is liable, not the bot, and the
  airline's suggestion that a chatbot is a separate legal entity was
  described as a remarkable submission.
- **The first punishment was not about the AI.** *Mata v. Avianca* imposed
  a $5,000 sanction under the rules the firm was already subject to, for
  fake citations. The FTC fined DoNotPay $193,000 — for marketing claims
  about what the AI does, not for the AI failing.
- **Training on what you bought is defensible; taking it from pirate
  libraries is not.** The price of the latter is now a number: a
  **$1.5 billion** non-reversionary settlement fund over books downloaded
  from pirate sites, finally approved in July 2026.
- **The EU AI Act reaches a one-person company.** The owner is a
  *deployer*, and AI-literacy and transparency duties apply from 2025–26
  while the high-risk obligations phase in later. Article 14 requires that
  high-risk systems be effectively overseen by natural persons during use —
  a human review gate fixed into the legal stack, which a one-person firm
  must staff with itself.
- **The UK's two entry points are both cheap, and neither is free.** A sole
  trader may start trading with no registration at all, but must keep
  records and must register for Self Assessment once annual turnover passes
  **£1,000**. A one-person company may switch off the statutory audit
  requirement under Companies Act 2006 s.477 — but the option to demand an
  audit is retained, and so it rests with the owner. The exemption is from
  having accounts *audited*, not from producing them.
- **Colorado is the state-law test case.** SB 24-205 was postponed to
  August 2027 and exempted businesses with fewer than 250 employees and
  under $5 million in revenue — the businesses this book is about — and
  then rewritten in May 2026 to impose automated-decision-making
  disclosures from January 2027.
- **Insurance has not solved it either.** Most policies simply do not
  mention AI, so cover is ambiguous and priced as such.

## 5. The trades: ten sectors, one pattern

Each sector was researched separately and the pattern is the same.

| trade | what was measured |
|---|---|
| legal | GPT-4 cut legal-analysis time 24–32% with quality barely moving; recorded billable time did not fall |
| accounting | 95% adopting, 27% solo, 1 in 5 with measurable ROI |
| software | 19% slower with AI while believing 20% faster |
| education | Tutor CoPilot +4pp mastery, +9pp for weak tutors, about $20/tutor/year; unguarded GPT-4 +48% practice, −17% unaided exam |
| creative | +12.2% tasks, +25.1% faster inside the frontier, −19% correct outside it; buyers paid more |
| journalism | 56% of UK journalists use AI weekly; the reader-response trial runs to August 2027 and has published nothing |
| health | burnout 51.9% → 38.8% across 263 clinicians in 30 days; a therapy-chatbot RCT showed large symptom reductions against waitlist |
| ecommerce | FTC findings on surveillance pricing; pricing agents collude without communicating |
| recruitment | +8% hire probability from AI-written material; +17.5–20pp shortlist but 75% dropout |
| trades | 41% of 601 firms use AI for everyday tasks; 1.7% in production of goods |

**The single sharpest sector result is the guardrail.** In a randomised
trial of nearly a thousand high-school mathematics students, unguarded
access to GPT-4 raised practice grades by 48% and lowered later *unaided*
exam grades by 17%. An agent that makes the operator look good while making
the operator worse is the failure mode of the whole arrangement, and it is
the reason every recipe in this book ends with a check the owner runs
themselves.

**Named instances are instances, not patterns.** Levels publishes Photo AI
revenue; Shannon Davis' Etsy PNG shop reported $14,000 over three months;
PULSEHAUS describes itself as "one designer, AI-scale" with no published
numbers; Pin sells single-seat recruiter accounts. **No named solo
contractor, solo tutor, solo recruiter or solo accountant with published
agent-based numbers was found in any primary source.** The book will say so.

## What the evidence will not support

The book will not claim, because no primary source supports it:

1. That one-person companies are growing in number. There is no count.
2. That a one-person business is safer, more profitable or more ethical
   than a firm with employees. The evidence points the other way on survival.
3. That buyers pay less for agent-assisted work. The measured evidence
   says the same or more.
4. That agents will be good enough by a given date. The horizon moves; the
   reliability threshold (about 98%) does not move with it.
5. That the enterprise failure statistics describe one-person firms with
   agents. They describe no-employee firms, mostly without agents.
6. That a named, measured solo operator exists. None was found.

## What could not be found

Across all eight domains:

- No published dollar cost for one long-horizon agent task.
- No dataset linking a firm's headcount to its agent deployment.
- No solo-firm outcome data, and no price data, in any sector except legal
  and creative.
- No reader-response data for AI-written journalism (the trial has not
  reported).
- No cost of bias-audit compliance for a one-person firm; no solo-clinician
  outcome or liability data; no solo-seller margins.
- No price experiment in legal services; no price data in accounting,
  education, recruitment, ecommerce, trades or journalism.
- Sequoia's widely quoted percentage of solo-founded companies could not be
  found in any Sequoia primary document and will not be used.
- The claim that Klarna reversed its customer-service automation is press
  coverage. Klarna's own 2025 annual report announces no retreat: it says the
  assistant handled 80% of customer service chats in the year to 31 December
  2025 with no drop in consumer satisfaction.
- The much-quoted "95% of enterprise AI pilots fail" traces to a
  six-month preliminary study whose own text hedges its deployment
  figures.

## What this gives the book

Five claims, each with the evidence attached, each stated inside a recipe
where the reader can act on it:

1. **The agent buys time, not judgement, and only inside a frontier you
   have to find.** (+12.2% tasks and +25.1% speed inside the frontier;
   −19% correctness outside it.)
2. **Nobody is discounting your output.** (Recorded billable time did not
   fall among adopters; buyers paid more for AI-designed work.)
3. **The cost of the fleet is multiplicative and the review is the fixed
   cost.** (4× chat for one agent, 15× for many; the owner is the only
   supervisor.)
4. **A spec and an executable check are the unit of delegation.**
   (Self-correction without external feedback fails; executable tests
   beat the model; more attempts is not more reliability.)
5. **The firm with no employees has the worst survival rate of any size
   class, and nothing found here changes that.** (Eurostat 79.96% one-year
   survival against 86.61% for one-to-four; death rate 11.73% against
   5.98%.)

Claims 1–4 are about how to work. Claim 5 is about whether to. A book that
prints only the first four is an advert. The recipe form is what lets the
fifth sit in the same book as the others: each chapter's fifth part, *When
it goes wrong*, is where the failure modes and the limits live.
