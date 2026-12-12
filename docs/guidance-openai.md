# Model and Effort Guidance for ChatGPT and Codex
Updated: 2026-12-12. Source: https://robbagley-afk.github.io/model-value-map/guidance-openai.md
Revision: 0ac22c263d5226bff708ed79d3e0d94e62b31535e82aa3d4970e96fac3a15c9f

## How to use
Use for ChatGPT, ChatGPT Edu and Codex. Recommend the listed pick first. Move to the upgrade only when the pick fails a check. Refresh installed instructions when Revision changes, even on the same date.

## Rule
Start with the lowest-cost available setting that reliably passes the task checks. Compare eligible settings on the same task benchmark and version. As a guide, an upgrade should add about 5 points per doubling of benchmark cost, or about 75 Elo on GDPval. On a close call, favor the cheaper, faster setting when both meet the task requirements. Escalate when failures or rework justify it.
Filter to settings available on your plan and able to use the required tools. Set the minimum quality and reliability for the task, then compare score, cost and comparable time. Drop settings another eligible option matches or beats on every measured dimension and improves on at least one. Measure first-pass completion and time including retries on recurring work. API benchmark costs and times describe the test workload. Subscription usage and workflow duration need their own evidence.
Underlying benchmark methodology: https://artificialanalysis.ai/methodology.

## Overall general purpose recommendation
GPT-6.2 Sol at medium effort. AA v5.0.2 Sol Medium scores 52.43 at $0.4061 per API task, with 70.28% on AutomationBench. Astra Medium scores 57.24 at $1.0136, about 3.65 Index points per cost doubling. Sol High remains the closer premium, with 2.41 extra Index points at 1.39 times the API cost. Check plan and task-specific access.

## When to use GPT-6.1 Terra
Every number below is already sourced in this guide's task rows and news. API task costs do not measure subscription usage. Terra is available in Work, Codex and the API only, not in ChatGPT Chat.
- **Scripted relays and ordinary branching tool workflows**: start with Terra low ($0.07, AutomationBench 56.2%). Terra medium scores 58% at $0.17 and adds 1.6 points for 2.43x the cost, which does not clear the upgrade rule. Use a higher effort only after a failed task check.
- **General-purpose default**: Terra medium (AutomationBench 58% at $0.17). Sol medium adds 5 points at $0.36 (2.1x the cost), or 4.6 points per cost doubling, below the 5-point threshold.
- **General agentic judgment on a budget**: Terra high ($0.26, index 42.4) is the cheaper choice next to Sol xhigh ($0.76, index 52).
- **Do not pick Terra for facts, names, messages, money or records**: use Sol low ($0.16, AA-Omniscience 38) and verify consequential claims.
- **Do not pick Terra for coding**: use Sol xhigh ($0.76, 54%).
Source: https://artificialanalysis.ai/models/comparisons/gpt-6-1-terra-medium-vs-gpt-6-1-sol-medium

