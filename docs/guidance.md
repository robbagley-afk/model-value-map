# Model and Effort Guidance
Updated: 2026-11-28. Source: https://robbagley-afk.github.io/model-value-map/
Revision: 51b4bc70483b8c7cce4929d1cc300feaed3f345dbf3df830e4a540ef15e56f07

## How to use
Use the section for the platform you run on. For each kind of task, recommend the listed pick first.
Move to the listed upgrade only when the pick fails a check or the task is harder than the examples.
Scores and costs come from the sources at the end of this file. Refresh installed instructions by
comparing Revision, not the Updated date. Revision hashes this guidance content, so same-day changes
are detected. These public guides are read-only sources for consumers. Changes reach this website
only after its maintainer builds, validates, commits and pushes the source repository. Editing a
separate note does not publish here.

## Rule
Start with the lowest-cost available setting that reliably passes the task checks. Compare eligible settings on the same task benchmark and version. As a guide, an upgrade should add about 5 points per doubling of benchmark cost, or about 75 Elo on GDPval. On a close call, favor the cheaper, faster setting when both meet the task requirements. Escalate when failures or rework justify it.
Filter to settings available on your plan and able to use the required tools. Set the minimum quality and reliability for the task, then compare score, cost and comparable time. Drop settings another eligible option matches or beats on every measured dimension and improves on at least one. Measure first-pass completion and time including retries on recurring work. API benchmark costs and times describe the test workload. Subscription usage and workflow duration need their own evidence.
Live comparison: https://paretonet.dev/. Explore model and effort tradeoffs there, then confirm exact task fit here.
Underlying benchmark methodology: https://artificialanalysis.ai/methodology.

## Overall general purpose recommendation
GPT-6.2 Sol at medium effort. Reviewed 2026-11-28. AA v5.0.2 Sol Medium scores 52.43 at $0.4061 per API task. High gains 2.41 points for 1.39× cost, about 5.11 per doubling within the close-call band. Medium is 4.02 versus 6.08 minutes per same AA Index task and scores 70.28% versus 69.85% on AutomationBench. This general recommendation is for ordinary branching tool work. Check task-specific guidance and actual plan access. This is the maintained general-purpose pick, not a universal benchmark winner. A review is due after seven days. Source: https://artificialanalysis.ai/models/gpt-6-2-sol

## When to use GPT-6.1 Terra
Every number below is already sourced in this guide's task rows and news. API task costs do not measure subscription usage. Terra is available in Work, Codex and the API only, not in ChatGPT Chat.
- **Scripted relays and ordinary branching tool workflows**: start with Terra low ($0.07, AutomationBench 56.2%). Terra medium scores 58% at $0.17 and adds 1.6 points for 2.43x the cost, which does not clear the upgrade rule. Use a higher effort only after a failed task check.
- **General-purpose default**: Terra medium (AutomationBench 58% at $0.17). Sol medium adds 5 points at $0.36 (2.1x the cost), or 4.6 points per cost doubling, below the 5-point threshold.
- **General agentic judgment on a budget**: Terra high ($0.26, index 42.4) is the cheaper choice next to Sol xhigh ($0.76, index 52).
- **Do not pick Terra for facts, names, messages, money or records**: use Sol low ($0.16, AA-Omniscience 38) and verify consequential claims.
- **Do not pick Terra for coding**: use Sol xhigh ($0.76, 54%).
Source: https://artificialanalysis.ai/models/comparisons/gpt-6-1-terra-medium-vs-gpt-6-1-sol-medium

## Claude (Anthropic) - for Claude Code and Claude apps
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): Haiku 5.5 low ($0.04, 19). Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): Fable 5.2 low ($3.10, 68.0%) AA tested Anthropic's Default Fallback configuration.. Upgrade: Upgrade only after a failed workload check..
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): Haiku 5.5 max ($0.21, 1628  Elo). Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **People, messages, money, records** (Names, messages, payments and records checked against sources): Fable 5.2 low ($3.10, 62.93) AA tested Anthropic's Default Fallback configuration.. Upgrade: Verify consequential claims against primary sources..
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): Haiku 5.5 xhigh ($0.30, 67.5%). Upgrade: No routine upgrade pays in the historical approximate vendor chart. No claim of must-succeed browser reliability.
- **Agentic coding** (Multi-file changes, debugging and repository work): Opus 5.5 high ($3.46, 56.06% Terminal-Bench 4.1).. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established. Reviewed: Fable 5.1 xhigh costs more and scores lower than Opus 5.5 high..
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): Opus 5.5 high ($3.46, 56.06% Terminal-Bench 4.1).. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established. Reviewed: Fable 5.1 xhigh costs more and scores lower than Opus 5.5 high..
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): Haiku 5.5 xhigh ($0.12, 43%) AA-Omniscience 6: independently verify research facts and use the facts row when recall matters.. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): Haiku 5.5 xhigh ($0.25, index 35), for branching SaaS and tool workflows. It scores higher than Sonnet 5.5 medium at 0.32x the cost. Use Opus low for factual recall.. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..

