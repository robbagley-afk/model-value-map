# Model and Effort Guidance for ChatGPT and Codex
Updated: 2026-12-28. Source: https://robbagley-afk.github.io/model-value-map/guidance-openai.md
Revision: 0efcd441cbccf3f34607cb7d82025a6a6db745df38769311437906b05d822c00

## How to use
Use for ChatGPT, ChatGPT Edu and Codex. Recommend the listed pick first. Move to the upgrade only when the pick fails a check. Refresh installed instructions when Revision changes, even on the same date.

## Rule
Start with the lowest-cost eligible setting that reliably passes task checks. Compare scores on the same benchmark, version and unit. Use measured evaluation cost per task for cost comparisons; explicitly identified composite Intelligence Index values are a general budget proxy only. Where only component scores exist, use them as quality evidence, not a benchmark-specific price ranking. Escalate after a failed check or a verified quality need.
Filter to settings available on your plan and able to use the required tools. Set the minimum quality and reliability for the task, then compare score, cost and comparable time. Drop settings another eligible option matches or beats on every measured dimension and improves on at least one. Measure first-pass completion and time including retries on recurring work. API benchmark costs and times describe the test workload. Subscription usage and workflow duration need their own evidence.
Underlying benchmark methodology: https://artificialanalysis.ai/methodology.

## Overall general purpose recommendation
GPT-6.2 Sol at high effort. AA v5.1.1 Sol high scores 51.06 at $0.6483 per API Index task. Medium scores 47.89 at $0.4736, so high gains 6.99 points per doubling. Xhigh adds 0.73 points for 1.13× cost. Use Sol high for general work with Work or Codex tools. Verify access and task checks.

## When to use GPT-6.1 Terra
Terra is available in Work, Codex and the API. Verify account access. API task costs are separate from subscription quotas.
- **Checked browser workflows**: Terra low ($0.0783, 52.90% AutomationBench-AA 1.5). For consequential multi-step tool work use Sol medium ($0.4736, 64.73%).
- **General agentic judgment**: GPT-6.2 Sol high is the maintained general-purpose pick. Terra is a lower-cost option for bounded checks; compare the current task rows.
- **Facts and coding**: use the dedicated task recommendations and verify claims or code against the source.
Source: https://artificialanalysis.ai/models/gpt-6-1-terra

## Codex (OpenAI) - for Codex and ChatGPT
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): GPT-6 Luna low ($0.0048, index 8.92) for narrow supplied-input transformations with schema and content checks. Use the relay row for tool workflows. Benchmark: Artificial Analysis Intelligence Index 5.1.1 [benchmark]. Upgrade: Use GPT-6.1 Terra low after a failed transformation check or when more independent reasoning is required. Use the relay settings for branching tool work.
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): GPT-6.2 Sol xhigh ($0.7326, 68.58% AutomationBench-AA 1.5). Verify Work/Codex/API account access. Benchmark: AutomationBench-AA 1.5 [AA v5.1.1 suite; any AA dollar value is composite Index cost unless explicitly stated otherwise]. Upgrade: GPT-6.1 Terra low ($0.0783, 52.90%) for deterministic scripts with reliable checks, GPT-6.2 Sol high or medium for bounded work that passes checks. For a verified higher reliability floor, GPT-6.3 Astra high reaches 77.68% at $2.39.
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): GPT-6.2 Sol medium (1490.71 Elo; $0.4736 per composite AA Index task, not this evaluation's cost). Provisional quality-based starting point; verify task fit. Benchmark: AA-Briefcase v1.1 [score only; quoted Index cost is composite proxy; evaluation cost unverified]. Upgrade: Sol high reaches 1539.13 Elo; use after failed acceptance checks.
- **People, messages, money, records** (Names, messages, payments and records checked against sources): GPT-6.3 Astra low ($0.4077, +37.50 Omniscience v1.1). Cross-check names, amounts and records against primary sources. Benchmark: AA-Omniscience 1.1 [benchmark; any AA dollar value is composite Index cost unless explicitly stated otherwise]. Upgrade: Use GPT-6.3 Astra medium ($1.2046, +40.63) for a second pass only when a consequential source check fails or a verified quality requirement warrants the premium.
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): GPT-6.1 Terra low ($0.0783, 52.90% AutomationBench-AA 1.5) for simpler checked browser workflows in Work/Codex/API. GPT-6.2 Sol medium ($0.4736, 64.73%) for consequential multi-step tool work. Benchmark: AutomationBench-AA 1.5 [proxy for browser use; any AA dollar value is composite Index cost unless explicitly stated otherwise]. Upgrade: GPT-6.2 Sol xhigh or GPT-6.3 Astra low after failed tool checks. The independent AA tool workflow score differs from vendor-reported OSWorld and does not establish browser first-pass completion.
- **Agentic coding** (Multi-file changes, debugging and repository work): GPT-6.2 Sol high ($0.6483, 58.08% Terminal-Bench 4.1). Verify Work, Codex or API access. Benchmark: Terminal-Bench 4.1 [benchmark; any AA dollar value is composite Index cost unless explicitly stated otherwise]. Upgrade: After a failed coding check or a verified higher floor, GPT-6.3 Astra xhigh reaches 66.67% at $3.3755. Astra medium reaches 60.61% at $1.2046. Check the actual change before escalating.
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): GPT-6.2 Sol medium ($0.4736, 53.54% Terminal-Bench 4.1). Use a narrow spec, clear reproducer and deterministic acceptance checks. Benchmark: Terminal-Bench 4.1 [benchmark; any AA dollar value is composite Index cost unless explicitly stated otherwise]. Upgrade: Use GPT-6.2 Sol high if acceptance checks fail or the fix expands. Sol max and Astra medium/high/xhigh are available after specific higher-quality checks fail.
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): GPT-6.2 Sol medium (50.7% overall; $0.4736 per composite AA Index task, not this evaluation's cost). Provisional quality-based starting point; verify task fit. Benchmark: HLE-Diamond (overall) [score only; quoted Index cost is composite proxy; evaluation cost unverified]. Upgrade: Sol high reaches 58.3% overall; xhigh 61.8%. Escalate on failed problem checks.
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): GPT-6.2 Sol high ($0.6483, index 51.06). Verify Work/Codex/API access. Benchmark: Artificial Analysis Intelligence Index 5.1.1 [benchmark]. Upgrade: Sol medium ($0.4736, 47.89) for bounded work that passes checks. Escalate to Sol xhigh or max, or GPT-6.3 Astra high, after failed checks or when verified quality floors warrant that premium.
- **AI team coordinator** (Prioritize inbox work, delegate to eligible workers, reconcile handoffs, verify evidence and completion, manage exceptions; scripts handle routine relays.): GPT-6.2 Sol medium ($0.4736 per AA Index task). Two local status/inbox trials averaged 19.50/20. Check evidence, routing and recovery. Benchmark: AA-Omniscience 1.1 [benchmark; any AA dollar value is composite Index cost unless explicitly stated otherwise]. Upgrade: Use Sol high for complex lead judgment after a failed check. A four-job trial at high missed one job threshold, so verify the actual outputs. Use the relay row for tool-heavy execution. Sol 6.1 Low was the fastest setting in a newer 10-trial matched synthetic comparison; requalify before switching production workflows.

