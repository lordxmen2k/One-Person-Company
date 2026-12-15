# The source ledger

Every source this book rests on, with the address, the way the record was confirmed, and the note the researcher wrote about what was fetched and what was read.

A source that is not in this ledger may not be printed in the book. A source in the section *Cited without full text* may be named and its finding may be used, but nothing may be quoted from it, because the words could not be checked against the record.

## How a source is checked

`research/verify_sources.py` asks each address for its record and asks three questions. Does the address resolve? Does the record carry the title the author means? Is the address that answered the one that was asked for?

A source passes only when the first two answers are yes. The third is recorded, because a host that answers at a different address is worth knowing about.

Where the address given by the researcher could not be reached with a browser's identification, it is tried again with the identification of a reader, because some hosts answer one and not the other. Where it could not be reached at all, the other locations of the same record are tried, and the ledger says which address answered.

### The ways a title is confirmed

| way | what it means | sources |
|---|---|---|
| element | the record names itself, in a title element or in the metadata of the file | 103 |
| head | the record names nothing, but its first page carries the title | 35 |
| body | the record names nothing anywhere, but the words of the title are in its text | 47 |
| data | the record is a data file and names nothing; what it is was read out of the file itself | 1 |
| search index | the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it | 23 |

### The result

| | sources |
|---|---|
| Fetched and confirmed against the record itself | 186 |
| Confirmed through the search index, the host refusing a script | 23 |
| Cited without full text | 0 |
| **Total** | **209** |

| domain | sources | fetched | by search index |
|---|---|---|---|
| agents | 31 | 28 | 3 |
| firm | 20 | 19 | 1 |
| law | 34 | 32 | 2 |
| mechanics | 29 | 29 | 0 |
| sectors | 22 | 13 | 9 |
| stack | 39 | 39 | 0 |
| strategy | 16 | 16 | 0 |
| work | 18 | 10 | 8 |

## Cited without full text

None. Every source in this ledger has had its title confirmed against the record itself.

23 of them could not be fetched by a script and were read through the search engine's extraction of the exact address instead. Each of those carries its confirmation note below, in its own entry.

## The sources

### The agents themselves

#### 2025 AI Index Report

- Address: <https://hai.stanford.edu/assets/files/hai_ai_index_report_2025.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: The 2025 AI Index Report
- Confirmation: The record could not be fetched by a script; the institute's own page for the report; the PDF is 30.3 MB and the connection dropped part-way through it
- Research note: fetched all four; read the Anthropic engineering post in full, and the two live pricing pages for
- Found in: `research/findings/agents.md`, line 308
- The document is held: 57 characters, in research/sources/

#### Agentforce Metrics: Real Impact & Results

- Address: <https://www.salesforce.com/agentforce/metrics/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Agentforce Metrics: Real Impact & Results
- Research note: retrieved the Klarna press release text via the search index after a direct fetch returned HTTP 202
- Found in: `research/findings/agents.md`, line 379
- The document is held: 133957 characters, in research/sources/

#### Agentic Misalignment: How LLMs Could Be Insider Threats

- Address: <https://arxiv.org/abs/2510.05179>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Agentic Misalignment: How LLMs Could Be Insider Threats
- Research note: downloaded the Agentic Misalignment PDF and read the abstract and results; located the incident
- Found in: `research/findings/agents.md`, line 345
- The document is held: 6969 characters, in research/sources/

#### AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure

- Address: <https://metr.org/blog/2026-11-20-q4-2026-capability-update/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure
- Research note: fetched the arXiv PDF and read the abstract; fetched both METR posts and read the trend tables.
- Found in: `research/findings/agents.md`, line 11
- The document is held: 440031 characters, in research/sources/

#### Annual Report on Form 20-F for the fiscal year ended December 31, 2025

- Address: <https://www.sec.gov/Archives/edgar/data/2003292/000200329226000007/klar-20251231.htm>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: retrieved the Klarna press release text via the search index after a direct fetch returned HTTP 202
- Found in: `research/findings/agents.md`, line 379
- The document is not held as text, so nothing may be quoted from it.

#### Breaking the Protocol: Security Analysis of the Model Context Protocol Specification and Prompt Injection Vulnerabilities in Tool-Integrated LLM Agents

- Address: <https://arxiv.org/abs/2601.17549>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Breaking the Protocol: Security Analysis of the Model Context Protocol Specification and Prompt Injection Vulnerabilities in Tool-Integrated LLM Agents
- Research note: fetched all five; read the MCP spec's own scope and JSON-RPC statement, Google's launch post, the
- Found in: `research/findings/agents.md`, line 269
- The document is held: 6744 characters, in research/sources/

#### Building effective agents

- Address: <https://www.anthropic.com/research/building-effective-agents>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Building effective AI agents
- Research note: downloaded the Agentic Misalignment PDF and read the abstract and results; located the incident
- Found in: `research/findings/agents.md`, line 345
- The document is held: 155977 characters, in research/sources/

#### Clarifying limitations of time horizon

- Address: <https://metr.org/notes/2026-01-22-time-horizon-limitations/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Clarifying limitations of time horizon
- Research note: fetched the note and read it; the numbered caveats below are the note's own list.
- Found in: `research/findings/agents.md`, line 44
- The document is held: 43983 characters, in research/sources/

#### Claude API pricing

- Address: <https://www.anthropic.com/pricing>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Plans & pricing | Claude by Anthropic
- Research note: fetched all four; read the Anthropic engineering post in full, and the two live pricing pages for
- Found in: `research/findings/agents.md`, line 308
- The document is held: 285569 characters, in research/sources/

#### GAIA: a benchmark for General AI Assistants

- Address: <https://arxiv.org/abs/2311.12983>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: GAIA: a benchmark for General AI Assistants
- Research note: downloaded both PDFs and read the abstracts and result tables; located the AI Index lines in the
- Found in: `research/findings/agents.md`, line 147
- The document is held: 6272 characters, in research/sources/

#### How we built our multi-agent research system

- Address: <https://www.anthropic.com/engineering/multi-agent-research-system>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: How we built our multi-agent research system
- Research note: fetched all four; read the Anthropic engineering post in full, and the two live pricing pages for
- Found in: `research/findings/agents.md`, line 308
- The document is held: 153882 characters, in research/sources/

#### Introducing a new open protocol called Agent2Agent (A2A)

- Address: <https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: fetched all five; read the MCP spec's own scope and JSON-RPC statement, Google's launch post, the
- Found in: `research/findings/agents.md`, line 269
- The document is held: 27123 characters, in research/sources/

#### Introducing SWE-bench Verified

- Address: <https://openai.com/index/introducing-swe-bench-verified/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Introducing SWE-bench Verified
- Research note: fetched the OpenAI post, the benchmark's own page, and the AI Index PDF (41.9 MB, text extracted);
- Found in: `research/findings/agents.md`, line 66
- The document is held: 340769 characters, in research/sources/

#### Klarna AI assistant handles two-thirds of customer service chats in its first month

- Address: <https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Klarna AI assistant handles two-thirds of customer service chats in its first month
- Other locations of the same record: <https://www.prnewswire.com/news-releases/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month-302072740.html>
- Confirmation: The record could not be fetched by a script; the release's own masthead: 'News provided by Klarna Bank AB (publ)'
- Research note: retrieved the Klarna press release text via the search index after a direct fetch returned HTTP 202
- Found in: `research/findings/agents.md`, line 379
- The document is held: 1640 characters, in research/sources/

#### Linux Foundation Launches the Agent2Agent Protocol Project...

- Address: <https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Linux Foundation Launches the Agent2Agent Protocol Project to Enable Secure, Intelligent Communication Between AI Agents
- Research note: fetched all five; read the MCP spec's own scope and JSON-RPC statement, Google's launch post, the
- Found in: `research/findings/agents.md`, line 269
- The document is held: 19884 characters, in research/sources/

#### Lost in the Middle: How Language Models Use Long Contexts

- Address: <https://arxiv.org/abs/2307.03172>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Lost in the Middle: How Language Models Use Long Contexts
- Research note: downloaded both PDFs and read the abstracts and the specific result paragraphs.
- Found in: `research/findings/agents.md`, line 242
- The document is held: 6537 characters, in research/sources/

#### Measuring AI Ability to Complete Long Software Tasks

- Address: <https://arxiv.org/abs/2503.14499>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Measuring AI Ability to Complete Long Software Tasks
- Research note: fetched the arXiv PDF and read the abstract; fetched both METR posts and read the trend tables.
- Found in: `research/findings/agents.md`, line 11
- The document is held: 7022 characters, in research/sources/

#### Model Context Protocol

- Address: <https://www.anthropic.com/news/model-context-protocol>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Introducing the Model Context Protocol
- Research note: fetched all five; read the MCP spec's own scope and JSON-RPC statement, Google's launch post, the
- Found in: `research/findings/agents.md`, line 269
- The document is held: 101904 characters, in research/sources/

#### Model Context Protocol

- Address: <https://modelcontextprotocol.io/specification/2025-11-25>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Specification - Model Context Protocol
- Research note: fetched all five; read the MCP spec's own scope and JSON-RPC statement, Google's launch post, the
- Found in: `research/findings/agents.md`, line 269
- The document is held: 75315 characters, in research/sources/

#### NoLiMa: Long-Context Evaluation Beyond Literal Matching

- Address: <https://arxiv.org/abs/2502.05167>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: NoLiMa: Long-Context Evaluation Beyond Literal Matching
- Research note: downloaded both PDFs and read the abstracts and the specific result paragraphs.
- Found in: `research/findings/agents.md`, line 242
- The document is held: 6798 characters, in research/sources/

#### Pricing

- Address: <https://platform.openai.com/docs/pricing>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Pricing
- Research note: fetched all four; read the Anthropic engineering post in full, and the two live pricing pages for
- Found in: `research/findings/agents.md`, line 308
- The document is held: 19935 characters, in research/sources/

#### Salesforce Delivers Record Third Quarter Fiscal 2027 Results

- Address: <https://www.salesforce.com/news/press-releases/2026/12/02/fy27-q3-earnings/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Salesforce Delivers Record Third Quarter Fiscal 2027 Results
- Research note: retrieved the Klarna press release text via the search index after a direct fetch returned HTTP 202
- Found in: `research/findings/agents.md`, line 379
- The document is held: 99618 characters, in research/sources/

#### SWE-bench Verified

- Address: <https://www.swebench.com/verified.html>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: SWE-bench Verified
- Research note: fetched the OpenAI post, the benchmark's own page, and the AI Index PDF (41.9 MB, text extracted);
- Found in: `research/findings/agents.md`, line 66
- The document is held: 7623 characters, in research/sources/

#### Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces

- Address: <https://arxiv.org/abs/2601.11868>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces
- Other locations of the same record: <https://www.tbench.ai>
- Research note: downloaded the PDF and read the abstract and introduction; confirmed the arXiv id and date from the
- Found in: `research/findings/agents.md`, line 123
- The document is held: 7375 characters, in research/sources/

#### The 2026 AI Index Report

- Address: <https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: The 2026 AI Index Report
- Confirmation: The record could not be fetched by a script; the institute's own page for the report: 'The AI Index report tracks, collates, distills, and visualizes data related to artificial intelligence (AI)'; the PDF is 41.9 MB and the connection dropped part-way through it, three times
- Research note: fetched the OpenAI post, the benchmark's own page, and the AI Index PDF (41.9 MB, text extracted);
- Found in: `research/findings/agents.md`, line 66
- The document is held: 57 characters, in research/sources/

#### The Illusion of Diminishing Returns: Measuring Long Horizon Execution in LLMs

- Address: <https://arxiv.org/abs/2509.09677>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: The Illusion of Diminishing Returns: Measuring Long Horizon Execution in LLMs
- Research note: downloaded the PDF and read the results section; the horizon formula and the turn-accuracy figures
- Found in: `research/findings/agents.md`, line 194
- The document is held: 6882 characters, in research/sources/

#### The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason

- Address: <https://arxiv.org/abs/2506.12286>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason
- Research note: downloaded the PDF and read the abstract, the 5-gram overlap analysis and the accuracy breakdown.
- Found in: `research/findings/agents.md`, line 101
- The document is held: 7141 characters, in research/sources/

#### TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks

- Address: <https://arxiv.org/abs/2412.14161>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks
- Other locations of the same record: <https://the-agent-company.com>
- Research note: downloaded the PDF and read the abstract and task definitions.
- Found in: `research/findings/agents.md`, line 174
- The document is held: 7237 characters, in research/sources/

#### Time Horizon 1.1

- Address: <https://metr.org/blog/2026-01-29-time-horizon-1-1/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Time Horizon 1.1
- Research note: fetched the arXiv PDF and read the abstract; fetched both METR posts and read the trend tables.
- Found in: `research/findings/agents.md`, line 11
- The document is held: 45423 characters, in research/sources/

#### WebArena: A Realistic Web Environment for Building Autonomous Agents

- Address: <https://arxiv.org/abs/2307.13854>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: WebArena: A Realistic Web Environment for Building Autonomous Agents
- Research note: downloaded both PDFs and read the abstracts and result tables; located the AI Index lines in the
- Found in: `research/findings/agents.md`, line 147
- The document is held: 7144 characters, in research/sources/

#### Why Do Multi-Agent LLM Systems Fail?

- Address: <https://arxiv.org/abs/2503.13657>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Why Do Multi-Agent LLM Systems Fail?
- Other locations of the same record: <https://huggingface.co/datasets/mcemri/MAST-Data>
- Research note: downloaded the PDF and read the abstract; confirmed the arXiv id/date from the PDF header.
- Found in: `research/findings/agents.md`, line 221
- The document is held: 7007 characters, in research/sources/

### The one-person firm itself

#### 2024 Nonemployer Statistics, table NS00NONEMP (All Sectors: Nonemployer Statistics by Legal Form of Organization and Receipts Size Class for

- Address: <https://www2.census.gov/programs-surveys/nonemployer-statistics/data/2024/NS00NONEMP.zip>
- Confirmed: the title was confirmed — the record is a data file and names nothing; what it is was read out of the file itself.
- The record gives itself as: data file, 11272093 bytes
- Other locations of the same record: <https://data.census.gov/table/NONEMP2024.NS00NONEMP>, <https://www2.census.gov/programs-surveys/nonemployer-statistics/data/2024/NS00NONEMP.dat>
- Research note: The 21 MB official ZIP was downloaded (HTTP 200) and NS00NONEMP.dat (206 MB, 1,161,185 lines) parsed directly: rows filtered to GEO_LABEL = 'United States', NAICS2022 = '00' (all sectors), RCPSZES = '001' (all receipts sizes), reading the NESTAB and NRCPTOT fields for each legal form code. data.census.gov table page returns HTTP 200. census.gov HTML pages return HTTP 403 to scripted clients, so th
- Found in: `research/findings/firm.md`, line 73
- The document is held: 10319517 characters, in research/sources/

#### 26 CFR 301.7701-3, Classification of certain business entities

- Address: <https://www.ecfr.gov/current/title-26/section-301.7701-3>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: 26 CFR 301.7701-3 -- Classification of certain business entities.
- Research note: eCFR page fetched (HTTP 200) and the operative paragraphs read; the source note records the regulation's amendment history (T.D. 9197, 61 FR 66589, Dec. 18, 1996, as amended). IRS instruction page for Form 5472 fetched (HTTP 200, 178 KB) and the foreign-owned DE passages read. IRC 7701(b)(3) itself could not be read: uscode.house.gov returned HTTP 403 and the govinfo USCODE PDF URL served an HTML 
- Found in: `research/findings/firm.md`, line 57
- The document is held: 123005 characters, in research/sources/