## Codex (OpenAI) - for Codex and ChatGPT
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): GPT-6 Luna low ($0.01, 10) Narrow supplied-input transformations only, with schema/content checks; tool workflows use the relay row.. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): GPT-6.2 Sol medium ($0.4061, 70.28% AutomationBench). Work/Codex/API availability, with paid plan and account access checked before use.. Upgrade: Upgrade only after a failed workload check. API task cost does not measure subscription usage..
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): GPT-6 Luna max ($0.07, 1445  Elo). Upgrade: Sol max GDPval 1608/$0.72 adds163  Elo over Luna max1445/$0.07 for10.29x cost:48.5  Elo per doubling, below75. Upgrade only for a failed workload check, not on this value rule..
- **People, messages, money, records** (Names, messages, payments and records checked against sources): GPT-6.1 Sol low ($0.16, 38). Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): GPT-6 Luna max ($0.22, 49%). Upgrade: No routine upgrade pays in the historical approximate vendor chart. No claim of must-succeed browser reliability.
- **Agentic coding** (Multi-file changes, debugging and repository work): GPT-6.2 Sol high ($0.5636, 58.08% Terminal-Bench 4.1). Verify Work, Codex, or API access.. Upgrade: Astra or higher effort requires task-specific evidence after failed coding checks..
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): GPT-6.2 Sol medium ($0.4061, 53.54% Terminal-Bench 4.1). Use a narrow spec, a clear reproducer, and deterministic acceptance checks.. Upgrade: Use GPT-6.2 Sol high if the reproducer or acceptance checks fail, or the fix expands to several components..
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): GPT-6.1 Sol low ($0.13, 47%). Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): GPT-6.2 Sol medium ($0.4061, index 52.43). Verify Work, Codex, or API access.. Upgrade: Use GPT-6.2 Sol high when medium fails a task check or the cost of rework justifies the premium..

## Gemini (Google)
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): Gemini 3.8 Flash low (index 22; cost per task unavailable), supplied-input deterministic steps only; no priced rank. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): Gemini 4 Neon low ($0.7452, 75.99% AutomationBench). Gemini API and paid Antigravity Pro/Ultra, verify the selected surface.. Upgrade: Medium adds 1.81 points for 2.56x API task cost. Use a higher effort only after a failed workload check..
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): Gemini 4 Argon high ($1.62, 1631  Elo) Paid Standard API evidence; Antigravity access not verified by this review, so confirm the current product/plan selector. Current v5.0.2 API task estimate: $3.53 through November 30; $7.06/task from December 1 assuming unchanged tokens. Historical benchmark costs stay frozen separately.. Upgrade: For an unavailable Argon surface, select an available measured model and verify output. Flash medium: v5.0.2 index 30.08, Terminal-Bench 4.1 19.70%, $2.61 per API task at the introductory rates. Historical v4.3.2 no-tools HLE high48% uses its separate $3.49 cost. API price does not measure Antigravity plan usage..
- **People, messages, money, records** (Names, messages, payments and records checked against sources): Gemini 4 Neon low ($0.7452, AA-Omniscience 48.5). Gemini API and paid Antigravity Pro/Ultra, verify selected surface. Independently verify consequential claims.. Upgrade: Medium adds 2.6 AA-Omniscience points for 2.56x cost. Upgrade after a failed workload check, not as a routine default..
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): Not yet evaluated.
- **Agentic coding** (Multi-file changes, debugging and repository work): Gemini 4 Neon high ($3.7428, 63.64% Terminal-Bench 4.1). Gemini API and paid Antigravity Pro/Ultra, verify the selected surface.. Upgrade: Xhigh adds 1.52 points for 1.72× API task cost. Escalate only after a failed task check..
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): Gemini 4 Neon high ($3.7428, 63.64% Terminal-Bench 4.1). Gemini API and paid Antigravity Pro/Ultra, verify the selected surface.. Upgrade: Xhigh adds 1.52 points for 1.72× API task cost. Escalate only after a failed task check..
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): Gemini 4 Argon high ($1.62, 57%) Paid Standard API evidence; Antigravity access not verified by this review, so confirm the current product/plan selector. Current v5.0.2 API task estimate: $3.53 through November 30; $7.06/task from December 1 assuming unchanged tokens. Historical benchmark costs stay frozen separately.. Upgrade: For an unavailable Argon surface, select an available measured model and verify output. Flash medium: v5.0.2 index 30.08, Terminal-Bench 4.1 19.70%, $2.61 per API task at the introductory rates. Historical v4.3.2 no-tools HLE high48% uses its separate $3.49 cost. API price does not measure Antigravity plan usage..
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): Gemini 4 Neon medium ($1.9046, index 54.91). Verify Gemini API or paid Antigravity access.. Upgrade: Use Neon high if a failed check or the task cost of rework justifies the premium..