## Team LM Studio server (default loaded model)
- **Mechanical text work** (Fixed supplied-input classification, parsing and reformatting with code checks): Gemma 4 26B-A4B ($0) for long context, vision, and reformatting. Qwen3-14B 6-bit ($0) on client laptops for strict JSON extraction and triage. Benchmark: Local supplied-input tests [local evidence].
- **Scripted relays and tool workflows** (Branching connector runs, fixed-step handoffs and queue imports): Light use only. Tool calls 3/4 in-house, AutomationBench 2% (AA estimate). Validate every call. Benchmark: AutomationBench-AA [historical AA estimate and local tool-call test].
- **Documents from supplied facts** (Drafts, summaries, slides and reports from supplied facts): Reformatting supplied facts only. See the separate matched local suite; no current AA-Briefcase score for the local configuration. Benchmark: AA-Briefcase v1.1 [unmeasured local configuration].
- **People, messages, money, records** (Names, messages, payments and records checked against sources): Never for recall. AA-Omniscience -51. It did answer UNKNOWN to 8/8 made-up facts when offered that option. Benchmark: AA-Omniscience 1.1 [benchmark].
- **Computer use and browser work** (Clicking through web apps, forms and portals with checked entries): Not yet evaluated. Benchmark: OSWorld 2.1 [unmeasured].
- **Agentic coding** (Multi-file changes, debugging and repository work): Gemma: Terminal-Bench 2.0, our run, 4-bit, thinking off: 17% (15 of 89). Older test, not on this chart. Benchmark: Terminal-Bench 2.0 [local run].
- **Small, clear coding fixes** (Clear-repro fixes and work to a spec, verified with relevant tests): Not yet evaluated. Benchmark: Terminal-Bench 4.1 [unmeasured].
- **Research and reasoning** (Math and analysis with independently checked answers, no automatic factual claims): Unmeasured on HLE-Diamond for the exact local configuration. Use local arithmetic only with deterministic verification. Benchmark: HLE-Diamond (overall) [unmeasured local configuration].
- **General agentic judgment** (Branching tool-assisted requests; tool-free writing and facts use their specific rows): Not suitable (historical v4.3.2 index 17). Benchmark: Artificial Analysis Intelligence Index 4.3.2 [legacy].
- **AI team coordinator** (Prioritize inbox work, delegate to eligible workers, reconcile handoffs, verify evidence and completion, manage exceptions; scripts handle routine relays.): Not yet evaluated. Benchmark: AA-Omniscience 1.1 [unmeasured].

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