## Codex (OpenAI) - for Codex and ChatGPT
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): GPT-6 Luna low ($0.01, 10) Narrow supplied-input transformations only, with schema/content checks; tool workflows use the relay row.. Benchmark: Artificial Analysis Intelligence Index 5.0.2 [benchmark]. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): GPT-6.2 Sol medium ($0.4061, 70.28% AutomationBench). Work/Codex/API availability, with paid plan and account access checked before use.. Benchmark: AutomationBench-AA (no version reported) [AA v5.0.2 suite]. Upgrade: Upgrade only after a failed workload check. API task cost does not measure subscription usage..
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): GPT-6 Luna high ($0.03, 1352 Elo). Benchmark: GDPval-AA 2.1 [legacy AA v4.3.2]. Upgrade: Luna max gives 1445 Elo at $0.07, about 76 Elo per cost doubling on the historical GDPval workload. Use max after a failed document check or when quality warrants the close-call premium..
- **People, messages, money, records** (Names, messages, payments and records checked against sources): GPT-6.1 Sol low ($0.16, 38). Benchmark: AA-Omniscience 1.1 [benchmark]. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): GPT-6.1 Terra low ($0.07, 56.25% AutomationBench) in Work/Codex/API, or GPT-6.2 Sol low ($0.18, 63.23% AutomationBench) where Terra is unavailable. OSWorld is unmeasured for Terra and Sol, and both beat historical GPT-6 Luna max ($0.15 AA / $0.22 OSWorld 49%) on AA v5.0.2.. Benchmark: AutomationBench-AA (no version reported) [proxy for browser use]. Upgrade: GPT-6.2 Sol medium ($0.41, 70.28% AutomationBench) or GPT-6.1 Sol low ($0.16, +38 Omniscience) for consequential live edits. No claim of must-succeed browser reliability..
- **Agentic coding** (Multi-file changes, debugging and repository work): GPT-6.2 Sol high ($0.5636, 58.08% Terminal-Bench 4.1). Verify Work, Codex, or API access.. Benchmark: Terminal-Bench 4.1 [benchmark]. Upgrade: After a failed coding check or for a verified higher quality floor, consider GPT-6.3 Astra xhigh (66.67% Terminal-Bench 4.1 at $2.74 per AA API task). Sol high scores 58.08% at $0.56. The premium buys about 3.77 points per cost doubling. Use a representative workload check before escalating..
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): GPT-6.2 Sol medium ($0.4061, 53.54% Terminal-Bench 4.1). Use a narrow spec, a clear reproducer, and deterministic acceptance checks.. Benchmark: Terminal-Bench 4.1 [benchmark]. Upgrade: Use GPT-6.2 Sol high if the reproducer or acceptance checks fail, or the fix expands to several components..
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): GPT-6.1 Sol low ($0.13, 47%). Benchmark: Humanity's Last Exam (no tools) (no version reported) [legacy AA v4.3.2]. Upgrade: Use a higher effort only after a failed task check; no universal retry or subscription saving is established..
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): GPT-6.2 Sol medium ($0.4061, index 52.43). Verify Work, Codex, or API access.. Benchmark: Artificial Analysis Intelligence Index 5.0.2 [benchmark]. Upgrade: Use GPT-6.2 Sol high when medium fails a task check or the cost of rework justifies the premium..

## Team LM Studio server (default loaded model)
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): Gemma 4 26B-A4B ($0) for long context, vision, and reformatting. Qwen3-14B 6-bit ($0) on client laptops for strict JSON extraction and triage. Benchmark: Local supplied-input tests (no version reported) [local evidence].
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): Light use only. Tool calls 3/4 in-house, AutomationBench 2% (AA estimate). Validate every call. Benchmark: AutomationBench-AA (no version reported) [historical AA estimate and local tool-call test].
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): Reformatting only. GDPval 566 (AA estimate). Benchmark: GDPval-AA 2.1 [legacy AA v4.3.2].
- **People, messages, money, records** (Names, messages, payments and records checked against sources): Never for recall. AA-Omniscience -51. It did answer UNKNOWN to 8/8 made-up facts when offered that option. Benchmark: AA-Omniscience 1.1 [benchmark].
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): Not yet evaluated. Benchmark: OSWorld 2.1 [unmeasured].
- **Agentic coding** (Multi-file changes, debugging and repository work): Gemma: Terminal-Bench 2.0, our run, 4-bit, thinking off: 17% (15 of 89). Older test, not on this chart. Benchmark: Terminal-Bench 2.0 [local run].
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): Not yet evaluated. Benchmark: Terminal-Bench 4.1 [unmeasured].
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): Not suitable. HLE 8.7% (Google card), money math 4/6 in-house. Benchmark: Humanity's Last Exam (no version reported) [vendor-reported and local arithmetic test].
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): Not suitable (historical v4.3.2 index 17). Benchmark: Artificial Analysis Intelligence Index 4.3.2 [legacy].

## Sources
- https://artificialanalysis.ai/models/gpt-6-astra
- https://artificialanalysis.ai/models/gpt-6-luna
- https://artificialanalysis.ai/models/gpt-6-1-sol
- https://artificialanalysis.ai/models/gemma-4-26b-a4b
- https://artificialanalysis.ai/models/gemma-4-12b
- https://artificialanalysis.ai/models/qwen4-35b-a3b
- https://artificialanalysis.ai/models/qwen3-14b-instruct
- https://artificialanalysis.ai/models/gpt-6-1-terra
- https://artificialanalysis.ai/models/gpt-6-2-sol
- https://artificialanalysis.ai/models/gpt-6-2-astra
- https://artificialanalysis.ai/models/gpt-6-3-astra