## Grok (xAI)
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): Grok 4.7 low ($2.92, 31). Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): Grok 4.6 xhigh ($4.68, 67%) where accessible. AA marks it deprecated. The documented US endpoint has a 10% token surcharge.. Upgrade: If Grok 4.6 access is unavailable, Grok 4.7 xhigh ($7.77, 66%) is the highest measured result on the current API line..
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): Grok 4.7 high ($2.36, 1717  Elo). Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **People, messages, money, records** (Names, messages, payments and records checked against sources): Grok 4.7 low ($2.92, 27). Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): Not yet evaluated.
- **Agentic coding** (Multi-file changes, debugging and repository work): Grok 4.7 high ($6.18, 24.75% Terminal-Bench 4.1).. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): Grok 4.7 high ($6.18, 24.75% Terminal-Bench 4.1).. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): Grok 4.6 medium ($1.14, 42%) Historical no-tools HLE score and v4.3.2 cost. AA marks this generation deprecated. Verify access on the intended endpoint.. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): Grok 4.7 low ($2.92, 31). Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..

## Local model (LM Studio)
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): Gemma 4 26B-A4B ($0) for long context, vision, and reformatting. Qwen3-14B 6-bit ($0) on client laptops for strict JSON extraction and triage. Upgrade: Use Qwen3-14B ($0) locally for strict JSON schema compliance (6/6 valid JSON, 0 syntax errors, 44/44 or 100% overall across 3 serial runs with temperature 0.0, prompted concise CoT, and schema example anchors; Gemma broke JSON on 1 to 2 of 6 extractions after audit). In the cloud, use Haiku 5.5 low ($0.02).
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): Light use only. Tool calls 3/4 in-house, AutomationBench 2% (AA estimate). Validate every call. Upgrade: Sonnet 5.5 low.
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): Reformatting only. GDPval 566 (AA estimate).
- **People, messages, money, records** (Names, messages, payments and records checked against sources): Never for recall. AA-Omniscience -51. It did answer UNKNOWN to 8/8 made-up facts when offered that option.
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): Not yet evaluated.
- **Agentic coding** (Multi-file changes, debugging and repository work): Gemma: Terminal-Bench 2.0, our run, 4-bit, thinking off: 17% (15 of 89). Older test, not on this chart.
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): Not yet evaluated.
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): Not suitable. HLE 8.7% (Google card), money math 4/6 in-house.
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): Not suitable (historical v4.3.2 index 17).

