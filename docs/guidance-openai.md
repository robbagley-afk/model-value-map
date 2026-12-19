# Model and Effort Guidance for ChatGPT and Codex
Updated: 2026-12-19. Source: https://robbagley-afk.github.io/model-value-map/guidance-openai.md
Revision: 249774c3348e845decf69b3d3e6156bf70307e0457ce01a125938e29fb14ca68

## How to use
Use for ChatGPT, ChatGPT Edu and Codex. Recommend the listed pick first. Move to the upgrade only when the pick fails a check. Refresh installed instructions when Revision changes, even on the same date.

## Rule
Start with the lowest-cost available setting that reliably passes the task checks. Compare eligible settings on the same task benchmark and version. As a guide, an upgrade should add about 5 points per doubling of benchmark cost, or about 75 Elo on GDPval. On a close call, favor the cheaper, faster setting when both meet the task requirements. Escalate when failures or rework justify it.
Filter to settings available on your plan and able to use the required tools. Set the minimum quality and reliability for the task, then compare score, cost and comparable time. Drop settings another eligible option matches or beats on every measured dimension and improves on at least one. Measure first-pass completion and time including retries on recurring work. API benchmark costs and times describe the test workload. Subscription usage and workflow duration need their own evidence.
Underlying benchmark methodology: https://artificialanalysis.ai/methodology.

## Overall general purpose recommendation
GPT-6.2 Sol at high effort. AA v5.1 Sol High scores 51.06 at $0.6483 per API Index task and 67.41% on AutomationBench-AA 1.5. Sol Medium scores 47.89 at $0.4736 (6.99 Index points per doubling), so high clears the upgrade guide. Sol xhigh adds 0.73 points at 1.13× cost (4.17 points per doubling). Astra High scores 57.64 at $2.3916, gaining 6.58 points for 3.69× cost (3.50 points per doubling). Medium remains suitable for bounded work that passes checks; verify task quality and plan access.

## When to use GPT-6.1 Terra
Terra is available in Work, Codex and the API. Verify account access. API task costs are separate from subscription quotas.
- **Checked browser workflows**: Terra low ($0.0783, 52.90% AutomationBench-AA 1.5). For consequential multi-step tool work use Sol medium ($0.4736, 64.73%).
- **General agentic judgment**: GPT-6.2 Sol high is the maintained general-purpose pick. Terra is a lower-cost option for bounded checks; compare the current task rows.
- **Facts and coding**: use the dedicated task recommendations and verify claims or code against the source.
Source: https://artificialanalysis.ai/models/gpt-6-1-terra

