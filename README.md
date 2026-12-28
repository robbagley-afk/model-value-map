# AI Model Value Map

Score against cost per task for Anthropic, OpenAI, Google, and a local Gemma model at every effort level, with the cheapest good choice for each kind of work.

- Live page: https://robbagley-afk.github.io/model-value-map/
- Text version for AI tools: [docs/guidance.md](docs/guidance.md) and [docs/guidance.json](docs/guidance.json)
- Reviewed weekly and when benchmark methodologies materially change; see the maintainer process below.

## Use it in Claude Code or Codex

Add this line to your instructions file (`~/.claude/CLAUDE.md` for Claude Code, `~/.codex/AGENTS.md` for Codex):

> Before you recommend a model or effort level, read https://robbagley-afk.github.io/model-value-map/guidance.md and use the section for the platform you are running on (Claude, Codex, Antigravity, or Local). Recommend the cheapest model and effort it lists for the task, and say which entry you used.

To keep your copy current, create a scheduled task that runs every two weeks with the prompt in [share.json](share.json) (`task_prompt`), or copy it from the "Use this guide in Claude Code or Codex" section of the live page.

## Data

- `model_data.json`: every model and effort point with its source URL. Independent scores come from Artificial Analysis. Vendor chart points are read from launch-page images and are approximate.
- `sweetspots.json`: the pick for each kind of work, best value from any vendor first, then each vendor.
- `frontier.py`: prints the cost frontier for each benchmark. Run `python3 frontier.py model_data.json`.
- `gemma_eval/run_eval.py`: a 44-item test of a local Gemma model on LM Studio. Set `LMSTUDIO_URL` and run it. It never loads or swaps models.

Rule: start at the lowest-cost suitable setting passing task checks; compare on the same test, version, unit and cost basis. No price frontier is inferred from missing benchmark-specific costs.

Scores change often. Check the date at the top of guidance.md before relying on a number.

## Maintainer review (weekly and after benchmark releases)

The chart and task guidance must be reviewed **together**, not just the model scores. A scheduled validation job checks generated output, coverage and whether the review date is due; the weekly independent source review compares the live [Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) and evaluation pages before making changes. Neither routine fabricates missing values or silently updates the review date.

1. Confirm the current Intelligence Index version, component names, test versions, scoring units and replacement/retirement notices. Check each source URL, not just the overall index. If the suite changes, update the catalog, current row version/data and benchmark registry as one reviewed migration; preserve prior-version fields and explicitly withheld rows.
2. Audit chart coverage: each current component needs source-matched rows, model, effort, score, date and distinct unit. Compare coverage against the previously verified baseline in `benchmark_catalog.json`; investigate regressions rather than reducing the baseline without explanation. Archive replaced metrics instead of deleting the data or letting them drive task guidance.
3. Use exact evaluation-specific costs only if matched to that row, version, and metric. Store a quote as `evaluation_costs.<metric> = {version, usd_per_task, source, checked}` on that exact row. Missing pairs remain score-only. Explicit composite Index cost proxies never count as evaluation cost. Overall HLE-Diamond is never the reasoning-only subset; AA-Briefcase is Elo, not percent.
4. Review the model/effort picks in `sweetspots.json` and recompute the guidance if they reference replaced metrics. Keep public benchmark results, vendor snapshots and dated sanitized in-house tests separate. Check local models on the same harness, hardware, runtime and prompt when comparing.
5. Only after review, update the real review date and record the evidence in `model_data.json` and `benchmark_catalog.json`. Numerical row dates still represent when the values were verified.
6. Run `python3 refresh_public.py` to synchronize embedded chart data and recommendations, public Markdown/HTML/JSON guides, revision hashes, prompts and Edu view. Run `python3 -m unittest discover -s tests -v` and `python3 refresh_public.py --check`. Verify the rendered page (current charts, archive, score-only missing-price and missing-partition behavior, existing controls, guidance revision) before committing and pushing. Verify GitHub Pages serves the new version afterward.
7. If an authoritative source is unavailable, no current comparable result exists, or a validation check fails, leave affected values historical/unmeasured and report the blocker. Do not publish unverifiable results. A fresh review that finds no material change need not regenerate unrelated files.

`python3 refresh_public.py --check --freshness` additionally fails when the catalog review is seven days old. The review status is also visible on the public map. The repository validation is separate from consumer agents' guide-revision refreshes.