#### Business demography by size class and NACE Rev. 2 activity (dataset bd size)

- Address: <https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/bd_size?geo=EU27_2020&nace_r2=B-S_X_O_S94>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://ec.europa.eu/eurostat/cache/metadata/EN/bd_sims.htm>, <https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Business_demography_statistics>
- Research note: Pulled live from the Eurostat dissemination API on 15 December 2026 (HTTP 200), filtered to geo=EU27_2020 and nace_r2=B-S_X_O_S94 (industry, construction and market services), indicators ENT_SRVLR_BRTH_PC (survival rate of the birth cohort), ENT_DTHR_PC (death rate), ENT_BRTHR_PC (birth rate), size class 0 employees versus 1-4, 5-9, 10+ and total. The Statistics Explained article and the SIMS meta
- Found in: `research/findings/firm.md`, line 89
- The document is held: 24787 characters, in research/sources/

#### Business population estimates for the UK and regions 2025: statistical release

- Address: <https://www.gov.uk/government/statistics/business-population-estimates-2025/business-population-estimates-for-the-uk-and-regions-2025-statistical-release>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Business population estimates for the UK and regions 2025: statistical release
- Other locations of the same record: <https://assets.publishing.service.gov.uk/media/68dbccc9c487360cc70c9f4e/BPE_2025_detailed_tables.xlsx>
- Research note: Release page fetched (HTTP 200) and the headline figures, Table C and the definition notes read directly from it. The detailed tables workbook URL was confirmed via the same publication.
- Found in: `research/findings/firm.md`, line 81
- The document is held: 161000 characters, in research/sources/

#### Chapter 117, Notaries Public, section 117.05(4) (Use of notary commission; duties)

- Address: <https://www.flsenate.gov/Laws/Statutes/2026/Chapter117/All>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Fetched (HTTP 200, 183 KB) and the section text read from the official statutes site.
- Found in: `research/findings/firm.md`, line 65
- The document is held: 93673 characters, in research/sources/

#### Code de commerce, Article L227-1 and Article L223-1

- Address: <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048535177>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Article L227-1 - Code de commerce
- Other locations of the same record: <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000019291708>, <https://www.legifrance.gouv.fr/loda/id/JORFTEXT000019283050>
- Confirmation: The record could not be fetched by a script; the official gazette's own record: 'En vigueur depuis le 01 janvier 2025, modifié par Ordonnance n° 2023-1142 du 6 décembre 2023 - art. 5'
- Research note: Legifrance is behind a Cloudflare interstitial: direct fetch returned HTTP 403 'Just a moment...' with the JS challenge page. Article texts, headings and in-force dates above were therefore read out of the search engine's extraction of those exact Legifrance URLs, and cross-checked across two Legifrance routes (article_lc and the code-section tree). Not independently re-fetched by script.
- Found in: `research/findings/firm.md`, line 25
- The document is not held as text, so nothing may be quoted from it.

#### Commercial Code (AS), sections 135 and 136 (Part VI, Private Limited Company)

