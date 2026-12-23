<!-- README 改版草稿（產品化版），等 Location 確認後才推 GitHub -->

# Agent Dispatch Verify

> **Replies are not evidence. Files are.**
> File-based acceptance and delivery-rate measurement for multi-agent systems.

Your agents say "done". Did they actually deliver?

In our real five-agent team, a measured round of real tasks came back:
**3/5 files with the correct name, only 2/5 with qualified content** —
one agent claimed DONE and wrote nothing, one delivered the wrong
filename with fabricated content. Reply-based reporting would have
called that round a success. File-based acceptance caught every failure.

Agent Dispatch Verify is a zero-dependency Python tool that verifies
what dispatched agents actually delivered: the expected file exists,
is non-empty, and passes content checks. Everything else is classified,
counted, and reported.

## 30-second start

```bash
pip install agent-dispatch-verify   # after PyPI release
# or today: pip install agent_dispatch_verify-0.1.0-py3-none-any.whl

agent-dispatch-verify verify examples/tasks.json \
    --root examples/output --report report.md --json report.json
```

```text
Delivery rate: 2/5 (40.0%)
  pc-ops    delivered          pc-ops.md
  research  delivered          research.md
  local     false_completion   local.md (claimed done, no file)
  vision    content_mismatch   vision.md (wrong filename / fabricated)
  checker   content_mismatch   checker.md (misjudged a pass)
```

## Why file-based acceptance

Multi-agent demos report what agents *said*. In practice agents:

- claim completion without writing any file (**false completion**),
- emit tool calls as plain text instead of calling the tool,
- deliver outdated or fabricated content that still "looks done",
- fail silently on quota, permissions, or window-focus interference.

This tool makes those failures measurable instead of anecdotal —
per round, per agent, with a failure taxonomy.

## Measured, not marketed

From the team this tool was extracted from (cloud manager + five local
specialists, each on a dedicated provider):

| Round | Result |
| --- | --- |
| Early dispatch rounds | 2/5 delivered |
| After tool-call protocol repair | 5/5 single-step, 5/5 multi-step |
| First real-task round | 3/5 correct filename, **2/5 content-qualified** |

Training rounds passing does not mean real tasks pass. That gap is
exactly what this tool exists to measure. Full story:
[docs/case-study.md](docs/case-study.md).

## Features

- **Task specs in JSON**: agent, prompt, expected output, content checks.
- **Acceptance checks**: existence, minimum size, required substrings,
  optional SHA-256.
- **Failure taxonomy**: `delivered`, `false_completion`,
  `missing_output`, `empty_output`, `content_mismatch`, `timeout`,
  `quota`, `permission`, `foreground`, `script_error`, `unknown`.
- **Delivery rate** per round and per agent, with elapsed time.
- **Markdown + JSON reports** for research notes and CI.
- **Zero dependencies**, Python 3.10+ standard library only.
- **No secrets by design**: specs name agents; keys never enter files.

## Method

1. **Dispatch** — one spec per agent, explicit output path and checks.
2. **Execute** — agents run however they run; this tool calls no models.
3. **Verify** — files are read by the checker, never self-graded.
4. **Classify** — every failure gets a label before anyone fixes anything.
5. **Report** — delivery rate and failure classes, verified vs unverified.

## Roadmap

- [x] File-based acceptance, taxonomy, delivery-rate reports
- [ ] `must_not_contain` / regex / JSON-schema content checks
- [ ] Round-over-round comparison and regression alerts
- [ ] Multi-step task verification (write A → read A → write B)
- [ ] CI gate (`--fail-under`) and watch mode
- [ ] Adapters: OpenClaw, subprocess agents, HTTP agents

## Safety gates

A dispatch slip never approves a high-risk action. Deleting files,
payments, external sends, and public uploads always require the human
owner's explicit confirmation, regardless of what an agent reports.

## License

MIT.