## Best value across all vendors
- **Mechanical text work**: Use the maintained local options for permitted data. Cloud supplied-input transforms: GPT-6 Luna low ($0.01, index 10), with strict checks. Tool loops use the relay row.. Not worth it: Do not infer subscription usage or real-workload success from API benchmark cost. Use the facts row when names, dates or money must be correct..
- **Scripted relays and tool workflows**: GPT-6.2 Sol medium ($0.4061, 70.28% AutomationBench). Work/Codex/API availability, with paid plan and account access checked before use.. Not worth it: Do not infer subscription usage or real-workload success from API benchmark cost. Use the facts row when names, dates or money must be correct..
- **Documents from supplied facts**: GPT-6 Luna max ($0.07, 1445  Elo); task-specific benchmark value, not a universal best model.. Not worth it: Do not infer subscription usage or real-workload success from API benchmark cost. Use the facts row when names, dates or money must be correct..
- **People, messages, money, records**: GPT-6.1 Sol low ($0.16, 38); task-specific benchmark value, not a universal best model.. Not worth it: Do not infer subscription usage or real-workload success from API benchmark cost. Use the facts row when names, dates or money must be correct..
- **Computer use and browser work**: Haiku 5.5 xhigh (vendor-reported OSWorld 67.5%, approximately $0.30 per attempt). Only Anthropic and Luna appear in the historical vendor chart. Not worth it: Vendor attempt costs are not AA Intelligence Index task costs. Haiku max (72.4%) is 4.9 points better for 2.07x cost, below the upgrade threshold. Sonnet xhigh (81%, $2.30) is also below threshold directly from Haiku xhigh. Verify sensitive form entries. Other vendors remain unevaluated.
- **Agentic coding**: GPT-6.2 Sol high ($0.5636, 58.08% Terminal-Bench 4.1). Verify Work, Codex, or API access.. Not worth it: Do not infer subscription usage or real-workload success from API benchmark cost. Use the facts row when names, dates or money must be correct..
- **Small, clear coding fixes**: GPT-6.2 Sol medium ($0.4061, 53.54% Terminal-Bench 4.1). Use a narrow spec, a clear reproducer, and deterministic acceptance checks.. Not worth it: Do not infer subscription usage or real-workload success from API benchmark cost. Use the facts row when names, dates or money must be correct..
- **Research and reasoning**: GPT-6.1 Sol low ($0.13, 47%); task-specific benchmark value, not a universal best model.. Not worth it: Do not infer subscription usage or real-workload success from API benchmark cost. Use the facts row when names, dates or money must be correct..
- **General agentic judgment**: GPT-6.2 Sol medium ($0.4061, index 52.43). Verify Work, Codex, or API access.. Not worth it: Do not infer subscription usage or real-workload success from API benchmark cost. Use the facts row when names, dates or money must be correct. GPT-6.2 Astra is reviewed as a premium escalation after failures. High adds 7.41 index points over Sol medium for 5.11x API task cost, about 3.15 points per doubling, below the guide. Max adds only 0.58 points above Astra xhigh for 1.59x cost. New models have no matched legacy GDPval or no-tools HLE evidence..

## Latest news
Dated news is a snapshot. Ignore an item after its expiry; offers do not establish subscription savings.
- 2026-10-26 **GPT-6.1 Terra: measured tool-workflow value**: AA v5.0.1 Medium: index 38, AutomationBench 58%, $0.17 per task. Sol Medium: 46, 63%, $0.36. Terra is documented for Work, Codex and API. Higher independent Terra effort results remain pending. Expires 2026-11-25T00:00:00Z. Checked 2026-10-27. Source: https://openai.com/index/introducing-gpt-6-1-terra/ Independent evidence: https://artificialanalysis.ai/models/releases/gpt-6-1-terra
- 2026-10-27 **Recurring API credits for eligible Max/Team plans**: Max5x $100/month; Max20x $200; Team $20/Standard or $100/Premium seat, pooled up to$500. Seven-day eligibility and one linked Console organization required. Credits expire each billing cycle, with no rollover. API billing benefit, not a token-price or subscription-limit change. Expires 2026-11-26T00:00:00Z. Checked 2026-10-27. Source: https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-and-team-plans
- 2026-10-15 **Argon introductory API pricing**: $2 input / $10 output per million tokens through November 30, then $4 / $20. API offer only; subscription allowances are separate. Expires 2026-12-01T00:00:00Z. Checked 2026-10-27. Source: https://ai.google.dev/gemini-api/docs/pricing?hl=en

## Promotional pricing and expiry
Expired offer notices disappear within seven days on live pages; new guidance omits expired recommendations immediately. Historical pricing rules remain only for cost calculations. Prices are date-dependent. Read the promotion end time before using a copied price. The live maps recheck the clock on load, once daily, and when a tab becomes visible. Static guidance is a dated snapshot; after a boundary, use the standard estimates below until the maintainer reviews recommendations. No subscription allowance or account-specific credits are assumed.
- **Gemini 3.8 Flash**: 50% introductory API pricing through 2026-12-31; expires 2027-01-01T00:00:00Z. Scope: Google AI Studio / Gemini Developer API paid Standard tier; not a subscription-plan discount. Checked 2026-11-14.
  USD per million input/output/cached-input tokens: 0.75 / 3.75 / 0.075; standard from 2027-01-01: 1.5 / 7.5 / 0.15.
  Conservative UTC cutoff: vendor lists dates but does not specify a timezone. Use January 1 at 00:00 UTC as a conservative display cutoff; billing follows vendor terms. AA v5.0.2 reported Gemini 3.8 Flash Medium at $2.61 and High at $3.02 per task using introductory rates. Post-expiry estimates are $5.21 and $6.04 per task using unchanged tokens. Input, output, and cached input all scale by 2x. Source: https://ai.google.dev/gemini-api/docs/pricing
  medium: reported cost $2.61/task at 50% of standard token rates; introductory estimate $2.61/task; standard estimate $5.21/task. Apply the token-rate ratio once.
  high: reported cost $3.02/task at 50% of standard token rates; introductory estimate $3.02/task; standard estimate $6.04/task. Apply the token-rate ratio once.