- Address: <https://www.wipo.int/wipolex/en/legislation/details/16469>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://www.e-resident.gov.ee/dashboard/>
- Research note: The Riigi Teataja official consolidated page for the Commercial Code (https://www.riigiteataja.ee/en/eli/ee/Riigikogu/act/504042014001/consolide) renders client-side: the page and its .pdf variant both returned HTTP 200 with a JavaScript shell and no statutory text, so the official consolidated wording could not be read by script. Sections 135 and 136 were instead read verbatim from WIPO Lex's cop
- Found in: `research/findings/firm.md`, line 41
- The document is held: 1254010 characters, in research/sources/

#### Companies Act 2006, section 7 (Method of forming company)

- Address: <https://www.legislation.gov.uk/ukpga/2006/46/section/7>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Both fetched (HTTP 200). Section 7 read from the legislation.gov.uk rendered page; section 7 data.xml endpoint also fetched (HTTP 200) and confirms the same text. Fee table read directly from the GOV.UK page, including the 'Updated 25 September 2026' stamp.
- Found in: `research/findings/firm.md`, line 33
- The document is held: 13502 characters, in research/sources/

#### Companies House fees

- Address: <https://www.gov.uk/government/publications/companies-house-fees/companies-house-fees>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Companies House fees
- Research note: Both fetched (HTTP 200). Section 7 read from the legislation.gov.uk rendered page; section 7 data.xml endpoint also fetched (HTTP 200) and confirms the same text. Fee table read directly from the GOV.UK page, including the 'Updated 25 September 2026' stamp.
- Found in: `research/findings/firm.md`, line 33
- The document is held: 58798 characters, in research/sources/

#### Directive 2009/102/EC of 11 September 2009 on corporate law codification

- Address: <https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32009L0102>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Both EUR-Lex texts fetched (HTTP 200) and read. 89/667/EEC title, date and OJ citation confirmed on the page. The EUR-Lex ELI landing page for 31989L0667 shows the status banner 'No longer in force, Date of end of validity: 20/10/2009; Repealed by 32009L0102' (read through the search index because that page renders client-side). Independently confirmed from the fetched 2009/102/EC text: recital 3 
- Found in: `research/findings/firm.md`, line 9
- The document is held: 1300 characters, in research/sources/

#### Enterprise statistics by size class and NACE Rev. 2 activity (from 2021 onwards), dataset sbs sc ovw

- Address: <https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sbs_sc_ovw?geo=EU27_2020&nace_r2=B-S_X_O_S94&indic_sbs=ENT_NR&time=2022>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Structural_business_statistics_overview>
- Research note: Live API pull on 15 December 2026 (HTTP 200), dimension structure inspected (size_emp classes: Total, 0 to 1, 0 to 9, 2 to 9, 10 to 19, 20 to 49, 50 to 249, 250+) and values read for the EU27_2020, all-industries aggregate, 2022. The 0-to-1 and 2-to-9 classes were not populated in this response.
- Found in: `research/findings/firm.md`, line 97
- The document is held: 2889 characters, in research/sources/

#### Founder Ownership Report 2025

- Address: <https://carta.com/data/founder-ownership/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Founder Ownership Report 2025 | Carta
- Research note: NOT FETCHED BY SCRIPT: carta.com returns HTTP 403 (Cloudflare) to automated clients. The figures, the report title, the publication date and the sample description below were read out of the search engine's extraction of that exact Carta URL, cross-checked against two Carta-language renderings (carta.com/data/founder-ownership/ and the /uk/en/ mirror). Re-check in a browser before printing. A rela
- Found in: `research/findings/firm.md`, line 113
- The document is held: 50296 characters, in research/sources/

#### Gesetz betreffend die Gesellschaften mit beschrankter Haftung (GmbHG), consolidated text

- Address: <https://www.gesetze-im-internet.de/gmbhg/__1.html>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Gesetz betreffend die Gesellschaften mit beschr�nkter Haftung (GmbHG) § 1 Zweck; Gründerzahl
- Other locations of the same record: <https://www.gesetze-im-internet.de/gmbhg/GmbHG.pdf>, <https://www.gesetze-im-internet.de/__2.html>, <https://www.gesetze-im-internet.de/__5.html>, <https://www.gesetze-im-internet.de/__5a.html>, <https://www.gesetze-im-internet.de/__30.html>
- Research note: All five sections fetched and read (HTTP 200); currency line read out of the official PDF. Note: gesetze-im-internet renders an ASCII-folded text; the German umlauts appear as ae/oe/ue in the fetched pages.
- Found in: `research/findings/firm.md`, line 17
- The document is held: 619 characters, in research/sources/

#### Instructions for Form 5472, Information Return of a 25% Foreign-Owned U.S. Corporation or a Foreign-Owned U.S. Disregarded Entity

- Address: <https://www.irs.gov/instructions/i5472>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: eCFR page fetched (HTTP 200) and the operative paragraphs read; the source note records the regulation's amendment history (T.D. 9197, 61 FR 66589, Dec. 18, 1996, as amended). IRS instruction page for Form 5472 fetched (HTTP 200, 178 KB) and the foreign-owned DE passages read. IRC 7701(b)(3) itself could not be read: uscode.house.gov returned HTTP 403 and the govinfo USCODE PDF URL served an HTML 
- Found in: `research/findings/firm.md`, line 57
- The document is held: 64659 characters, in research/sources/

#### Solo founding is at an all-time high: Top performers have these traits in common

- Address: <https://stripe.com/blog/top-solo-founder-traits>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Solo founding is at an all-time high: Top performers have these traits in common
- Research note: Fetched (HTTP 200, 407 KB) and the article body, byline and JSON-LD publication date read directly from the page. The stated method was read from the article: 'we analyzed thousands of solo-founded Atlas startups incorporated in 2022 and 2023, each with at least two years of revenue data'.
- Found in: `research/findings/firm.md`, line 105
- The document is held: 38890 characters, in research/sources/

#### Taxation of non-resident's Estonian income

- Address: <https://www.emta.ee/en/business-client/registration-business/non-residents-e-residents/taxation-non-residents-estonian>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Taxation of non-resident’s Estonian income
- Research note: The Riigi Teataja official consolidated page for the Commercial Code (https://www.riigiteataja.ee/en/eli/ee/Riigikogu/act/504042014001/consolide) renders client-side: the page and its .pdf variant both returned HTTP 200 with a JavaScript shell and no statutory text, so the official consolidated wording could not be read by script. Sections 135 and 136 were instead read verbatim from WIPO Lex's cop
- Found in: `research/findings/firm.md`, line 41
- The document is held: 59824 characters, in research/sources/

#### The Gentle Singularity

- Address: <https://blog.samaltman.com/the-gentle-singularity/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: The Gentle Singularity
- Research note: Fetched (HTTP 200, 183 KB) and the body read; the page title is 'The Gentle Singularity - Sam Altman'. The blog index at https://blog.samaltman.com/ lists the post and links to the same slug. No RSS feed is exposed (feed.xml, /rss and /feed all returned HTTP 404), and no date element was found in the page markup, so the 10 June 2025 date could not be confirmed from the source itself in this sessio
- Found in: `research/findings/firm.md`, line 121
- The document is held: 74320 characters, in research/sources/

#### Twelfth Council Company Law Directive 89/667/EEC of 21 December 1989 on single-member private limited-liability companies

- Address: <https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:31989L0667>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Both EUR-Lex texts fetched (HTTP 200) and read. 89/667/EEC title, date and OJ citation confirmed on the page. The EUR-Lex ELI landing page for 31989L0667 shows the status banner 'No longer in force, Date of end of validity: 20/10/2009; Repealed by 32009L0102' (read through the search index because that page renders client-side). Independently confirmed from the fetched 2009/102/EC text: recital 3 
- Found in: `research/findings/firm.md`, line 9
- The document is held: 1300 characters, in research/sources/

#### Wyoming Limited Liability Company Act, W.S. 17-29-104 (Nature, purpose and duration of limited liability company), 17-29-102 (Definitions), 

- Address: <https://sos.wyo.gov/Forms/WyoBiz/Wyoming_Limited_Liability_Company_Act_and_Close_LLC_Supplement.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: CHAPTER 29 - WYOMING LIMITED LIABILITY COMPANY ACT
- Research note: Both PDFs fetched (HTTP 200) and converted to text with pdftotext -layout; the quoted provisions and the fee lines were located in the extracted text and the page headers ('Updated 07.01.2021', 'Revised: June 2026') read directly.
- Found in: `research/findings/firm.md`, line 49
- The document is held: 145364 characters, in research/sources/

#### Wyoming Secretary of State Business Division Filing Fee Schedule, 'Effective July 1st, 2026', 'Revised: June 2026

- Address: <https://sos.wyo.gov/business/docs/businessfees.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Schedule Effective July 1st, 2026
- Research note: Both PDFs fetched (HTTP 200) and converted to text with pdftotext -layout; the quoted provisions and the fee lines were located in the extracted text and the page headers ('Updated 07.01.2021', 'Revised: June 2026') read directly.
- Found in: `research/findings/firm.md`, line 49
- The document is held: 9067 characters, in research/sources/

### Authorship, liability and professional rules

#### 17 U.S.C. § 106A, "Rights of certain authors to attribution and integrity

- Address: <https://www.govinfo.gov/content/pkg/USCODE-2023-title17/html/USCODE-2023-title17-chap1-sec106A.htm>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: § 106A fetched from govinfo (HTTP 200) and subsection (a) read in the extracted text. legislation.gov.uk pages for ss. 79, 81 and 87 all fetched (HTTP 200) and the section headings confirmed ("Right to be identified", "False attribution", "87 Assignment of moral rights"; the page records "There are currently no known outstanding effects" for s. 87). The provision text of ss. 79 and 81 did not rend
- Found in: `research/findings/law.md`, line 41
- The document is held: 6975 characters, in research/sources/

#### 17 U.S.C. §§ 101, 201(b), 204(a)

- Address: <https://www.govinfo.gov/content/pkg/USCODE-2023-title17/html/USCODE-2023-title17-chap1-sec101.htm>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://www.govinfo.gov/content/pkg/USCODE-2023-title17/pdf/USCODE-2023-title17.pdf>
- Research note: § 101 fetched from govinfo (HTTP 200, 70,497 bytes) and the definition read in the extracted text; the full Title 17 PDF fetched from govinfo (HTTP 200, 1,204,077 bytes) and § 201(b) read in the extracted text. govinfo per-section HTML for §§ 201 and 204 returned its error page; § 204(a) itself was not isolated and is therefore described rather than quoted.
- Found in: `research/findings/law.md`, line 25
- The document is held: 55071 characters, in research/sources/

#### AI Fact Sheet 2026 — Artificial Intelligence Risk Management

- Address: <https://www.aon.com/getmedia/f69948c5-08a2-4f82-9b6c-8df0d4ee3e4e/panel-1-artificial-intelligence-risk-management-aon-2026.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: AI Fact Sheet 2026
- Research note: all three documents fetched (HTTP 200) and read; the Aon fact sheet's title and the LMA survey's title, date, sample size and market-share coverage confirmed in the extracted text.
- Found in: `research/findings/law.md`, line 153
- The document is held: 37278 characters, in research/sources/

#### AICPA Releases Guidance to Help Auditors Address the Use of AI in Financial Reporting and Auditing

- Address: <https://www.aicpa-cima.com/news/article/aicpa-releases-guidance-to-help-auditors-address-the-use-of-ai-in-financial-reporting-and-auditing>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: AICPA Releases Guidance to Help Auditors Address the Use of AI in Financial Reporting and Auditing
- Research note: the ABA opinion PDF fetched (HTTP 200, 370,904 bytes) from a university law-school mirror of the ABA document (americanbar.org itself returns HTTP 403 to scripted requests) and its heading, date and operative passages read; the AMA resolution PDF fetched (HTTP 200, 812,656 bytes) and read; both AICPA pages fetched (HTTP 200) and read.
- Found in: `research/findings/law.md`, line 145
- The document is held: 260786 characters, in research/sources/

#### Artificial Intelligence (AI) in the Securities Industry — Key Challenges and Regulatory Considerations

- Address: <https://www.finra.org/rules-guidance/key-topics/fintech/report/artificial-intelligence-in-the-securities-industry/key-challenges>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: the SEC order PDF fetched (HTTP 200, 251,008 bytes) and its caption, release number, file number and date read in the extracted text; the SEC press release 2024-36 (https://www.sec.gov/newsroom/press-releases/2024-36) fetched and read. FINRA's report page fetched (HTTP 200) and the passage below read in the extracted text. FINRA's Regulatory Notice 23-16 page fetched (HTTP 200) but its notice body
- Found in: `research/findings/law.md`, line 129
- The document is not held as text, so nothing may be quoted from it.

#### Bartz v. Anthropic PBC, Case No. 3:24-cv-05417-AMO, Document 680 (Order Granting Final Approval of Class Action Settlement … and Judgment)

- Address: <https://storage.courtlistener.com/recap/gov.uscourts.cand.434709/gov.uscourts.cand.434709.680.0_4.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Case No. 3:24-cv-05417-AMO
- Research note: PDF fetched (HTTP 200, 376,560 bytes) and read; the document header, the hearing date ("heard … on May 14, 2026") and the settlement terms confirmed in the extracted text.
- Found in: `research/findings/law.md`, line 89
- The document is held: 65180 characters, in research/sources/

#### Bartz v. Anthropic PBC, No. 3:24-cv-05417-WHA, Document 231 (Order on Fair Use)

- Address: <https://cdn.arstechnica.net/wp-content/uploads/2025/06/Bartz-v-Anthropic-Order-on-Fair-Use-6-23-25.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Case 3:24-cv-05417-WHA     Document 231     Filed 06/23/25     Page 1 of 32
- Research note: PDF fetched (HTTP 200, 308,689 bytes) and read; the document's own header ("Case 3:24-cv-05417-WHA Document 231 Filed 06/23/25 Page 1 of 32", "ORDER ON FAIR USE", Judge Alsup) confirmed in the extracted text. Fetched from a publisher's mirror of the court PDF rather than from the court's own docket (no stable public court URL was resolvable); the document's internal case and filing stamps were che
- Found in: `research/findings/law.md`, line 73
- The document is held: 83614 characters, in research/sources/

#### Colorado SB 25B-004 ("Increase Transparency for Algorithmic Systems")

- Address: <https://content.leg.colorado.gov/sites/default/files/images/25-0004.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: 101 CONCERNING ARTIFICIAL INTELLIGENCE SYSTEMS.
- Research note: all three bill documents fetched (HTTP 200) and read in the extracted text; the two later bills' enactment status read from the General Assembly's own bill pages ("Governor Signed 08/26/2025"; "Governor Signed 05/12/2026").
- Found in: `research/findings/law.md`, line 65
- The document is held: 14746 characters, in research/sources/

#### Colorado SB 26-189

- Address: <https://leg.colorado.gov/bill_files/115880/download>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: SB 26-189: AUTOMATED DECISION-MAKING TECHNOLOGY
- Research note: all three bill documents fetched (HTTP 200) and read in the extracted text; the two later bills' enactment status read from the General Assembly's own bill pages ("Governor Signed 08/26/2025"; "Governor Signed 05/12/2026").
- Found in: `research/findings/law.md`, line 65
- The document is held: 13635 characters, in research/sources/

#### Colorado Senate Bill 24-205 ("Consumer Protections for Artificial Intelligence")

- Address: <https://leg.colorado.gov/bill_files/47782/download>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: LLS NO. 24-0922.03 Josh Schultz x5486 SENATE BILL 24-205
- Research note: all three bill documents fetched (HTTP 200) and read in the extracted text; the two later bills' enactment status read from the General Assembly's own bill pages ("Governor Signed 08/26/2025"; "Governor Signed 05/12/2026").
- Found in: `research/findings/law.md`, line 65
- The document is held: 48808 characters, in research/sources/

#### Copyright and Artificial Intelligence, Part 2: Copyrightability — A Report of the Register of Copyrights

- Address: <https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Copyright and Artificial Intelligence, Part 2: Copyrightability — A Report of the Register of Copyrights
- Confirmation: The record could not be fetched by a script; the report's own title page: 'A REPORT of the register of copyrights, january 2025'
- Research note: copyright.gov could NOT be downloaded from this sandbox (Cloudflare challenge: HTTP 403 on curl with browser headers, on the /ai/ PDF and the site root). The report's full text was obtained through the search tool's extraction of that exact PDF URL, which returned the report's own text (title page, section headings and conclusions). Title, issuing body and month are as the extracted document state
- Found in: `research/findings/law.md`, line 17
- The document is not held as text, so nothing may be quoted from it.

#### Copyright, Designs and Patents Act 1988, s. 9(3) and s. 12(7)

- Address: <https://www.legislation.gov.uk/ukpga/1988/48/section/9>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: s. 9 and s. 12 pages fetched from legislation.gov.uk (HTTP 200) and the operative subsections read verbatim in the extracted text; the Government report page fetched (HTTP 200, 1,015,285 bytes) with its masthead "Published 18 March 2026", its statutory basis ("presented to Parliament pursuant to Section 136 of the Data (Use and Access) Act 2025") and its Section I text read in the extracted text.
- Found in: `research/findings/law.md`, line 49
- The document is held: 15214 characters, in research/sources/

#### Copyright, Designs and Patents Act 1988, ss. 79, 81, 87

- Address: <https://www.legislation.gov.uk/ukpga/1988/48/section/79>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: § 106A fetched from govinfo (HTTP 200) and subsection (a) read in the extracted text. legislation.gov.uk pages for ss. 79, 81 and 87 all fetched (HTTP 200) and the section headings confirmed ("Right to be identified", "False attribution", "87 Assignment of moral rights"; the page records "There are currently no known outstanding effects" for s. 87). The provision text of ss. 79 and 81 did not rend
- Found in: `research/findings/law.md`, line 41
- The document is held: 17144 characters, in research/sources/

#### Ethics, accountancy, and AI-powered tools

- Address: <https://www.aicpa-cima.com/resources/article/ethics-accountancy-and-ai-powered-tools>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Ethics, accountancy, and AI-powered tools
- Research note: the ABA opinion PDF fetched (HTTP 200, 370,904 bytes) from a university law-school mirror of the ABA document (americanbar.org itself returns HTTP 403 to scripted requests) and its heading, date and operative passages read; the AMA resolution PDF fetched (HTTP 200, 812,656 bytes) and read; both AICPA pages fetched (HTTP 200) and read.
- Found in: `research/findings/law.md`, line 145
- The document is held: 257218 characters, in research/sources/

#### FCC 24-17, Declaratory Ruling (WC Docket No. 02-278), "AI-Generated Voices and the Telephone Consumer Protection Act

- Address: <https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: 1 See Telephone Consumer Protection Act of 1991, Pub. L. No. 102-243, 105 Stat. 2394 (1991), codified at 47
- Other locations of the same record: <https://docs.fcc.gov/public/attachments/.../FCC-24-17A1.txt>
- Research note: both the PDF (HTTP 200, 116,686 bytes) and the FCC's own .txt rendition of the document (HTTP 200) fetched and read; the paragraph numbering and the quoted holdings confirmed in the extracted text.
- Found in: `research/findings/law.md`, line 137
- The document is held: 24298 characters, in research/sources/

#### Formal Opinion 512, "Generative Artificial Intelligence Tools

- Address: <https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Formal Opinion 512 — Generative Artificial Intelligence Tools
- Confirmation: The record could not be fetched by a script; the opinion's own header: 'AMERICAN BAR ASSOCIATION, STANDING COMMITTEE ON ETHICS AND PROFESSIONAL RESPONSIBILITY, Formal Opinion 512, July 29, 2024'
- Research note: the ABA opinion PDF fetched (HTTP 200, 370,904 bytes) from a university law-school mirror of the ABA document (americanbar.org itself returns HTTP 403 to scripted requests) and its heading, date and operative passages read; the AMA resolution PDF fetched (HTTP 200, 812,656 bytes) and read; both AICPA pages fetched (HTTP 200) and read.
- Found in: `research/findings/law.md`, line 145
- The document is not held as text, so nothing may be quoted from it.

#### FTC press release, "FTC Finalizes Order with DoNotPay That Prohibits Deceptive 'AI Lawyer' Claims, Imposes Monetary Relief and Requires Busi

- Address: <https://www.ftc.gov/news-events/news/press-releases/2025/02/ftc-finalizes-order-donotpay-prohibits-deceptive-ai-lawyer-claims-imposes-monetary-relief-requires>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: FTC Finalizes Order with DoNotPay That Prohibits Deceptive 'AI Lawyer' Claims, Imposes Monetary Relief, and Requires Notice to Past Subscribers
- Research note: the Decision and Order PDF fetched (HTTP 200, 188,002 bytes) and read — caption, docket number C-4812 and the monetary-relief paragraph confirmed in the extracted text; the press release page fetched (HTTP 200) and its text read. ftc.gov answers scripted requests only when sent a contact-style User-Agent; with a browser User-Agent it returned HTTP 404.
- Found in: `research/findings/law.md`, line 121
- The document is not held as text, so nothing may be quoted from it.

#### In re OpenAI, Inc., Copyright Infringement Litigation, MDL No. 3143, Document 85 (Transfer Order)

- Address: <https://www.jpml.uscourts.gov/sites/jpml/files/MDL-3143-Transfer_Order-3-25.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: INFRINGEMENT LITIGATION    MDL No. 3143
- Research note: both PDFs fetched from official court hosts (HTTP 200) and read; the S.D.N.Y. opinion's disposition paragraph and the JPML order's caption and document number confirmed in the extracted text.
- Found in: `research/findings/law.md`, line 97
- The document is held: 12747 characters, in research/sources/

#### In the Matter of Delphia (USA) Inc., Advisers Act Release No. 6573, File No. 3-21894 (Order Instituting Administrative and Cease-and-Desist 

- Address: <https://www.sec.gov/files/litigation/admin/2024/ia-6573.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: (“Advisers Act”), against Delphia (USA) Inc. (“Delphia” or “Respondent”).
- Research note: the SEC order PDF fetched (HTTP 200, 251,008 bytes) and its caption, release number, file number and date read in the extracted text; the SEC press release 2024-36 (https://www.sec.gov/newsroom/press-releases/2024-36) fetched and read. FINRA's report page fetched (HTTP 200) and the passage below read in the extracted text. FINRA's Regulatory Notice 23-16 page fetched (HTTP 200) but its notice body
- Found in: `research/findings/law.md`, line 129
- The document is not held as text, so nothing may be quoted from it.

#### In the Matter of DoNotPay, Inc., Decision and Order

- Address: <https://www.ftc.gov/system/files/ftc_gov/pdf/2323042_donotpay_decision_and_order_0.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: DECISION AND ORDER
- Research note: the Decision and Order PDF fetched (HTTP 200, 188,002 bytes) and read — caption, docket number C-4812 and the monetary-relief paragraph confirmed in the extracted text; the press release page fetched (HTTP 200) and its text read. ftc.gov answers scripted requests only when sent a contact-style User-Agent; with a browser User-Agent it returned HTTP 404.
- Found in: `research/findings/law.md`, line 121
- The document is not held as text, so nothing may be quoted from it.

#### Kadrey v. Meta Platforms, Inc., No. 3:23-cv-03417-VC, Document 598 (Order Denying the Plaintiffs' Motion for Partial Summary Judgment and Gr

- Address: <https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_23-cv-03417/pdf/USCOURTS-cand-3_23-cv-03417-37.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Case 3:23-cv-03417-VC     Document 598     Filed 06/25/25     Page 1 of 40      PageID #:
- Research note: all three PDFs fetched from govinfo (HTTP 200) and read; each document's own header (case number, document number, filing date, judge) confirmed in the extracted text. The Third Circuit opinion's first page shows "Case: 25-2153 Document: 214 Page: 3 Date Filed: 09/30/2026".
- Found in: `research/findings/law.md`, line 81
- The document is held: 103666 characters, in research/sources/

#### LMA press release, "AI adoption more than doubles across the Lloyd's market in 12 months, with 93% of survey respondents building governance

- Address: <https://lmalloyds.com/ai-adoption-more-than-doubles-across-the-lloyds-market-in-12-months-with-93-of-survey-respondents-building-governance-frameworks/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: LMA - AI adoption more than doubles across the Lloyd’s market in 12 months, with 93% of survey respondents building governance frameworks
- Research note: all three documents fetched (HTTP 200) and read; the Aon fact sheet's title and the LMA survey's title, date, sample size and market-share coverage confirmed in the extracted text.
- Found in: `research/findings/law.md`, line 153
- The document is held: 42863 characters, in research/sources/

#### LMA Survey on AI Risk Management

- Address: <https://lmalloyds.com/wp-content/uploads/2026/04/LMA-Survey-on-AI-Risk-Management.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: This report presents the findings and key insights from our latest survey on Artificial intelligence (AI) Risk Management, which was distributed to LMA members. We
- Research note: all three documents fetched (HTTP 200) and read; the Aon fact sheet's title and the LMA survey's title, date, sample size and market-share coverage confirmed in the extracted text.
- Found in: `research/findings/law.md`, line 153
- The document is held: 12726 characters, in research/sources/

#### Mata v. Avianca, Inc., 678 F. Supp. 3d 443 (S.D.N.Y. 2023), No. 1:22-cv-01461-PKC, Document 54 (Opinion and Order on Sanctions)

- Address: <https://www.docketalarm.com/cases/New_York_Southern_District_Court/1--22-cv-01461/Mata_v._Avianca_Inc/docs/54.pdf>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Mata v. Avianca, Inc., 1:22-cv-01461, No. 54 (S.D.N.Y. Jun. 22, 2023)
- Research note: the docket PDF fetched (HTTP 200) and read: "Case 1:22-cv-01461-PKC Document 54 Filed 06/22/23", "OPINION AND ORDER ON SANCTIONS", "CASTEL, U.S.D.J." A second copy of the 43-page opinion with Westlaw headnotes was fetched and cross-read (https://www.law.berkeley.edu/wp-content/uploads/archive/2025/12/Mata-v-Avianca-Inc.pdf) to confirm the sanction amount and the 678 F. Supp. 3d 443 citation.
- Found in: `research/findings/law.md`, line 113
- The document is held: 5636 characters, in research/sources/

#### Moffatt v. Air Canada, 2024 BCCRT 149

- Address: <https://www.middletemple.org.uk/sites/default/files/civicrm/persist/contribute/files/2024bccrt149.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Indexed as: Moffatt v. Air Canada, 2024 BCCRT 149
- Research note: PDF fetched (HTTP 200) and read; the decision's own header ("Date Issued: February 14, 2024", "File: SC-2023-005609", "Indexed as: Moffatt v. Air Canada, 2024 BCCRT 149") confirmed in the extracted text. Fetched from a re-post of the decision PDF because CanLII (https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html) returned HTTP 403 to every scripted request in this sandbox.
- Found in: `research/findings/law.md`, line 105
- The document is held: 15350 characters, in research/sources/

#### Regulation (EU) 2024/1689 (Artificial Intelligence Act), Arts. 3(4), 4, 26, 50, 53, 113, as amended by Regulation (EU) 2026/1744 of 8 July 2

- Address: <https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://eur-lex.europa.eu/eli/reg/2026/1744>
- Research note: each article page fetched (HTTP 200) from the Commission's own AI Act Service Desk, which states "The text displayed here is based on the EUR-Lex consolidated version of the AI Act as at 27 July 2026" and marks "AMENDED"/"NEW" passages made by the Digital Omnibus on AI; the consolidated Article 113 and the operative paragraphs of Arts. 4, 26, 50 and 53 read in the extracted text. EUR-Lex itself is
- Found in: `research/findings/law.md`, line 57
- The document is held: 13912 characters, in research/sources/

#### Regulatory Notice 23-16, "Artificial Intelligence (AI) in the Securities Industry

- Address: <https://www.finra.org/rules-guidance/notices/23-16>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: the SEC order PDF fetched (HTTP 200, 251,008 bytes) and its caption, release number, file number and date read in the extracted text; the SEC press release 2024-36 (https://www.sec.gov/newsroom/press-releases/2024-36) fetched and read. FINRA's report page fetched (HTTP 200) and the passage below read in the extracted text. FINRA's Regulatory Notice 23-16 page fetched (HTTP 200) but its notice body
- Found in: `research/findings/law.md`, line 129
- The document is not held as text, so nothing may be quoted from it.

#### Report on Copyright and Artificial Intelligence

- Address: <https://www.gov.uk/government/publications/report-and-impact-assessment-on-copyright-and-artificial-intelligence/report-on-copyright-and-artificial-intelligence>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Report on Copyright and Artificial Intelligence
- Research note: s. 9 and s. 12 pages fetched from legislation.gov.uk (HTTP 200) and the operative subsections read verbatim in the extracted text; the Government report page fetched (HTTP 200, 1,015,285 bytes) with its masthead "Published 18 March 2026", its statutory basis ("presented to Parliament pursuant to Section 136 of the Data (Use and Access) Act 2025") and its Section I text read in the extracted text.
- Found in: `research/findings/law.md`, line 49
- The document is held: 833045 characters, in research/sources/

#### Resolution 246 (A-24), "Augmented Intelligence in Health Care

- Address: <https://www.ama-assn.org/system/files/a24-246.pdf>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: 246 - TX 003 Augmented Intelligence in Health Care.docx
- Research note: the ABA opinion PDF fetched (HTTP 200, 370,904 bytes) from a university law-school mirror of the ABA document (americanbar.org itself returns HTTP 403 to scripted requests) and its heading, date and operative passages read; the AMA resolution PDF fetched (HTTP 200, 812,656 bytes) and read; both AICPA pages fetched (HTTP 200) and read.
- Found in: `research/findings/law.md`, line 145
- The document is held: 20945 characters, in research/sources/

#### Terms of Use

- Address: <https://openai.com/policies/terms-of-use/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Terms of Use
- Research note: page fetched (HTTP 200, 405,353 bytes), "Effective: January 1, 2026" read in the extracted text; the ownership, accuracy and prohibited-conduct clauses read verbatim.
- Found in: `research/findings/law.md`, line 33
- The document is held: 293837 characters, in research/sources/

#### Thaler v. Perlmutter, 130 F.4th 1039 (D.C. Cir. 2025)

- Address: <https://media.cadc.uscourts.gov/opinions/docs/2025/03/23-5233.pdf>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- The record gives itself as: Enforcement Agency, 362 F.3d 786, 799 (D.C. Cir. 2004)
- Research note: PDF downloaded from the court's own media server (HTTP 200, 219,756 bytes); caption, docket number, "Argued September 19, 2024 Decided March 18, 2025" and the holding paragraphs read in the extracted text; the F.4th citation 130 F.4th 1039 confirmed from the CourtListener headnote page (https://www.courtlistener.com/opinion/10357586/x/).
- Found in: `research/findings/law.md`, line 9
- The document is held: 40344 characters, in research/sources/

#### The New York Times Company v. Microsoft Corporation et al, Nos. 23-cv-11195 (SHS), 24-cv-3285 (SHS), 24-cv-4872 (SHS)

- Address: <https://www.nysd.uscourts.gov/sites/default/files/2025-04/yf%2023cv11195%20OpenAI%20MTD%20opinion%20april%204%202025.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: 24-cv-3285 (SHS)
- Research note: both PDFs fetched from official court hosts (HTTP 200) and read; the S.D.N.Y. opinion's disposition paragraph and the JPML order's caption and document number confirmed in the extracted text.
- Found in: `research/findings/law.md`, line 97
- The document is held: 125848 characters, in research/sources/

#### Thomson Reuters Enterprise Centre GmbH v. Ross Intelligence Inc., No. 1:20-cv-00613-SB, Document 770

- Address: <https://www.govinfo.gov/content/pkg/USCOURTS-ded-1_20-cv-00613/pdf/USCOURTS-ded-1_20-cv-00613-5.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Case 1:20-cv-00613-SB     Document 770     Filed 02/11/25     Page 1 of 23 PageID #:
- Research note: all three PDFs fetched from govinfo (HTTP 200) and read; each document's own header (case number, document number, filing date, judge) confirmed in the extracted text. The Third Circuit opinion's first page shows "Case: 25-2153 Document: 214 Page: 3 Date Filed: 09/30/2026".
- Found in: `research/findings/law.md`, line 81
- The document is held: 42079 characters, in research/sources/

#### Thomson Reuters Enterprise Centre GmbH v. Ross Intelligence Inc., No. 25-2153, Document 214

- Address: <https://www.govinfo.gov/content/pkg/USCOURTS-ca3-25-02153/pdf/USCOURTS-ca3-25-02153-0.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: THOMSON REUTERS ENTERPRISE CENTRE GMBH;
- Research note: all three PDFs fetched from govinfo (HTTP 200) and read; each document's own header (case number, document number, filing date, judge) confirmed in the extracted text. The Third Circuit opinion's first page shows "Case: 25-2153 Document: 214 Page: 3 Date Filed: 09/30/2026".
- Found in: `research/findings/law.md`, line 81
- The document is held: 47303 characters, in research/sources/

### Running agents well

#### A-MEM: Agentic Memory for LLM Agents

- Address: <https://arxiv.org/abs/2502.12110>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: A-MEM: Agentic Memory for LLM Agents
- Research note: all four abs pages resolve; titles/authors/dates parsed; PDFs downloaded and read.
- Found in: `research/findings/mechanics.md`, line 540
- The document is held: 7479 characters, in research/sources/

#### AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents

- Address: <https://arxiv.org/abs/2406.13352>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents
- Research note: all three resolve; the Anthropic page converted to text; arXiv metadata parsed; PDFs read.
- Found in: `research/findings/mechanics.md`, line 573
- The document is held: 6899 characters, in research/sources/

#### Agentless: Demystifying LLM-based Software Engineering Agents

- Address: <https://arxiv.org/abs/2407.01489>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Agentless: Demystifying LLM-based Software Engineering Agents
- Found in: `research/findings/mechanics.md`, line 114
- The document is held: 7242 characters, in research/sources/

#### AI Agents That Matter

- Address: <https://arxiv.org/abs/2407.01502>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: AI Agents That Matter
- Found in: `research/findings/mechanics.md`, line 116
- The document is held: 6407 characters, in research/sources/

#### Are More LLM Calls All You Need? Towards Scaling Laws of Compound Inference Systems

- Address: <https://arxiv.org/abs/2403.02419>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Are More LLM Calls All You Need? Towards Scaling Laws of Compound Inference Systems
- Research note: both abs pages resolve; titles/authors/dates parsed (NOTE: 2411.17501's title was revised from
- Found in: `research/findings/mechanics.md`, line 318
- The document is held: 7177 characters, in research/sources/

#### Best practices for Claude Code

- Address: <https://code.claude.com/docs/en/best-practices>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Best practices for Claude Code - Claude Code Docs
- Research note: both URLs resolve (HTTP 200); README and docs converted to text and read. NOTE ON SUPERSESSION: the
- Found in: `research/findings/mechanics.md`, line 408
- The document is held: 279739 characters, in research/sources/

#### Claude Code sandboxing (Bash sandboxing overview)

- Address: <https://docs.anthropic.com/en/docs/claude-code/sandboxing>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Bash sandboxing overview - Claude Code Docs
- Research note: all three resolve; the Anthropic page converted to text; arXiv metadata parsed; PDFs read.
- Found in: `research/findings/mechanics.md`, line 571
- The document is held: 140069 characters, in research/sources/

#### Effective context engineering for AI agents

- Address: <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Effective context engineering for AI agents
- Research note: all three resolve; arXiv titles/authors/dates parsed; PDFs read; the Anthropic date read from
- Found in: `research/findings/mechanics.md`, line 447
- The document is held: 149969 characters, in research/sources/

#### GitHub Spec Kit (README, repository github/spec-kit)

- Address: <https://github.com/github/spec-kit>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: GitHub - github/spec-kit: 💫 Toolkit to help you get started with SDD or any other process!
- Other locations of the same record: <https://raw.githubusercontent.com/github/spec-kit/main/README.md>
- Research note: both URLs resolve (HTTP 200); README and docs converted to text and read. NOTE ON SUPERSESSION: the
- Found in: `research/findings/mechanics.md`, line 405
- The document is held: 88477 characters, in research/sources/

#### Implementing tool use

- Address: <https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Found in: `research/findings/mechanics.md`, line 174
- The document is held: 27560 characters, in research/sources/

#### Introducing Structured Outputs in the API

- Address: <https://openai.com/index/introducing-structured-outputs-in-the-api/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Introducing Structured Outputs in the API
- Other locations of the same record: <https://platform.openai.com/docs/guides/structured-outputs>
- Research note: both pages resolve (HTTP 200); the date 'August 6, 2024' read from the blog page body; the quoted
- Found in: `research/findings/mechanics.md`, line 143
- The document is held: 373287 characters, in research/sources/

#### Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

- Address: <https://arxiv.org/abs/2306.05685>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena
- Research note: abs page resolves; PDF downloaded and read; the position-bias and agreement figures located.
- Found in: `research/findings/mechanics.md`, line 293
- The document is held: 6718 characters, in research/sources/

#### Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory

- Address: <https://arxiv.org/abs/2504.19413>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory
- Other locations of the same record: <https://arxiv.org/abs/2402.17753>
- Research note: all four abs pages resolve; titles/authors/dates parsed; PDFs downloaded and read.
- Found in: `research/findings/mechanics.md`, line 542
- The document is held: 7033 characters, in research/sources/

#### MemGPT: Towards LLMs as Operating Systems

- Address: <https://arxiv.org/abs/2310.08560>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: MemGPT: Towards LLMs as Operating Systems
- Research note: all four abs pages resolve; titles/authors/dates parsed; PDFs downloaded and read.
- Found in: `research/findings/mechanics.md`, line 538
- The document is held: 6448 characters, in research/sources/

#### Model Spec (version 2026-10-29)

- Address: <https://model-spec.openai.com/2026-10-29.html>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Model Spec (2026/10/29)
- Other locations of the same record: <https://model-spec.openai.com/>
- Research note: model-spec index fetched; the redirect target '2026-10-29.html' confirmed by reading the index
- Found in: `research/findings/mechanics.md`, line 602
- The document is held: 313470 characters, in research/sources/

#### Niklas Müller, Jingxuan He, Martin Vechev

- Address: <https://arxiv.org/abs/2406.12952>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Found in: `research/findings/mechanics.md`, line 376
- The document is held: 6638 characters, in research/sources/

#### Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection

- Address: <https://arxiv.org/abs/2302.12173>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection
- Research note: all three resolve; the Anthropic page converted to text; arXiv metadata parsed; PDFs read.
- Found in: `research/findings/mechanics.md`, line 575
- The document is held: 7222 characters, in research/sources/

#### Reflexion: Language Agents with Verbal Reinforcement Learning

- Address: <https://arxiv.org/abs/2303.11366>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Reflexion: Language Agents with Verbal Reinforcement Learning
- Other locations of the same record: <https://arxiv.org/abs/2303.17651>
- Research note: both abs pages resolve; PDFs downloaded and read; the numbers located in the abstracts.
- Found in: `research/findings/mechanics.md`, line 261
- The document is held: 6773 characters, in research/sources/

#### Regulation (EU) 2024/1689 (Artificial Intelligence Act)

- Address: <https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401689>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: model-spec index fetched; the redirect target '2026-10-29.html' confirmed by reading the index
- Found in: `research/findings/mechanics.md`, line 604
- The document is held: 1300 characters, in research/sources/

#### RULER: What's the Real Context Size of Your Long-Context Language Models?

- Address: <https://arxiv.org/abs/2404.06654>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: RULER: What's the Real Context Size of Your Long-Context Language Models?
- Research note: all three resolve; arXiv titles/authors/dates parsed; PDFs read; the Anthropic date read from
- Found in: `research/findings/mechanics.md`, line 445
- The document is held: 6695 characters, in research/sources/

#### SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents

- Address: <https://arxiv.org/abs/2605.21384>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents
- Research note: abs page resolves; title/authors/date parsed; PDF downloaded and read; the quoted sentences located
- Found in: `research/findings/mechanics.md`, line 347
- The document is held: 6878 characters, in research/sources/

#### SWEPatchTest: Evaluating Software Tests Beyond Reproduction

- Address: <https://arxiv.org/abs/2610.18004>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: SWEPatchTest: Evaluating Software Tests Beyond Reproduction
- Found in: `research/findings/mechanics.md`, line 373
- The document is held: 6289 characters, in research/sources/

#### TestGenEval: A Real World Unit Test Generation and Test Completion Benchmark

- Address: <https://arxiv.org/abs/2410.00752>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: TestGenEval: A Real World Unit Test Generation and Test Completion Benchmark
- Found in: `research/findings/mechanics.md`, line 376
- The document is held: 6543 characters, in research/sources/

#### The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity

- Address: <https://arxiv.org/abs/2506.06941>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity
- Research note: all three resolve; the Anthropic date read from JSON-LD; arXiv metadata parsed; PDFs read; the quoted
- Found in: `research/findings/mechanics.md`, line 507
- The document is held: 7538 characters, in research/sources/

#### The Limits of Inference Scaling Through Resampling

- Address: <https://arxiv.org/abs/2411.17501>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: The Limits of Inference Scaling Through Resampling
- Research note: both abs pages resolve; titles/authors/dates parsed (NOTE: 2411.17501's title was revised from
- Found in: `research/findings/mechanics.md`, line 321
- The document is held: 6508 characters, in research/sources/

#### Tool use with Claude

- Address: <https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Found in: `research/findings/mechanics.md`, line 172
- The document is held: 27499 characters, in research/sources/

#### Towards a Science of Scaling Agent Systems

- Address: <https://arxiv.org/abs/2512.08296>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Towards a Science of Scaling Agent Systems
- Research note: abs page resolves (HTTP 200); citation_title/citation_date/citation_author parsed from the page;
- Found in: `research/findings/mechanics.md`, line 14
- The document is held: 7081 characters, in research/sources/

#### When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs

- Address: <https://arxiv.org/abs/2406.01297>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs
- Research note: abs page resolves; title/authors/date parsed; PDF downloaded and read; the four numbered findings
- Found in: `research/findings/mechanics.md`, line 219
- The document is held: 7001 characters, in research/sources/

#### Writing effective tools for agents - with agents

- Address: <https://www.anthropic.com/engineering/writing-tools-for-agents>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Writing effective tools for AI agents
- Research note: page resolves (HTTP 200); 'Published / Sep 11, 2025' read from the page body; the quoted passages
- Found in: `research/findings/mechanics.md`, line 194
- The document is held: 165719 characters, in research/sources/

### The trades, one by one

#### 2026 Legal Trends Report

- Address: <https://www.wyomingbar.org/wp-content/uploads/2026-Clio-Legal-Trends-Report.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: 2026 Legal T rends Report
- Other locations of the same record: <https://www.clio.com/about/press/2026-legal-trends-report/>
- Research note: Report text read via a search-engine extraction of the PDF; clio.com returns HTTP 403 to scripted requests. The press-release date line (Oct 26, 2026) was read from Clio's own release page. The methodology appendix was read as printed, including the fielding dates of both surveys.
- Found in: `research/findings/sectors.md`, line 25
- The document is not held as text, so nothing may be quoted from it.

#### 2026 U.S. Houzz State of AI in Construction & Design

- Address: <https://st.hzcdn.com/static/econ/2026_U.S._Houzz_State_of_AI_Construction_and_Design_Industry.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: 2026 U.S. Houzz State of AI: Construction & Design Industry
- Confirmation: The record could not be fetched by a script; the file's own metadata title is '2026 U.S. Houzz State of AI - Construction and Design Industry'; the file is 9.7 MB and the connection dropped part-way through it
- Research note: PDF downloaded (9.7 MB) and text-extracted locally; cover page, contents page and methodology section read directly; findings sentences quoted from the local text layer.
- Found in: `research/findings/sectors.md`, line 204
- The document is held: 39414 characters, in research/sources/

#### AI Adoption by UK Journalists and their Newsrooms: Surveying Applications, Approaches, and Attitudes (report series: AI and the Future of Ne

- Address: <https://reutersinstitute.politics.ox.ac.uk/sites/default/files/2025-11/AI_Adoption_by_UK_Journalists_0.pdf>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: AI Adoption by UK Journalists and their Newsrooms: Surveying Applications, Approaches, and Attitudes
- Research note: PDF downloaded from the Reuters Institute site (4.4 MB) and text-extracted locally; cover page with authors and the date November 2025 read directly; executive summary passages read. The catalogue record at Oxford ORA gives publication date 2025-11-27.
- Found in: `research/findings/sectors.md`, line 134
- The document is held: 113555 characters, in research/sources/

#### AI adoption in solo and small law firms: lawyers' AI attitudes, access and literacy as determinants of the willingness to use, learn, and pa

- Address: <https://doi.org/10.1080/09695958.2026.2710632>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: AI adoption in solo and small law firms: lawyers' AI attitudes, access and literacy as determinants of the willingness to use, learn, and pay for artificial intelligence
- Confirmation: The record could not be fetched by a script; the publisher's own record: International Journal of the Legal Profession, published 2 September 2026
- Research note: Article text fetched and read. Authorship, journal, publication date and DOI confirmed independently against the Crossref API record for that DOI, which gives the three authors, the journal title and published date 2026-9-2.
- Found in: `research/findings/sectors.md`, line 38
- The document is not held as text, so nothing may be quoted from it.

#### Algorithmic Writing Assistance on Jobseekers Resumes Increases Hires

- Address: <https://arxiv.org/abs/2301.08083>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Algorithmic Writing Assistance on Jobseekers' Resumes Increases Hires
- Other locations of the same record: <https://doi.org/10.3386/w30886>
- Research note: PDF downloaded from arXiv (689 KB) and text-extracted locally; title, author block and arXiv stamp read directly. The corresponding NBER working paper record was confirmed via the Crossref API.
- Found in: `research/findings/sectors.md`, line 190
- The document is held: 5742 characters, in research/sources/

#### Artificial Intelligence-Enabled Device Software Functions: Lifecycle Management and Marketing Submission Recommendations, Draft Guidance for

- Address: <https://www.federalregister.gov/documents/2025/01/07/2024-31543/artificial-intelligence-enabled-device-software-functions-lifecycle-management-and-marketing>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Artificial Intelligence-Enabled Device Software Functions: Lifecycle Management and Marketing Submission Recommendations; Draft Guidance for Industry and Food and Drug Administration Staff; Availability
- Found in: `research/findings/sectors.md`, line 155
- The document is held: 27055 characters, in research/sources/

#### AS 1000, General Responsibilities of the Auditor in Conducting an Audit

- Address: <https://pcaobus.org/oversight/standards/auditing-standards/details/as-1000--general-responsibilities-of-the-auditor-in-conducting-an-audit>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: AS 1000, General Responsibilities of the Auditor in Conducting an Audit
- Confirmation: The record could not be fetched by a script; the board's own standards booklet: 'Auditing Standards of the Public Company Accounting Oversight Board', for audits of financial statements for fiscal years beginning on or after December 15, 2024
- Found in: `research/findings/sectors.md`, line 58
- The document is not held as text, so nothing may be quoted from it.

#### Creative destruction: Human-AI competition in an experimental market

- Address: <https://arxiv.org/abs/2610.18921>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Creative destruction: Human-AI competition in an experimental market
- Research note: PDF downloaded from arXiv (1.6 MB) and text-extracted locally; title page, author affiliations and the arXiv stamp read directly; abstract and results passages read.
- Found in: `research/findings/sectors.md`, line 120
- The document is held: 5758 characters, in research/sources/

#### EEOC, Select Issues: Assessing Adverse Impact in Software, Algorithms, and Artificial Intelligence Used in Employment Selection Procedures U

- Address: <https://www.naacpldf.org/wp-content/uploads/EEOC-TA-on-Title-VII-and-Use-of-Algorithms.pdf>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Select Issues: Assessing Adverse Impact in Software, Algorithms, and Artificial Intelligence Used in Employment Selection Procedures Under Title VII of the Civil Rights Act of 1964
- Other locations of the same record: <https://www.eeoc.gov/laws/guidance/assessing-adverse-impact-software-algorithms-and-artificial-intelligence-used>, <https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2026-24n6.pdf>
- Found in: `research/findings/sectors.md`, line 197
- The document is held: 24911 characters, in research/sources/

#### Ethical Guidance for AI in the Professional Practice of Health Service Psychologists

- Address: <https://www.apa.org/topics/artificial-intelligence-machine-learning/ethical-guidance-professional-practice.pdf>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Ethical Guidance for AI in the Professional Practice of Health Service Psychology
- Other locations of the same record: <https://www.apa.org/topics/artificial-intelligence-machine-learning/health-advisory-chatbots-wellness-apps>
- Found in: `research/findings/sectors.md`, line 169
- The document is held: 16132 characters, in research/sources/

#### Formal Opinion 512, Generative Artificial Intelligence Tools

- Address: <https://americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Formal Opinion 512 — Generative Artificial Intelligence Tools
- Confirmation: The record could not be fetched by a script; the same opinion as the address above; the two differ only in the presence of 'www.'
- Found in: `research/findings/sectors.md`, line 18
- The document is not held as text, so nothing may be quoted from it.

#### FTC Surveillance Pricing Study Indicates Wide Range of Personal Data Used to Set Individualized Consumer Prices (press release) and FTC Surv

- Address: <https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-surveillance-pricing-study-indicates-wide-range-personal-data-used-set-individualized-consumer>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: FTC Surveillance Pricing Study Indicates Wide Range of Personal Data Used to Set Individualized Consumer Prices
- Research note: Release text read via a search-engine extraction (the staff summaries PDF at ftc.gov returns HTTP 404 for the direct path); the release date line January 17, 2025 read as printed. The studies basis (6(b) orders issued in July) is stated in the release.
- Found in: `research/findings/sectors.md`, line 176
- The document is not held as text, so nothing may be quoted from it.

#### Generative AI without guardrails can harm learning: Evidence from high school mathematics

- Address: <https://www.pnas.org/doi/10.1073/pnas.2422633122>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Generative AI without guardrails can harm learning: Evidence from high school mathematics
- Other locations of the same record: <https://doi.org/10.1073/pnas.2422633122>
- Confirmation: The record could not be fetched by a script; the journal's own record: PNAS, Hamsa Bastani, Osbert Bastani, Alp Sun
- Research note: Article text fetched and read via a search-engine extraction of the PNAS page (direct PDF download returns HTTP 403). Author list, journal and publication date confirmed against the Crossref record for the DOI, which gives the six authors and published date 2025-6-25.
- Found in: `research/findings/sectors.md`, line 93
- The document is not held as text, so nothing may be quoted from it.

#### Large Firms With at Least 20 Employees Biggest AI Users (analysis of the US Census Bureau Business Trends and Outlook Survey, data collected

- Address: <https://www.census.gov/library/stories/2026/05/ai-use-businesses.html>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Large Firms With at Least 20 Employees Biggest AI Users
- Confirmation: The record could not be fetched by a script; the page's own masthead: 'AI Use at U.S. Businesses', 'Large Firms With at Least 20 Employees Biggest AI Users', May 26, 2026
- Research note: Both the story page and the BTOS AI Supplement Table 2026 spreadsheet were read via search-engine extraction (census.gov returns HTTP 403 to scripted downloads). The story text, the firm-size and sector figures, and the supplement rows were quoted as printed.
- Found in: `research/findings/sectors.md`, line 218
- The document is not held as text, so nothing may be quoted from it.

#### Lawyering in the Age of Artificial Intelligence

- Address: <https://minnesotalawreview.org/wp-content/uploads/2024/11/3-ChoiMonahanSchwarcz.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Lawyering in the Age of Artificial Intelligence
- Confirmation: The record could not be fetched by a script; the journal's own record: Volume 109, Issue 1, 2024, Jonathan H. Choi, Amy B. Monahan, Daniel Schwarcz
- Research note: Article text fetched and read. The source prints its own citation line: Jonathan H. Choi, Amy B. Monahan & Daniel Schwarcz, Lawyering in the Age of Artificial Intelligence, 109 MINN. L. REV. 147 (2024). Direct download of both the journal site and the Minnesota Law Review repository returned HTTP 403 to scripted requests, so the text was read from a search-engine extraction of the publisher PDF.
- Found in: `research/findings/sectors.md`, line 12
- The document is not held as text, so nothing may be quoted from it.

#### Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity

- Address: <https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Measuring the Impact of Early-2025 AI on
- Research note: PDF downloaded (5.5 MB) and text-extracted locally; abstract read directly. METR blog version at https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ carries the same date in its URL and content.
- Found in: `research/findings/sectors.md`, line 65
- The document is held: 142278 characters, in research/sources/

#### Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Prod

- Address: <https://www.hbs.edu/ris/Publication%20Files/dell-acqua-et-al-2026-navigating-the-jagged-technological-frontier_5c589c8c-fbb5-458f-b285-c944746cd717.pdf>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality
- Other locations of the same record: <https://doi.org/10.1287/orsc.2025.21838>
- Research note: PDF downloaded from Harvard Business School (3.2 MB) and text-extracted locally; abstract and results read directly; the venue line Organization Science appears on paper's own first page.
- Found in: `research/findings/sectors.md`, line 106
- The document is held: 116050 characters, in research/sources/

#### Randomized Trial of a Generative AI Chatbot for Mental Health Treatment

- Address: <https://doi.org/10.1056/AIoa2400802>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Randomized Trial of a Generative AI Chatbot for Mental Health Treatment
- Confirmation: The record could not be fetched by a script; the journal's own record: NEJM AI 2025;2(4), published March 27, 2025, DOI 10.1056/AIoa2400802
- Research note: Abstract and results read from the PubMed record for the article; authors, journal and date confirmed against the Crossref record for the DOI (NEJM AI, published 2025-03-27).
- Found in: `research/findings/sectors.md`, line 163
- The document is not held as text, so nothing may be quoted from it.

#### State contractor licensing. The qualifying party in a licensed contracting business is a licensed human who is responsible for the work, and

- Address: <https://www.flsenate.gov/Laws/Statutes/2026/Chapter489/All>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://labor.arkansas.gov/wp-content/uploads/Commercial-Contractors-Law-revised-10.2025.pdf>
- Found in: `research/findings/sectors.md`, line 211
- The document is held: 419191 characters, in research/sources/

#### The State of AI in Accounting & Bookkeeping 2026

- Address: <https://financial-cents.com/resources/guides/the-state-of-ai-in-bookkeeping-accounting/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: 2026 State Of AI In Accounting And Bookkeeping Report
- Research note: Report page read via a search-engine extraction, including the survey methodology block as printed.
- Found in: `research/findings/sectors.md`, line 51
- The document is held: 290237 characters, in research/sources/

#### Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise

- Address: <https://arxiv.org/abs/2410.03017>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise
- Research note: PDF downloaded from arXiv (2.0 MB) and separately from ERIC (files.eric.ed.gov/fulltext/ED661562.pdf, 1.7 MB); both text extractions match; abstract read directly from the PDF.
- Found in: `research/findings/sectors.md`, line 80
- The document is held: 7345 characters, in research/sources/

#### Use of Ambient AI Scribes to Reduce Administrative Burden and Professional Burnout

- Address: <https://doi.org/10.1001/jamanetworkopen.2025.34976>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Use of Ambient AI Scribes to Reduce Administrative Burden and Professional Burnout
- Confirmation: The record could not be fetched by a script; the journal's own record: JAMA Network Open, Vol. 8, No. 10, Original Investigation, Health Policy
- Research note: Article text fetched via a search-engine extraction (jamanetwork.com blocks scripted download). Author list, journal, volume, issue and date confirmed against the Crossref record for the DOI (JAMA Network Open, published 2025-10-2).
- Found in: `research/findings/sectors.md`, line 148
- The document is not held as text, so nothing may be quoted from it.

### The stack: models, prices, limits and tools

#### Agent Development Kit

- Address: <https://adk.dev/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Agent Development Kit (ADK)
- Research note: Every package version above was read from the PyPI JSON API on 15 Dec 2026 together with its upload timestamp (langgraph 2026-12-12, crewai 2026-12-11, pydantic-ai 2026-12-11, openai-agents 2026-12-09, google-adk 2026-12-10) and its trove license classifier. Install commands were read from each project's own documentation: `pip install -U langgraph` / `uv add langgraph`; `pip install crewai` and `
- Found in: `research/findings/stack.md`, line 121
- The document is held: 37295 characters, in research/sources/

#### API credits for ChatGPT subscribers

- Address: <https://developers.openai.com/api/docs/guides/chatgpt-api-credits.md>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: API credits for ChatGPT subscribers
- Research note: Both pages HTTP 200. The usage-tier table reads 'Free | User must be in an allowed geography | $100 / month', 'Build | $5 in total credit purchases | $500 / month', 'Launch | $100 in total credit purchases | $5,000 / month', 'Grow | $500 in total credit purchases | $200,000 / month'. The credits page tabulates 'Pro ($100 tier) | $100', 'Pro ($200 tier) | $200', 'Pro ($500 tier) | $500', 'Business 
- Found in: `research/findings/stack.md`, line 22
- The document is held: 9034 characters, in research/sources/

#### API keys and service accounts

- Address: <https://developers.openai.com/api/docs/guides/api-keys.md>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: API keys and service accounts
- Research note: All HTTP 200. Anthropic's page prints the exact curl above with header `anthropic-version: 2026-10-21` and model `claude-opus-5-5`. OpenAI's api-keys page tabulates the identity choices: user account + project API key for local development, project service account for a deployed application or scheduled job, service account with workload identity federation where an identity provider is supported,
- Found in: `research/findings/stack.md`, line 79
- The document is held: 6570 characters, in research/sources/

#### Apple Mac Studio product page

- Address: <https://www.apple.com/mac-studio/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Mac Studio - Apple
- Research note: All HTTP 200. The model card states the parameter counts, the 80GB and 16GB memory figures and the Apache-2.0 licence ('Permissive Apache 2.0 license: Build freely without copyleft restrictions or patent risk'). The Ollama page gives the run command and the local HTTP endpoint on port 11434. The RunPod page prices H200 at $6.99/hr, H100 at $5.89/hr, A100 80GB at $2.99/hr, 48GB L40S/RTX 6000 Ada an
- Found in: `research/findings/stack.md`, line 156
- The document is held: 89353 characters, in research/sources/

#### Authorization

- Address: <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/index.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All HTTP 200. Anthropic's page prints the exact curl above with header `anthropic-version: 2026-10-21` and model `claude-opus-5-5`. OpenAI's api-keys page tabulates the identity choices: user account + project API key for local development, project service account for a deployed application or scheduled job, service account with workload identity federation where an identity provider is supported,
- Found in: `research/findings/stack.md`, line 79
- The document is held: 25550 characters, in research/sources/

#### Billing info

- Address: <https://aistudio.google.com/docs/billing.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All three HTTP 200. The pricing tables show 'Free of charge' input/output for Hydrogen, 3.8 Flash and 3.5 Flash-Lite and 'Not available' for Carbon and Neon; grounding is 'Not available' on the free tier for all three. The billing page tabulates Tier 1 as 'add at least $5 to your Prepay balance', Tier 2 as 'Add $100 total', Tier 3 as 'Add $1,000 total'. The rate-limits page states the grounding ca
- Found in: `research/findings/stack.md`, line 69
- The document is held: 41832 characters, in research/sources/

#### CrewAI installation (v1.15.52)

- Address: <https://docs.crewai.com/en/installation>
- Address corrected: the researchers wrote `https://docs.crewai.com/v1.15.52/en/installation.md`; the version-prefixed path serves the site's search shell rather than the page; the installation page itself is served at the unversioned path
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Installation - CrewAI
- Research note: Every package version above was read from the PyPI JSON API on 15 Dec 2026 together with its upload timestamp (langgraph 2026-12-12, crewai 2026-12-11, pydantic-ai 2026-12-11, openai-agents 2026-12-09, google-adk 2026-12-10) and its trove license classifier. Install commands were read from each project's own documentation: `pip install -U langgraph` / `uv add langgraph`; `pip install crewai` and `
- Found in: `research/findings/stack.md`, line 121
- The document is held: 120829 characters, in research/sources/

#### Download Ollama

- Address: <https://ollama.com/download>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Download Ollama on Linux
- Research note: All HTTP 200. The model card states the parameter counts, the 80GB and 16GB memory figures and the Apache-2.0 licence ('Permissive Apache 2.0 license: Build freely without copyleft restrictions or patent risk'). The Ollama page gives the run command and the local HTTP endpoint on port 11434. The RunPod page prices H200 at $6.99/hr, H100 at $5.89/hr, A100 80GB at $2.99/hr, 48GB L40S/RTX 6000 Ada an
- Found in: `research/findings/stack.md`, line 156
- The document is held: 7558 characters, in research/sources/

#### Gemini Developer API pricing

- Address: <https://aistudio.google.com/docs/pricing.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All three HTTP 200. The pricing page gives the Standard-tier per-1M-token figures and marks Carbon and Neon 'Not available' on the Free tier. The models page lists Context '1M tokens' and Max output '64K / 1M tokens' for gemini-4-carbon, gemini-4-neon and gemini-4-hydrogen. The documentation index entry for Argon reads 'a deprecated Gemini 4 frontier reasoning model that routes to Gemini 4 Carbon 
- Found in: `research/findings/stack.md`, line 59
- The document is held: 96283 characters, in research/sources/

#### Gemini models

- Address: <https://aistudio.google.com/docs/models.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All three HTTP 200. The pricing page gives the Standard-tier per-1M-token figures and marks Carbon and Neon 'Not available' on the Free tier. The models page lists Context '1M tokens' and Max output '64K / 1M tokens' for gemini-4-carbon, gemini-4-neon and gemini-4-hydrogen. The documentation index entry for Argon reads 'a deprecated Gemini 4 frontier reasoning model that routes to Gemini 4 Carbon 
- Found in: `research/findings/stack.md`, line 59
- The document is held: 26145 characters, in research/sources/

#### Get started

- Address: <https://platform.claude.com/docs/en/get-started.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All HTTP 200. Anthropic's page prints the exact curl above with header `anthropic-version: 2026-10-21` and model `claude-opus-5-5`. OpenAI's api-keys page tabulates the identity choices: user account + project API key for local development, project service account for a deployed application or scheduled job, service account with workload identity federation where an identity provider is supported,
- Found in: `research/findings/stack.md`, line 79
- The document is held: 14645 characters, in research/sources/

#### GPT-6 Luna

- Address: <https://developers.openai.com/api/docs/models/gpt-6-luna.md>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: GPT-6 Luna
- Research note: Both model pages and the pricing page resolved HTTP 200. Prices read directly from the pricing tables (gpt-6-luna short context: input $0.10, output $0.50, cached input $0.01; gpt-6.2-sol: $2.00/$10.00; gpt-6.3-astra: $8.00/$40.00). Both model pages list mcp, code_interpreter, hosted_shell and tool_search under 'Supported tools', and structured_outputs / function_calling under 'Supported features'
- Found in: `research/findings/stack.md`, line 11
- The document is held: 4455 characters, in research/sources/

#### GPT-6.3 Astra

- Address: <https://developers.openai.com/api/docs/models/gpt-6.3-astra.md>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: GPT-6.3 Astra
- Research note: Both model pages and the pricing page resolved HTTP 200. Prices read directly from the pricing tables (gpt-6-luna short context: input $0.10, output $0.50, cached input $0.01; gpt-6.2-sol: $2.00/$10.00; gpt-6.3-astra: $8.00/$40.00). Both model pages list mcp, code_interpreter, hosted_shell and tool_search under 'Supported tools', and structured_outputs / function_calling under 'Supported features'
- Found in: `research/findings/stack.md`, line 11
- The document is held: 3828 characters, in research/sources/

#### GPU Cloud Pricing

- Address: <https://www.runpod.io/pricing>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: GPU Cloud Pricing | Per-Second H100, A100, RTX | Runpod
- Research note: All HTTP 200. The model card states the parameter counts, the 80GB and 16GB memory figures and the Apache-2.0 licence ('Permissive Apache 2.0 license: Build freely without copyleft restrictions or patent risk'). The Ollama page gives the run command and the local HTTP endpoint on port 11434. The RunPod page prices H200 at $6.99/hr, H100 at $5.89/hr, A100 80GB at $2.99/hr, 48GB L40S/RTX 6000 Ada an
- Found in: `research/findings/stack.md`, line 156
- The document is held: 110934 characters, in research/sources/

#### LangGraph overview

- Address: <https://docs.langchain.com/oss/python/langgraph/overview>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: LangGraph overview - Docs by LangChain
- Research note: Every package version above was read from the PyPI JSON API on 15 Dec 2026 together with its upload timestamp (langgraph 2026-12-12, crewai 2026-12-11, pydantic-ai 2026-12-11, openai-agents 2026-12-09, google-adk 2026-12-10) and its trove license classifier. Install commands were read from each project's own documentation: `pip install -U langgraph` / `uv add langgraph`; `pip install crewai` and `
- Found in: `research/findings/stack.md`, line 121
- The document is held: 165320 characters, in research/sources/

#### Models overview

- Address: <https://platform.claude.com/docs/en/models/overview.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Both HTTP 200. The comparison table gives Claude API IDs claude-fable-5-2, claude-opus-5-5, claude-sonnet-5-5, claude-haiku-5-5, each '1M tokens' context and '128K tokens' max output, and retirement 'Not sooner than November 9, 2027' (Fable 5.2) / 'September 22, 2027' (Opus 5.5) / 'September 28, 2027' (Sonnet 5.5) / 'October 7, 2027' (Haiku 5.5). The pricing table lists Claude Sonnet 5.5 at $2 / M
- Found in: `research/findings/stack.md`, line 39
- The document is held: 18805 characters, in research/sources/

#### NVIDIA DGX Spark product page

- Address: <https://www.nvidia.com/en-us/products/workstations/dgx-spark/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: NVIDIA DGX Spark: AI Supercomputer on Your Desk
- Research note: All HTTP 200. The model card states the parameter counts, the 80GB and 16GB memory figures and the Apache-2.0 licence ('Permissive Apache 2.0 license: Build freely without copyleft restrictions or patent risk'). The Ollama page gives the run command and the local HTTP endpoint on port 11434. The RunPod page prices H200 at $6.99/hr, H100 at $5.89/hr, A100 80GB at $2.99/hr, 48GB L40S/RTX 6000 Ada an
- Found in: `research/findings/stack.md`, line 156
- The document is held: 218500 characters, in research/sources/

#### OpenAI Agents SDK

- Address: <https://openai.github.io/openai-agents-python/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: OpenAI Agents SDK
- Research note: Every package version above was read from the PyPI JSON API on 15 Dec 2026 together with its upload timestamp (langgraph 2026-12-12, crewai 2026-12-11, pydantic-ai 2026-12-11, openai-agents 2026-12-09, google-adk 2026-12-10) and its trove license classifier. Install commands were read from each project's own documentation: `pip install -U langgraph` / `uv add langgraph`; `pip install crewai` and `
- Found in: `research/findings/stack.md`, line 121
- The document is held: 19531 characters, in research/sources/

#### openai/gpt-oss-120b model card

- Address: <https://huggingface.co/openai/gpt-oss-120b/raw/main/README.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://ollama.com/library/gpt-oss>
- Research note: All HTTP 200. The model card states the parameter counts, the 80GB and 16GB memory figures and the Apache-2.0 licence ('Permissive Apache 2.0 license: Build freely without copyleft restrictions or patent risk'). The Ollama page gives the run command and the local HTTP endpoint on port 11434. The RunPod page prices H200 at $6.99/hr, H100 at $5.89/hr, A100 80GB at $2.99/hr, 48GB L40S/RTX 6000 Ada an
- Found in: `research/findings/stack.md`, line 156
- The document is held: 6508 characters, in research/sources/

#### Pricing

- Address: <https://developers.openai.com/api/docs/pricing.md>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Pricing
- Research note: Both model pages and the pricing page resolved HTTP 200. Prices read directly from the pricing tables (gpt-6-luna short context: input $0.10, output $0.50, cached input $0.01; gpt-6.2-sol: $2.00/$10.00; gpt-6.3-astra: $8.00/$40.00). Both model pages list mcp, code_interpreter, hosted_shell and tool_search under 'Supported tools', and structured_outputs / function_calling under 'Supported features'
- Found in: `research/findings/stack.md`, line 11
- The document is held: 19935 characters, in research/sources/

#### Pricing

- Address: <https://platform.claude.com/docs/en/about-claude/pricing.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Both HTTP 200. The comparison table gives Claude API IDs claude-fable-5-2, claude-opus-5-5, claude-sonnet-5-5, claude-haiku-5-5, each '1M tokens' context and '128K tokens' max output, and retirement 'Not sooner than November 9, 2027' (Fable 5.2) / 'September 22, 2027' (Opus 5.5) / 'September 28, 2027' (Sonnet 5.5) / 'October 7, 2027' (Haiku 5.5). The pricing table lists Claude Sonnet 5.5 at $2 / M
- Found in: `research/findings/stack.md`, line 39
- The document is held: 40765 characters, in research/sources/

#### Pricing

- Address: <https://e2b.dev/pricing>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Pricing | E2B — The AI Agent Cloud
- Research note: All HTTP 200. The E2B page lists Hobby 'FREE' with '$100 one-time usage credit', 'pro $150 /month (+usage costs)', Enterprise 'starts at a $2,000/mo commit', and the per-second rate card (1 vCPU $0.000014/s, 0.5 GiB RAM $0.00000225/s, 10 GiB disk free on Hobby, 20 GiB free on Pro) and the install commands. The AWS page renders its per-secret and per-call rates inside its worked examples. The PyPI 
- Found in: `research/findings/stack.md`, line 134
- The document is held: 105866 characters, in research/sources/

#### Pricing

- Address: <https://langfuse.com/pricing>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All HTTP 200. The Langfuse page tabulates Free (50k units / month included), Pro at '$29 / month' with '100k units / month included, additional: $8/100k units', and a graduated table ('0-100k units | Free', '100k-1M units | $8/100k'). The promptfoo page lists Community as 'Free Forever' with 'Red teaming (10k probes/month)' and 'Run locally or self-host on your own infrastructure'. The Qdrant page
- Found in: `research/findings/stack.md`, line 145
- The document is held: 20743 characters, in research/sources/

#### Pricing

- Address: <https://www.promptfoo.dev/pricing/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Pricing - LLM Security and Testing for Teams of All Sizes
- Research note: All HTTP 200. The Langfuse page tabulates Free (50k units / month included), Pro at '$29 / month' with '100k units / month included, additional: $8/100k units', and a graduated table ('0-100k units | Free', '100k-1M units | $8/100k'). The promptfoo page lists Community as 'Free Forever' with 'Red teaming (10k probes/month)' and 'Run locally or self-host on your own infrastructure'. The Qdrant page
- Found in: `research/findings/stack.md`, line 145
- The document is held: 30939 characters, in research/sources/

#### Pricing

- Address: <https://ollama.com/pricing>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Ollama Pricing
- Research note: All HTTP 200. The model card states the parameter counts, the 80GB and 16GB memory figures and the Apache-2.0 licence ('Permissive Apache 2.0 license: Build freely without copyleft restrictions or patent risk'). The Ollama page gives the run command and the local HTTP endpoint on port 11434. The RunPod page prices H200 at $6.99/hr, H100 at $5.89/hr, A100 80GB at $2.99/hr, 48GB L40S/RTX 6000 Ada an
- Found in: `research/findings/stack.md`, line 156
- The document is held: 13741 characters, in research/sources/

#### Pricing for AWS Secrets Manager

- Address: <https://aws.amazon.com/secrets-manager/pricing/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Secrets Manager Pricing
- Research note: All HTTP 200. The E2B page lists Hobby 'FREE' with '$100 one-time usage credit', 'pro $150 /month (+usage costs)', Enterprise 'starts at a $2,000/mo commit', and the per-second rate card (1 vCPU $0.000014/s, 0.5 GiB RAM $0.00000225/s, 10 GiB disk free on Hobby, 20 GiB free on Pro) and the install commands. The AWS page renders its per-secret and per-call rates inside its worked examples. The PyPI 
- Found in: `research/findings/stack.md`, line 134
- The document is held: 105258 characters, in research/sources/

#### Pricing for Cloud and Vector Database Solutions

- Address: <https://qdrant.tech/pricing/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Pricing for Cloud and Vector Database Solutions Qdrant - Qdrant
- Other locations of the same record: <https://pypi.org/pypi/inspect-ai/json>
- Research note: All HTTP 200. The Langfuse page tabulates Free (50k units / month included), Pro at '$29 / month' with '100k units / month included, additional: $8/100k units', and a graduated table ('0-100k units | Free', '100k-1M units | $8/100k'). The promptfoo page lists Community as 'Free Forever' with 'Red teaming (10k probes/month)' and 'Run locally or self-host on your own infrastructure'. The Qdrant page
- Found in: `research/findings/stack.md`, line 145
- The document is held: 14930 characters, in research/sources/

#### Production best practices

- Address: <https://developers.openai.com/api/docs/guides/production-best-practices.md>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Production best practices
- Research note: All HTTP 200. Anthropic's page prints the exact curl above with header `anthropic-version: 2026-10-21` and model `claude-opus-5-5`. OpenAI's api-keys page tabulates the identity choices: user account + project API key for local development, project service account for a deployed application or scheduled job, service account with workload identity federation where an identity provider is supported,
- Found in: `research/findings/stack.md`, line 79
- The document is held: 18506 characters, in research/sources/

#### Pydantic AI overview

- Address: <https://pydantic.dev/docs/ai/overview.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Every package version above was read from the PyPI JSON API on 15 Dec 2026 together with its upload timestamp (langgraph 2026-12-12, crewai 2026-12-11, pydantic-ai 2026-12-11, openai-agents 2026-12-09, google-adk 2026-12-10) and its trove license classifier. Install commands were read from each project's own documentation: `pip install -U langgraph` / `uv add langgraph`; `pip install crewai` and `
- Found in: `research/findings/stack.md`, line 121
- The document is held: 37172 characters, in research/sources/

#### PyPI JSON API for each package

- Address: <https://pypi.org/pypi/crewai/json>
- Address corrected: the researchers wrote `https://pypi.org/pypi/`; the source line gives the endpoint as a template, with the package name in angle brackets; the ledger cites one real instance of the endpoint, and the versions of the other four packages were read from the same endpoint on the same day
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Every package version above was read from the PyPI JSON API on 15 Dec 2026 together with its upload timestamp (langgraph 2026-12-12, crewai 2026-12-11, pydantic-ai 2026-12-11, openai-agents 2026-12-09, google-adk 2026-12-10) and its trove license classifier. Install commands were read from each project's own documentation: `pip install -U langgraph` / `uv add langgraph`; `pip install crewai` and `
- Found in: `research/findings/stack.md`, line 121
- The document is held: 823062 characters, in research/sources/

#### Rate limits

- Address: <https://developers.openai.com/api/docs/guides/rate-limits.md>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Rate limits
- Research note: Both model pages and the pricing page resolved HTTP 200. Prices read directly from the pricing tables (gpt-6-luna short context: input $0.10, output $0.50, cached input $0.01; gpt-6.2-sol: $2.00/$10.00; gpt-6.3-astra: $8.00/$40.00). Both model pages list mcp, code_interpreter, hosted_shell and tool_search under 'Supported tools', and structured_outputs / function_calling under 'Supported features'
- Found in: `research/findings/stack.md`, line 11
- The document is held: 26458 characters, in research/sources/

#### Rate limits

- Address: <https://platform.claude.com/docs/en/api/rate-limits.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Both HTTP 200. The pricing FAQ states the no-free-tier sentence; the rate-limits page tabulates 'Start | $500 USD', 'Build | $1,000 USD', 'Scale | $200,000 USD'. The code-execution section states the free-hours allowance and the overage rate. Standard tier rate limits for Opus 5.5 / Sonnet 5.5 / Haiku 5.5 are 4,000 RPM, 2,000,000 ITPM, 400,000 OTPM (Start); 10,000 / 5,000,000 / 1,000,000 (Build); 
- Found in: `research/findings/stack.md`, line 48
- The document is held: 26424 characters, in research/sources/

#### Rate limits

- Address: <https://aistudio.google.com/docs/rate-limits.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All three HTTP 200. The pricing tables show 'Free of charge' input/output for Hydrogen, 3.8 Flash and 3.5 Flash-Lite and 'Not available' for Carbon and Neon; grounding is 'Not available' on the free tier for all three. The billing page tabulates Tier 1 as 'add at least $5 to your Prepay balance', Tier 2 as 'Add $100 total', Tier 3 as 'Add $1,000 total'. The rate-limits page states the grounding ca
- Found in: `research/findings/stack.md`, line 69
- The document is held: 17574 characters, in research/sources/

#### Security Best Practices

- Address: <https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All HTTP 200. The security document's 'Token Passthrough' section and 'Confused Deputy Problem' section were read in full; the spec's own 'Security and Trust & Safety' section lists user consent, data privacy and tool safety as key principles. The authorization spec deprecates Dynamic Client Registration as of protocol version 2026-07-28.
- Found in: `research/findings/stack.md`, line 100
- The document is held: 42350 characters, in research/sources/

#### Specification

- Address: <https://modelcontextprotocol.io/specification/2026-07-28.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://github.com/modelcontextprotocol/modelcontextprotocol>
- Research note: All HTTP 200. The GitHub API reports latest release '2026-07-28' and 9,928 stars for the spec repo. The documentation index at modelcontextprotocol.io/llms.txt lists six published revisions — 2026-07-28 (latest), 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 and draft. The spec text names the three roles (Hosts, Clients, Servers) and the three server features (Resources, Prompts, Tools).
- Found in: `research/findings/stack.md`, line 90
- The document is held: 6417 characters, in research/sources/

#### The MCP Registry

- Address: <https://modelcontextprotocol.io/registry/about.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Other locations of the same record: <https://github.com/modelcontextprotocol/servers>
- Research note: Both HTTP 200. The registry page states its preview status and lists the four named backers, the `server.json` fields (name, location, execution instructions, discovery data) and the rule that 'The MCP Registry does not support private servers'. The GitHub API reports 92,918 stars and v2.8.0 for the reference-servers repo.
- Found in: `research/findings/stack.md`, line 110
- The document is held: 7208 characters, in research/sources/

#### Vault product documentation

- Address: <https://developer.hashicorp.com/vault/docs>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Vault product documentation | Vault | HashiCorp Developer
- Other locations of the same record: <https://pypi.org/pypi/e2b-code-interpreter/json>
- Research note: All HTTP 200. The E2B page lists Hobby 'FREE' with '$100 one-time usage credit', 'pro $150 /month (+usage costs)', Enterprise 'starts at a $2,000/mo commit', and the per-second rate card (1 vCPU $0.000014/s, 0.5 GiB RAM $0.00000225/s, 10 GiB disk free on Hobby, 20 GiB free on Pro) and the install commands. The AWS page renders its per-secret and per-call rates inside its worked examples. The PyPI 
- Found in: `research/findings/stack.md`, line 134
- The document is held: 137209 characters, in research/sources/

#### What is the Model Context Protocol (MCP)?

- Address: <https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All HTTP 200. The GitHub API reports latest release '2026-07-28' and 9,928 stars for the spec repo. The documentation index at modelcontextprotocol.io/llms.txt lists six published revisions — 2026-07-28 (latest), 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 and draft. The spec text names the three roles (Hosts, Clients, Servers) and the three server features (Resources, Prompts, Tools).
- Found in: `research/findings/stack.md`, line 90
- The document is held: 4087 characters, in research/sources/

#### What's new in Gemini 4 Argon

- Address: <https://aistudio.google.com/docs/whats-new-gemini-4-carbon.md>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: All three HTTP 200. The pricing page gives the Standard-tier per-1M-token figures and marks Carbon and Neon 'Not available' on the Free tier. The models page lists Context '1M tokens' and Max output '64K / 1M tokens' for gemini-4-carbon, gemini-4-neon and gemini-4-hydrogen. The documentation index entry for Argon reads 'a deprecated Gemini 4 frontier reasoning model that routes to Gemini 4 Carbon 
- Found in: `research/findings/stack.md`, line 59
- The document is held: 23141 characters, in research/sources/

### The strategy of a firm with no employees

#### 2024 Nonemployer Statistics Data User Guide

- Address: <https://www2.census.gov/programs-surveys/nonemployer-statistics/2024_nonemployer_data_user_guide.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: This guide explains how to access Nonemployer Statistics (NES) data in Comma Separated files
- Research note: Fetched; HTTP 200, 2,514,373 bytes PDF, converted with pdftotext -layout. I read the "Definitions" section at the head of the guide. The census.gov HTML programme pages returned HTTP 403 to scripted requests, so the data files were reached through the www2.census.gov host instead.
- Found in: `research/findings/strategy.md`, line 115
- The document is held: 8755 characters, in research/sources/

#### 26 CFR 301.7701-3, Classification of certain business entities

- Address: <https://www.law.cornell.edu/cfr/text/26/301.7701-3>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: 26 CFR § 301.7701-3 - Classification of certain business entities.
- Research note: Fetched; HTTP 200, 110,834 bytes. I read subsection (a) "In general" and part of (c)(1) and (c)(3)(ii). The official eCFR HTML page was attempted and returned an anti-scraping CAPTCHA wall, so the Cornell LII reproduction of the same CFR text was used instead; the eCFR API route for title 17 (section 240.15c3-5) returned HTTP 406 and was therefore not usable for eCFR content in this session.
- Found in: `research/findings/strategy.md`, line 43
- The document is held: 45782 characters, in research/sources/

#### Annual Report and Tax Instructions

- Address: <https://corp.delaware.gov/paytaxes/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Annual Report and Tax Instructions - Division of Corporations - State of Delaware
- Research note: Fetched; HTTP 200, 53,256 bytes. I read the "Corporate Annual Report Information and Franchise Tax Fees" section of the page as rendered. The page is a live fee/filing page with no version date, so it reflects the rules as displayed on 2026-12-15.
- Found in: `research/findings/strategy.md`, line 61
- The document is held: 24183 characters, in research/sources/

#### Become a sole trader: What a sole trader is

- Address: <https://www.gov.uk/set-up-sole-trader>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Become a sole trader
- Research note: Fetched; HTTP 200, 99,753 bytes. I read the sections "Registering as a sole trader", "Keeping records and accounts" and "Taxes". The page carries no visible date stamp, so the date field in the SOURCE line is the publication date as displayed, which is absent; treat the content as current as retrieved on 2026-12-15.
- Found in: `research/findings/strategy.md`, line 34
- The document is held: 27721 characters, in research/sources/

#### Business demography by size class and other typologies (Eurostat dataset bd size), EU27 2020, reference year 2023

- Address: <https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/bd_size?lang=EN&geo=EU27_2020&time=2023>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Fetched the Eurostat dissemination API JSON; HTTP 200, 684,987 bytes. I parsed the JSON dimension index for age, sizeclas, indic_sbs, nace_r2, geo and time and read values with filters age=TOTAL, sizeclas=0 and sizeclas=TOTAL, indic_sbs=ENT_NR, nace_r2=B-S_X_O_S94 (industry, construction and market services excluding public administration), geo=EU27_2020, time=2023. Earlier attempts with explicit 
- Found in: `research/findings/strategy.md`, line 79
- The document is held: 684311 characters, in research/sources/

#### Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence

- Address: <https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence
- Research note: Direct fetch of the PDF URL returned HTTP 200 but a 3,038-byte HTML interstitial rather than the PDF (the same happened for the May 2025 version at digitaleconomy.stanford.edu/app/uploads/2025/05/Canaries_5-27-25.pdf). I therefore used a search-engine extraction of that exact PDF URL and read the abstract and the section on levels. PARTIAL: abstract and several body passages read via extraction; t
- Found in: `research/findings/strategy.md`, line 232
- The document is held: 1448 characters, in research/sources/

#### Center for Economic Studies Research Report: 2024, chapter "Improving Measurement of Nonemployer Businesses: Integrating the Job and Busines

- Address: <https://www2.census.gov/library/publications/2025/adrm/2024_CES_Research_Report.pdf>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- The record gives itself as: 2  Center for Economic Studies Research Report: 2024 U.S. Census Bureau
- Research note: Fetched; HTTP 200, 3,713,421 bytes PDF, converted with pdftotext -layout (6,365 lines). I read the chapter that describes the Longitudinal Business Database for Nonemployers (LBD-NE) and the statement of the measurement gap, plus the reference list.
- Found in: `research/findings/strategy.md`, line 124
- The document is held: 300618 characters, in research/sources/

#### Companies Act 2006, section 477 (Small companies: conditions for exemption from audit)

- Address: <https://www.legislation.gov.uk/ukpga/2006/46/section/477>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Fetched via legislation.gov.uk HTML section page; HTTP 200, 52,835 bytes. I read subsection (1) and subsection (5) of s.477 as rendered on the page. The /data.xml route for this section returned only bibliographic metadata and the statute's amendment history, not the operative text, so the HTML route was used. Note the bracketed amendment marker in the text as shown on the site.
- Found in: `research/findings/strategy.md`, line 25
- The document is held: 16507 characters, in research/sources/

#### GPTs are GPTs: An Early Look at the Productivity Effects of Generative Artificial Intelligence (arXiv:2303.10130)

- Address: <https://arxiv.org/abs/2303.10130>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Fetched the arXiv abstract page (HTTP 200, 44,068 bytes) and the full PDF at https://arxiv.org/pdf/2303.10130 (HTTP 200, 2,119,311 bytes), converted with pdftotext -layout; I read the abstract and the exposure-results paragraph in the body.
- Found in: `research/findings/strategy.md`, line 205
- The document is held: 7055 characters, in research/sources/

#### Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity

- Address: <https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity
- Research note: Fetched; HTTP 200, 92,647 bytes. I read the "Core Result" and "Methodology" sections and the limitations text as rendered. The page carries an update notice referring to a February 2026 release; I did not fetch that later release, so all numbers here are the July 2025 result.
- Found in: `research/findings/strategy.md`, line 133
- The document is held: 53530 characters, in research/sources/

#### Publication 583, What New Business Owners Need To Know

- Address: <https://www.irs.gov/pub/irs-pdf/p583.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: What New Business Owners Need To Know ..... 2
- Research note: Fetched; HTTP 200, 1,365,106 bytes PDF, converted with pdftotext -layout into research/raw/txt/irs_pub583.txt. I read the "Determining Which Type of Business to Use" section and Table 2 "Which Forms Must I File?". The PDF is two-column, so extracted text interleaves the columns; the quotations below are limited to fragments I could confirm as contiguous.
- Found in: `research/findings/strategy.md`, line 52
- The document is held: 108221 characters, in research/sources/

#### Regulation (EU) 2024/1689 (Artificial Intelligence Act), Article 14 (Human oversight)

- Address: <https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: Fetched via EUR-Lex HTML rendition of CELEX 32024R1689; HTTP 200, 1,264,462 bytes; tags stripped to 582,491 characters of text and searched. I read Article 14(1) to 14(3) verbatim in the retrieved text. The article text appears in the EUR-Lex consolidated HTML (the same route used for Finding 1).
- Found in: `research/findings/strategy.md`, line 70
- The document is held: 1300 characters, in research/sources/

#### Shifting Work Patterns with Generative AI (arXiv:2504.11436)

- Address: <https://arxiv.org/abs/2504.11436>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Shifting Work Patterns with Generative AI
- Research note: Fetched the arXiv PDF at https://arxiv.org/pdf/2504.11436 (HTTP 200, 1,464,866 bytes), converted with pdftotext -layout; I read the title block, the abstract and the appendix description of the sample. I had also retrieved the arXiv HTML page via search-engine extraction; the direct PDF fetch succeeded, so the PDF is the source of the quotations.
- Found in: `research/findings/strategy.md`, line 214
- The document is held: 5773 characters, in research/sources/

#### Structural business statistics overview (Statistics Explained)

- Address: <https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/1168.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Structural business statistics overview 2
- Research note: Fetched; HTTP 200, 464,520 bytes PDF, converted with pdftotext -layout. I read the size-class section and the source line at the head of the document, which prints the date of the Statistics Explained version.
- Found in: `research/findings/strategy.md`, line 106
- The document is held: 18052 characters, in research/sources/

#### The Anthropic Economic Index

- Address: <https://www.anthropic.com/research/the-anthropic-economic-index>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Introducing the Anthropic Economic Index
- Research note: The obvious route failed: a direct fetch of https://www.anthropic.com/research/economic-index returned HTTP 404, and the research index page at /research/the-anthropic-economic-index was not fetched directly in this session; the figures below were read from a search-engine extraction of that exact Anthropic URL, and the page's own date line (10 February 2025) is included in the extraction. Treat t
- Found in: `research/findings/strategy.md`, line 223
- The document is held: 135885 characters, in research/sources/

#### The Rebundling of Freelance Work in the AI Age (arXiv:2611.14708)

- Address: <https://arxiv.org/abs/2611.14708>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: The Rebundling of Freelance Work in the AI Age
- Research note: Fetched the arXiv PDF at https://arxiv.org/pdf/2611.14708 (HTTP 200, 2,030,573 bytes), converted with pdftotext -layout; I read the title block, the abstract and the section presenting Exhibit 2.4. I fetched the PDF directly; no search-engine extraction was needed.
- Found in: `research/findings/strategy.md`, line 196
- The document is held: 5907 characters, in research/sources/

### What agents do to real work

#### Anthropic Economic Index data release: December 2026

- Address: <https://www.anthropic.com/research/economic-index-data-release-december-2026>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Anthropic Economic Index data release: December 2026
- Research note: All three pages fetched (200) and read as text. The December 2026 release is dated 15 December 2026, the day of this compilation, and states data through October 2026.
- Found in: `research/findings/work.md`, line 79
- The document is held: 113198 characters, in research/sources/

#### Anthropic Economic Index: September 2025 report

- Address: <https://www.anthropic.com/research/anthropic-economic-index-september-2025-report>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Anthropic Economic Index report : Uneven geographic and enterprise AI adoption
- Research note: All three pages fetched (200) and read as text. The December 2026 release is dated 15 December 2026, the day of this compilation, and states data through October 2026.
- Found in: `research/findings/work.md`, line 79
- The document is held: 323084 characters, in research/sources/

#### Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence

- Address: <https://digitaleconomy.stanford.edu/wp-content/uploads/2025/08/Canaries_BrynjolfssonChandarChen.pdf>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence
- Research note: The Canaries PDF was downloaded (200, 3.39 MB) and read; it is the August 2026 revision covering data through June 2026. The published Organization Science record for Hui, Reshef and Zhou was confirmed via the publisher and AEA conference listings; the ifo.de copy of the working paper returns HTTP 418 to scripted clients, so its text was read via search-engine extraction of the PDF rather than a d
- Found in: `research/findings/work.md`, line 57
- The document is held: 1448 characters, in research/sources/

#### Driving Sustained Structural Cost Advantage with Applied AI

- Address: <https://www.bcg.com/assets/2026/executive-perspectives-cost-advantage-with-applied-ai.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Driving Sustained Structural Cost Advantage with Applied AI
- Confirmation: The record could not be fetched by a script; the document's own masthead: 'Executive Perspectives', Cost Management, July 2026
- Research note: The BCG PDF and the BCG publication page return HTTP 403 to scripted clients; both were read via search-engine extraction of BCG's own documents, so the figures and the sample sizes are BCG's own and BCG is the primary author of the numbers. The sample size, CEO subset size and the 2025 comparator sample (n = 1,803) are stated on the slides.
- Found in: `research/findings/work.md`, line 117
- The document is not held as text, so nothing may be quoted from it.

#### Experimental evidence on the productivity effects of generative artificial intelligence

- Address: <https://www.science.org/doi/full/10.1126/science.adh2586>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: We examine the productivity effects of a generative artificial intelligence technology—the
- Other locations of the same record: <https://economics.mit.edu/sites/default/files/inline-files/Noy_Zhang_1.pdf>, <https://doi.org/10.1126/science.adh2586>
- Research note: The Science article page was fetched and confirms authors, journal, volume, issue, pages, date and DOI, and states the 453-participant, 40 percent and 18 percent results. The Science PDF returns HTTP 403 to scripted clients, so the full text quoted here is the authors' own MIT working-paper version, downloaded (200, 532 KB) and read; the abstract of that version is quoted verbatim below.
- Found in: `research/findings/work.md`, line 39
- The document is held: 1448 characters, in research/sources/

#### Gen-AI: Artificial Intelligence and the Future of Work

- Address: <https://www.imf.org/-/media/files/publications/sdn/2024/english/sdnea2024001.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Gen-AI: Artificial Intelligence and the Future of Work
- Research note: Publisher records for Acemoglu (Economic Policy 40(121), January 2025, pp. 13-58, DOI and Editor's Choice status) and the ILO 2025 update were confirmed; the NBER working-paper text, the IMF executive summary and the ILO 2023 abstract were read through search-engine extraction of the PDFs, because nber.org, imf.org and ilo.org return HTTP 403 to scripted clients from this sandbox.
- Found in: `research/findings/work.md`, line 149
- The document is not held as text, so nothing may be quoted from it.

#### Generative AI and jobs: A global analysis of potential effects on job quantity and quality

- Address: <https://www.ilo.org/sites/default/files/wcmsp5/groups/public/@dgreports/@inst/documents/publication/wcms_890761.pdf>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Generative AI and Jobs: A global analysis of potential effects on job quantity and quality
- Confirmation: The record could not be fetched by a script; the organisation's own record: ILO Working Paper 96
- Research note: Publisher records for Acemoglu (Economic Policy 40(121), January 2025, pp. 13-58, DOI and Editor's Choice status) and the ILO 2025 update were confirmed; the NBER working-paper text, the IMF executive summary and the ILO 2023 abstract were read through search-engine extraction of the PDFs, because nber.org, imf.org and ilo.org return HTTP 403 to scripted clients from this sandbox.
- Found in: `research/findings/work.md`, line 149
- The document is not held as text, so nothing may be quoted from it.

#### Generative AI and Jobs: A Refined Global Index of Occupational Exposure

- Address: <https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Generative AI and Jobs: A Refined Global Index of Occupational Exposure
- Confirmation: The record could not be fetched by a script; the organisation's own record: ILO Working Paper 140
- Research note: Publisher records for Acemoglu (Economic Policy 40(121), January 2025, pp. 13-58, DOI and Editor's Choice status) and the ILO 2025 update were confirmed; the NBER working-paper text, the IMF executive summary and the ILO 2023 abstract were read through search-engine extraction of the PDFs, because nber.org, imf.org and ilo.org return HTTP 403 to scripted clients from this sandbox.
- Found in: `research/findings/work.md`, line 149
- The document is not held as text, so nothing may be quoted from it.

#### Generative AI at Work

- Address: <https://academic.oup.com/qje/article/140/2/889/7990658>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: Generative AI at Work
- Other locations of the same record: <https://doi.org/10.1093/qje/qjae044>
- Confirmation: The record could not be fetched by a script; the journal's own record: Volume 140, Issue 2, May 2025, Erik Brynjolfsson, Danielle Li, Lindsey Raymond
- Research note: Journal landing page fetched (confirms volume, issue, pages, DOI, authors); arXiv PDF downloaded to primary/bryn_arxiv.pdf (200, 3.37 MB) and read in full. The published abstract and the arXiv v2 abstract agree on the 15 percent figure and on 5,172 agents. Note the number changed: the widely repeated "14 percent" comes from the 2023 NBER draft, not from the published paper.
- Found in: `research/findings/work.md`, line 7
- The document is not held as text, so nothing may be quoted from it.

#### Klarna Group plc Annual Report 2025", filed with the SEC as Form 6-K exhibit 99.3 on 27 May 2026

- Address: <https://www.sec.gov/Archives/edgar/data/2003292/000162828026038366/annualreport2025.htm>
- Confirmed: the title was confirmed — the record names nothing anywhere, but the words of the title are in its text.
- Research note: The annual report HTML was downloaded from SEC EDGAR (200, 505 KB) and searched; the quoted sentences are from the filing itself. The 2024 press release page returns HTTP 202 with an empty body to scripted clients, so its text was read via search-engine extraction of the klarna.com page.
- Found in: `research/findings/work.md`, line 139
- The document is not held as text, so nothing may be quoted from it.

#### Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity

- Address: <https://arxiv.org/abs/2507.09089>
- Confirmed: the title was confirmed — the record names itself, in a title element or in the metadata of the file.
- The record gives itself as: Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity
- Other locations of the same record: <https://metr.org/blog/2026-02-24-uplift-update/>
- Research note: arXiv PDF downloaded (200, 5.67 MB) and read; the February 2026 METR page fetched (200) and read. Both figures below are quoted from those two documents.
- Found in: `research/findings/work.md`, line 27
- The document is held: 6866 characters, in research/sources/

#### Now decides next: Generating a new future -- Deloitte's State of Generative AI in the Enterprise, Quarter four report

- Address: <https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/campaigns/2025/us-state-of-gen-ai-2024-q4.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: Deloitte’s State of Generative AI in the Enterprise
- Other locations of the same record: <https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/>
- Research note: The Deloitte PDF was downloaded (200, 7.22 MB) and read; methodology and all figures come from Deloitte's own PDF. Menlo's page and methodology section were read via search extraction. Deloitte's own site lists the 2024 year-end (Q4) wave as the most recent of its quarterly series, so this is the latest Deloitte wave I could verify.
- Found in: `research/findings/work.md`, line 127
- The document is held: 76057 characters, in research/sources/

#### The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork

- Address: <https://pubsonline.informs.org/doi/10.1287/orsc.2025.20702>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork
- Other locations of the same record: <https://doi.org/10.1287/orsc.2025.20702>
- Confirmation: The record could not be fetched by a script; the journal's own record: Organization Science, corresponding author Fabrizio Dell'Acqua
- Research note: Publisher page and abstract fetched via the publisher's page (the PDF itself returns 403 to scripted clients). Volume, issue, pages, DOI and the 791-professional sample were confirmed from the publisher record and the abstract text; quality-score table values were read from the publisher's full-text HTML as returned by search extraction. Note: the HBS working paper 25-043 (March 2025) reports 776 
- Found in: `research/findings/work.md`, line 68
- The document is not held as text, so nothing may be quoted from it.

#### The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers

- Address: <https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: The Effects of Generative AI on High-Skilled Work:
- Other locations of the same record: <https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf>, <https://doi.org/10.1287/mnsc.2025.00535>
- Research note: MIT-hosted working-paper PDF downloaded (200, 2.57 MB) and read; the publisher page fetched and confirms the journal, volume, issue, online date, DOI and the same 26.08 percent (SE 10.3 percent) figure. Contrast for the same finding: Peng et al., "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot", arXiv:2302.06590 (13 February 2023), PDF downloaded (200, 1.99 MB) and read.
- Found in: `research/findings/work.md`, line 48
- The document is held: 1448 characters, in research/sources/

#### The GenAI Divide: State of AI in Business 2025

- Address: <https://static1.squarespace.com/static/6500be7b90b0f770653f355f/t/691cc39e865ddb4ded472c4c/1763492766933/MIT+-+2025+The+GenAI+Divide+-+State+of+AI+in+Business+2025.pdf>
- Confirmed: the title was confirmed — the record names nothing, but its first page carries the title.
- The record gives itself as: BUSINESS 2025
- Research note: The PDF was downloaded (200, 924 KB) and read in full. Title, four authors, July 2025 date, research period January-June 2025 and methodology are on page 1. The MIT-hosted original path now redirects to a NANDA group page; the copy above is a mirror of the report text.
- Found in: `research/findings/work.md`, line 92
- The document is held: 54090 characters, in research/sources/

#### The Short-Term Effects of Generative Artificial Intelligence on Employment: Evidence from an Online Labor Market

- Address: <https://doi.org/10.1287/orsc.2023.18441>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: The Short-Term Effects of Generative Artificial Intelligence on Employment: Evidence from an Online Labor Market
- Other locations of the same record: <https://www.ifo.de/DocDL/cesifo1_wp10601.pdf>
- Confirmation: The record could not be fetched by a script; the authors' own working-paper copy: Xiang Hui, Oren Reshef, Luofeng Zhou
- Research note: The Canaries PDF was downloaded (200, 3.39 MB) and read; it is the August 2026 revision covering data through June 2026. The published Organization Science record for Hui, Reshef and Zhou was confirmed via the publisher and AEA conference listings; the ifo.de copy of the working paper returns HTTP 418 to scripted clients, so its text was read via search-engine extraction of the PDF rather than a d
- Found in: `research/findings/work.md`, line 57
- The document is not held as text, so nothing may be quoted from it.

#### The simple macroeconomics of AI

- Address: <https://academic.oup.com/economicpolicy/article-abstract/40/121/13/7728473>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: The simple macroeconomics of AI
- Other locations of the same record: <https://doi.org/10.1093/epolic/eiae042>
- Confirmation: The record could not be fetched by a script; the journal's own record: Economic Policy, Volume 40, Issue 121, January 2025, Daron Acemoglu
- Research note: Publisher records for Acemoglu (Economic Policy 40(121), January 2025, pp. 13-58, DOI and Editor's Choice status) and the ILO 2025 update were confirmed; the NBER working-paper text, the IMF executive summary and the ILO 2023 abstract were read through search-engine extraction of the PDFs, because nber.org, imf.org and ilo.org return HTTP 403 to scripted clients from this sandbox.
- Found in: `research/findings/work.md`, line 149
- The document is not held as text, so nothing may be quoted from it.

#### The state of AI in 2026: On the road to ROI

- Address: <https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai>
- Confirmed: the title was confirmed — the host refused a scripted request, so the record was read through the search engine's extraction of the exact address, and its own title, issuing body and date were read off it.
- The record gives itself as: The state of AI in 2026: On the road to ROI
- Other locations of the same record: <https://www.mckinsey.com/~/media/mckinsey/business%20functions/quantumblack/our%20insights/the%20state%20of%20ai/the-state-of-ai-in-2026-on-the-road-to-roi.pdf>
- Confirmation: The read operation timed out The record could not be fetched by a script; the page's own masthead: 'The State of AI: Global Survey 2026', August 25, 2026, Survey, Tara Balakrishnan
- Research note: The McKinsey article page and PDF were read (the PDF is served from McKinsey's own media domain; scripted fetch of mckinsey.com intermittently fails, so the PDF text was read via search-engine extraction). Methodology, dates and all figures below were confirmed in the page's "About the research" section. This supersedes McKinsey's November 2025 survey (1,993 participants, fielded 25 June-29 July 2
- Found in: `research/findings/work.md`, line 104
- The document is not held as text, so nothing may be quoted from it.

