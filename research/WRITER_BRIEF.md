# Writer brief — The One-Person Company

You are writing chapters of a finished, standalone book: a recipe book for a
single operator running a business whose workers are AI agents. Work in
/workspace/One-Person-Company. Write only the chapter files you are assigned
(in source/chapters/). Do not edit any other file.

## Read first

1. research/BRIEF.md — what the book is, what it refuses, the rule of independence.
2. research/VOICE.md — the voice.
3. source/chapters/ch01.tex — the pattern chapter. Copy its shape exactly.
4. research/FINDINGS.md — the consolidated dossier (the claims you may make).
5. The domain reports named in your assignment under research/findings/ — they carry the
   exact numbers, the SOURCE lines, the QUOTE, the CAUTION and the USE for each finding.
   Read the findings for your chapters carefully before writing. Use the numbers exactly.
6. research/citation_index.md — every title you may cite.

## The form: every chapter is a recipe

Every chapter file has exactly this skeleton (nothing before \chapter):

    \chapter{EXACT TITLE FROM YOUR ASSIGNMENT}
    \label{ch:NN}
    \recipelead{One sentence, 20-35 words, in the present tense, saying what the recipe is for.}
    \begin{recipe}{The situation}
    ...
    \end{recipe}
    \begin{recipe}{What you need}
    ...
    \end{recipe}
    \begin{recipe}{How to execute}
    ...
    \end{recipe}
    \begin{recipe}{How you know it worked}
    ...
    \end{recipe}
    \begin{recipe}{When it goes wrong}
    ...
    \end{recipe}

Rules that the manuscript gate enforces mechanically:

- The five \begin{recipe}{...} headings must be exactly: The situation, What you need,
  How to execute, How you know it worked, When it goes wrong — in that order, once each.
  No other text outside them.
- NO \section, \subsection or other sectioning, and NO \footnote. Structure inside a part
  comes from \begin{steps}...\end{steps}, the boxed environments below, and paragraph breaks.
- At least THREE index entries per chapter: \idx{term} at the first use of a key term. Use
  lower-case singular terms the glossary would hold (e.g. \idx{capability frontier}).
- At least TWO citations per chapter (three or four preferred), using \sref (below).
- British spelling (organisation, recognise, programme, licence noun / license verb,
  judgement). One term per idea, the same term every time.
- Escape LaTeX specials in prose: write \% \& \_ \# and \$. Dollar amounts: \$0.70.
  Use --- for an em dash and -- for an en dash. Use curly quotes “like this” or
  \enquote{...}. Never leave a bare % or & or _ in prose.
- No $...$ maths; avoid it entirely.
- No placeholder text of any kind, no TODO.

## Citations: the only way to cite a source

Use \sref{EXACT OR DISTINCTIVE TITLE}{Display, Year}, e.g.

    \sref{Measuring AI Ability to Complete Long Software Tasks}{METR, 2026}

The FIRST argument must be copied from research/citation_index.md (the exact title, or an
unambiguous exact substring of it of at least 12 characters; escape & as \&). The gate
checks it against the ledger. A source not in that list may NOT be cited. The SECOND
argument is what the reader sees: author or body, and year, short. Cite at the point the
claim is made. Never invent a citation. Never cite from memory.

## Numbers, names and facts

Use only facts, numbers, dates, case names and quotations that appear in the findings
files or research/FINDINGS.md. Give the number with its sample and the caveat where the
finding's CAUTION gives one. Do not round a measured number differently from the finding.
Do not add claims the evidence refuses: no count of one-person companies (none exists), no
claim that a one-person business is safer / more profitable / more ethical, no "buyers pay
less", no prediction of when agents will be good enough, no list of the author's other
work, no reference to any other book. No tool catalogue: name a tool only if the finding
names it or it is the book's own repository code (code/), and pin a version where you
name one.

## Optional boxes and devices (use where they help; keep the form)

- \begin{reason} ... \end{reason} for the general claim and its evidence and limit (2-4
  sentences). The argument lives in these boxes inside recipes.
- \begin{judgement} ... \end{judgement} for the operator's judgement call and what it
  turns on.
- \handover{given}{returns} — a boxed statement of what the agent is given and what it returns.
- \begin{steps} ... \item ... \end{steps} for an ordered procedure.
- \begin{heldquote}{Attribution, Year} ... \end{heldquote} — a verbatim quotation. ONLY use
  one when you have found the exact words in a file under research/sources/ (use grep to
  confirm; whitespace is collapsed but every word must match). Maximum two per chapter. If
  you cannot confirm it there, paraphrase and cite instead.
- Tables are allowed with booktabs (\begin{tabularx}{\textwidth}{...}, \toprule, ...).
  Keep them narrow enough for a 4.6-inch measure.
- Do NOT insert code listings; the editor inserts them.

## Length

Each chapter has a target (given in your assignment). The gate fails a chapter under 950
or over 2,600 words. Aim for the target in the middle of your range; do not pad. Write as
many words as the recipe needs and no more.

## Voice reminders

Say what happens, then why, then what to do. Name the mechanism, not the mood. Prefer the
measured number to the assertion and say which it is. State the constraint in the same
breath as the opportunity. No rhetorical questions. No sentence that announces the
chapter ("In this chapter…"). No adjective the evidence has not earned. Steps are written
as instructions to a competent stranger, in the imperative. The failure part names the
symptom first, then the cost, then the correction — every recipe has at least one failure.

## What good looks like

Read source/chapters/ch01.tex: the five parts, the reason boxes, the judgement box, the
handover, the citations, the failure part with symptom / cost / correction. Write at that
density and that level of specificity. A reader must be able to do the thing on a Tuesday
afternoon: name the tool where one exists, give the command where there is one, give the
test and the number.

## Before you finish

1. Re-read your file for the gate list: five exact part headings in order; no \section /
   \footnote; title/label/lead correct; at least 3 \idx; at least 2 \sref with titles copied
   from the index; escaped specials; no bare % & _ $.
2. Check the file's word count roughly (aim for your target; hard limits 950–2600).
3. Report back: the files written, their approximate word counts, and anything you could
   not support from the findings.