- **Gemini 4 Argon**: 50% introductory API pricing through 2026-11-30; expires 2026-12-01T00:00:00Z. Scope: Gemini Developer API paid Standard tier. No free tier. Subscription eligibility and Antigravity allowances are separate.. Checked 2026-11-14.
  USD per million input/output/cached-input tokens: 2 / 10 / 0.1; standard from 2026-12-01: 4 / 20 / 0.2.
  Conservative UTC display cutoff because the vendor states December 1 without a timezone; vendor billing terms remain authoritative. Exact offer start timestamp is not specified. AA v5.0.2 reported Gemini 4 Argon High at $7.06 and Medium at $8.63 per task at standard rates. The uniform 50% introductory rates give unchanged-token estimates of $3.53 and $4.31. At expiry the unchanged-token estimates return to $7.06 and $8.63. Source: https://ai.google.dev/gemini-api/docs/pricing?hl=en
  high: reported cost $7.06/task at 100% of standard token rates; introductory estimate $3.53/task; standard estimate $7.06/task. Apply the token-rate ratio once.
  medium: reported cost $8.63/task at 100% of standard token rates; introductory estimate $4.31/task; standard estimate $8.63/task. Apply the token-rate ratio once.

## Subscription usage offers (not API discounts)*
Goal: maximize useful completed work within the applicable usage limit. API cost per benchmark task is not a measurement of subscription allowance. A 50% allowance increase corresponds to about 33% lower effective cost per equal unit; 50% less counted usage can double eligible capacity. Weekly caps, eligibility and task quality still constrain value.

## Recurring API credit benefits
Billing credits do not change benchmark costs, token prices or subscription usage limits. No account eligibility is assumed.
- Monthly Claude Platform API credits: Max 5x: $100, Max 20x: $200, Team Standard seat: $20, Team Premium seat: $100 monthly; Team pool cap $500. Eligible Max/Team plan active for seven days; subscriber or Team Owner links one Console organization. Free/Pro/Enterprise excluded. Unused credits expire each billing cycle; no rollover. Recurring benefit has no published global end date. Claude Platform API billing credits. They do not lower token rates or change ChatGPT/Claude subscription allowances, chart costs, or interactive Claude Code/Cowork limits. Checked 2026-10-27. Source: https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-and-team-plans

## Sources
- https://artificialanalysis.ai/models/claude-fable-5-1
- https://artificialanalysis.ai/models/claude-haiku-5-5
- https://artificialanalysis.ai/models/claude-opus-5-5
- https://artificialanalysis.ai/models/claude-sonnet-5-5
- https://artificialanalysis.ai/models/gpt-6-astra
- https://artificialanalysis.ai/models/gpt-6-luna
- https://artificialanalysis.ai/models/gpt-6-1-sol
- https://artificialanalysis.ai/models/comparisons/gemini-3-8-flash-low-vs-gemini-3-8-flash-medium
- https://artificialanalysis.ai/models/gemini-3-8-flash
- https://artificialanalysis.ai/models/comparisons/grok-4-6-low-vs-grok-4-6-xhigh
- https://artificialanalysis.ai/models/comparisons/grok-4-6-medium-vs-grok-4-6-xhigh
- https://artificialanalysis.ai/models/comparisons/grok-4-7-vs-grok-4-6
- https://artificialanalysis.ai/models/grok-4-6
- https://artificialanalysis.ai/models/grok-4-7
- https://artificialanalysis.ai/models/comparisons/gemma-4-26b-a4b-vs-gemini-3-8-flash-low
- https://artificialanalysis.ai/models/qwen3-14b-instruct
- https://artificialanalysis.ai/models/gemini-4-argon
- https://artificialanalysis.ai/models/gpt-6-1-terra
- https://artificialanalysis.ai/models/claude-fable-5-2
- https://artificialanalysis.ai/models/gemini-4-hydrogen
- https://artificialanalysis.ai/models/gemini-4-neon
- https://artificialanalysis.ai/models/gpt-6-2-sol
- https://artificialanalysis.ai/models/gpt-6-2-astra

## Review status
Seventeen direct Artificial Analysis releases provide 73 comparable v5.0.2 points, including two non-reasoning settings. Four cloud settings and both local rows keep their historical results and checked dates. GDPval, SciCode and no-tools HLE retain their historical costs.
Pending source refresh: Google|Gemini 3.8 Flash|low, xAI|Grok 4.6|low, xAI|Grok 4.6|medium, xAI|Grok 4.6|high, Local|Gemma 4 26B-A4B|reasoning, Local|Qwen3 14B|none