## Codex (OpenAI) - for Codex and ChatGPT
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): GPT-6 Luna low ($0.0048, index 8.92) for narrow supplied-input transformations with schema and content checks. Use the relay row for tool workflows.. Benchmark: Artificial Analysis Intelligence Index 5.1 [benchmark]. Upgrade: Use GPT-6.1 Terra low after a failed transformation check or when more independent reasoning is required. Use the relay settings for branching tool work..
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): GPT-6.2 Sol xhigh ($0.7326, 68.58% AutomationBench-AA 1.5). Verify Work/Codex/API account access.. Benchmark: AutomationBench-AA 1.5 [AA v5.1 suite]. Upgrade: GPT-6.1 Terra low ($0.0783, 52.90%) for deterministic scripts with reliable checks, GPT-6.2 Sol high or medium for bounded work that passes checks. For a verified higher reliability floor, GPT-6.3 Astra high reaches 77.68% at $2.39..
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): GPT-6 Luna high ($0.03, 1352 Elo on historical GDPval v4.3.2).. Benchmark: GDPval-AA 2.1 [legacy AA v4.3.2]. Upgrade: Luna max gives 1445 Elo at $0.07, about 76 Elo per doubling on the historical GDPval workload. Escalate after failed review or when quality warrants the close-call premium..
- **People, messages, money, records** (Names, messages, payments and records checked against sources): GPT-6.3 Astra low ($0.4077, +37.50 Omniscience v1.1). Cross-check names, amounts and records against primary sources.. Benchmark: AA-Omniscience 1.1 [benchmark]. Upgrade: Use GPT-6.3 Astra medium ($1.2046, +40.63) for a second pass only when a consequential source check fails or a verified quality requirement warrants the premium..
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): GPT-6.1 Terra low ($0.0783, 52.90% AutomationBench-AA 1.5) for simpler checked browser workflows in Work/Codex/API. GPT-6.2 Sol medium ($0.4736, 64.73%) for consequential multi-step tool work.. Benchmark: AutomationBench-AA 1.5 [proxy for browser use]. Upgrade: GPT-6.2 Sol xhigh or GPT-6.3 Astra low after failed tool checks. The independent AA tool workflow score differs from vendor-reported OSWorld and does not establish browser first-pass completion..
- **Agentic coding** (Multi-file changes, debugging and repository work): GPT-6.2 Sol high ($0.6483, 58.08% Terminal-Bench 4.1). Verify Work, Codex or API access.. Benchmark: Terminal-Bench 4.1 [benchmark]. Upgrade: After a failed coding check or verified higher floor, GPT-6.3 Astra xhigh reaches 66.67% at $3.37 (3.62 points per cost doubling over Sol high). Sol max and Astra medium are intermediate options, each with a lower gain per cost doubling from Sol high..
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): GPT-6.2 Sol medium ($0.4736, 53.54% Terminal-Bench 4.1). Use a narrow spec, clear reproducer and deterministic acceptance checks.. Benchmark: Terminal-Bench 4.1 [benchmark]. Upgrade: Use GPT-6.2 Sol high if acceptance checks fail or the fix expands. Sol max and Astra medium/high/xhigh are available after specific higher-quality checks fail..
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): GPT-6.1 Sol low ($0.13, 47% on historical HLE v4.3.2). Current comparable v5.1 evidence is unavailable for this model, so retain the historical label and date.. Benchmark: Humanity's Last Exam (no tools) (no version reported) [legacy AA v4.3.2]. Upgrade: Use a higher effort only after a failed task check. For live model comparisons use the current general agentic judgment settings..
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): GPT-6.2 Sol high ($0.6483, index 51.06). Verify Work/Codex/API access.. Benchmark: Artificial Analysis Intelligence Index 5.1 [benchmark]. Upgrade: Sol medium ($0.4736, 47.89) for bounded work that passes checks. Escalate to Sol xhigh or max, or GPT-6.3 Astra high, after failed checks or when verified quality floors warrant that premium..
- **AI team coordinator** (Prioritize inbox work, delegate to eligible workers, reconcile handoffs, verify evidence and completion, manage exceptions; scripts handle routine relays.): GPT-6.2 Sol medium ($0.4736 per AA Index task) as a bounded starting coordinator setting. Earlier local GPT-6.1 Sol v4b status/inbox Low mean 18.75/20 vs Medium 19.5/20 (2 each). Newer model unqualified on that exact local suite.. Benchmark: AA-Omniscience 1.1 [benchmark]. Upgrade: Sol high for complex lead judgment or when Medium fails evidence, routing, or recovery checks. Fact reliability and reasoning are useful lead checks, but neither was a consistently validated public proxy across the local groups. AutomationBench did not rank either group well. Use AutomationBench for tool-heavy relay work. GPT-6.3 Astra medium achieved 40/40 once on a solo four-job run; Low was void before submission. That is not evidence of a native team advantage or an effort upgrade. Budget tiers from public charts are candidates only; Terra low and medium failed the matched local v4 checks. Verify a new setting before treating it as eligible..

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
- **AI team coordinator** (Prioritize inbox work, delegate to eligible workers, reconcile handoffs, verify evidence and completion, manage exceptions; scripts handle routine relays.): Not yet evaluated. Benchmark: AA-Omniscience 1.1 [unmeasured]. Upgrade: No proven eligible standalone local coordinator setting; use a verified authorized platform and local representative checks..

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
