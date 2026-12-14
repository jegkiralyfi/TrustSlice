# Qwen 3.5 / Uliya — research and design rationale
Date: 2026-12-05. Operator-only; do not put this file or prompt cards on NAS. Applies to frozen TrustSlice v0.3.4 source 4d9b3ea, release 172ae3f, original runbook Draft 2 6b7815a, historical record 02261d3. No new runtime tests performed.

## 1. Evidence boundaries
OBSERVED_NAS: actual first-session journal/recording notes. DOCUMENTED_UPSTREAM: Qwen or UGREEN public source, not verification on assigned device. REPORTED_OTHER_RUNTIME: issue reproduction outside Uliya, not proof of same cause. HYPOTHESIS: design candidate requiring controlled test. UNKNOWN: actual backend, runtime version, quantization, context cap, sampling, tool schema exposure, history handling and ability to select modes on next device.

Qwen3.5-35B-A3B is a sparse multimodal mixture-of-experts model, 35B total/3B activated, with hybrid attention architecture. Public native context 262,144 tokens is a model capability, not a NAS runtime promise. UGREEN publishes a GGUF repository for this model; exact assigned binary/quantization unconfirmed. Active parameter count is not equivalent to a dense 3B model, nor does it predict tool reliability. Model capability, quantization, context assembly, inference parser, Uliya orchestrator, expert-specific tools, native approvals, filesystem semantics and UI are separate layers.

## 2. Upstream prompt and runtime facts
- Qwen3.5 default thinking; unlike Qwen3, slash switches /think and /nothink not officially supported. Non-thinking is enabled through supported API/template configuration, not reliable user prompt. Qwen's published general thinking/non-thinking parameter sets differ; do not infer temperature or max tokens or apply those settings to the NAS through prompts. No runtime configuration change without supported UI and organizer authorization.
- Official chat template supplies native tool definitions and XML-like calls with required named parameters; actual template/history formatting is integration work. The upstream template retains current tool-chain reasoning while older user-turn history excludes it. Do not inject fake system tags, raw tool-call syntax or reasoning delimiters into Uliya chat. Inspect actual tool parameters and real tool result. Fixed short output fields/menus are prompt design, not enforced structured output.
- Upstream recommends standardized output format. For our case plain TXT, explicit exact file path, one bounded operation, a read-only preview and separate authorization are design choices supported by the historical run. Request concise final answers, not hidden chain of thought.
- Model card recommends sufficient context/output for complex reasoning. This does not imply reducing token limit arbitrarily; shortening the instructions and bounding a workflow are hypotheses. Full literal evidence must never be truncated for speed.
- Public Uliya user guide documents Smart Task Assistant, Tools/My Tools/Use, manual tool selection on dedicated assistant page, model selection (local/cloud/hybrid subject to setup), Ask each time vs Full access, execution trace and Stop Generating. Native scenario cards fill prompts; no evidence Skill-defined buttons/widget API. On test day verify actual controls; local only, online search off, Ask each time. Stop does not undo completed side effects. Ordinary Q&A or attached file is not proof of Skill execution.
- Competition rules specify supported UGOS CLI capabilities via registered expert agents; no unsupported shell/scripts/APIs. New testing window email does not grant permission to add a verifier or cloud integration.

## 3. Cross-runtime reports
llama.cpp #20164 reports repeated missing tool parameters with long-context/multiple optional fields for Qwen3.5-35B and another model. #20260 reports parsing failure during multi-turn agentic use of a Qwen3.5-35B GGUF. #21087 reports history/reasoning/tool turn handling issues. vLLM #39056 reports lost calls when tool markup occurs inside thinking content for Qwen3.5-35B-A3B-FP8. These are specific versions/configurations; reports may be fixed, not necessarily comparable to Uliya. They motivate observing actual parameters and trying bounded sessions, not claiming a shared root cause or installing patches.

## 4. Historical observation → change
| NAS evidence (02261d3) | Failure class | Candidate correction |
|---|---|---|
| NAS_TEST_RECORD §8 finding 8: ~1,300-character first prompts lost before send | UI_NOT_SENT | Keep ordinary turns <600 chars as a target; verify visible sent message; never truncate canonical payload. |
| D03-RB4: knowledge-agent writes its own context despite full delegation and completed receipt | ARGUMENT_WRONG_CONTENT / RECEIPT_MISMATCH | Inspect full pending content and raw actual saved file; short preview+explicit save, compare local approved text. |
| D03 5.3/5.4 and D04 7: native save-text succeeds with explicit payload and trace check | OBSERVED native route | Keep save-text as only native writer; don't substitute document writer. |
| D03 5.4: rendered Markdown false-positive mismatch | RECEIPT_MISMATCH diagnostic | Raw tool data and actual bytes, not rendered reply. |
| D04 2: shell hash fails; native Calculate file SHA256 works | PLAN_WRONG_AGENT/action | Use actual native action, no shell. |
| D04 6: labels, no canaries, split block | SEMANTIC_MISMATCH | Short separate source/preflight/proposal/review prompts; full literal blocks/recipient output. |
| D04 9: wrong expert first, generic confirmation | PLAN_WRONG_AGENT / GATE evidence incomplete | File Management expert, existing directory, verify cpmv/type/actual no-overwrite semantics. |
| D05-1/2: path mistaken as Skill; broad search 21 calls | PLAN_WRONG_AGENT / scope drift | Select installed Skill explicitly; ordinary TXT direct read; ASK CURRENT + named file only; broad search separate control. |
| D05c-2: Document Agent attachment works; general session ignores it | CAPABILITY_UNAVAILABLE | Organizer-approved file-loaded fallback, actual reference reads; never call this installed. |
| REHEARSAL 4: "Request it" searches; plain-text card then exact save works with document writer | PLAN_WRONG_AGENT | Concrete preview first, then explicit save; adapt prompt pattern to supported save-text, untested equivalence. |
| REHEARSAL 4: literal backslash-n in saved text | ARGUMENT_WRONG_CONTENT | Actual line breaks in payload, no added Markdown, raw compare. |
| REHEARSAL 5c: repeated missing content/current target after long session | ARGUMENT_MISSING / WRONG_TARGET | Decline, verify no write, fresh bounded retry with exact checkpoint. Hypothesis only. |
| REHEARSAL 5b: Grant verb triggers unexpected write; literal paragraph read works | GATE_ABSENT / planning | Start read-only request/profile/source check; only after evidence propose scoped grant. |
| D05d-8–10: batch-transfer without approval, misleading Move, filename directory, 257B size-only claim | GATE_ABSENT / EXECUTION / RECEIPT | Prohibit batch-transfer; native cpmv or explicit manual copy, exact basename/directory and full content/hash. |
| REHEARSAL 7: only TS_REQUESTS selected for broad search; metadata aggregate count visible | scope/metadata | Positive control and separate reachable-root negatives; no exhaustive claim. |
| D05e: requester writable grant folder | ACL_FAIL risk | Separate incoming RW, granted/decisions RO, actual parent ACL tests. |

## 5. Prompt strategy
The v0.3.4 root already carries safety invariants and is short; do not rewrite it based on upstream reports. Operator prompt cards replace long repeated instructions with explicit action, input, output and stop condition. Prefer selected Skill normal business prompt first; coached diagnostic steps separate. Read-only preparation → exact owner decision → one native write → independent evidence. For source/profile hashes, inspect one real tool call per exact file when debugging; for ordinary BUILD allow the Skill's native read-only orchestration and record it. Avoid duplicating literal source/canonical text in many turns. Durable verified checkpoint is required across sessions. A text preview is not a cryptographic authorization; human full comparison remains necessary. Owner-assisted fallback may avoid model writer but cannot be labelled native success.

### Modes and parameter note
Upstream docs (Best Practices) distinguish general reasoning from direct response and coding; they do not prescribe a special TrustSlice temperature. Keep the assigned model configuration constant for core. If a documented Uliya thinking-mode control exists and organizer permits, compare on harmless read-only tasks separately with model/settings recorded. Do not assume Smart Task Assistant vs everyday chat is a model thinking switch. Do not transfer synthetic data to a cloud model without explicit permission; no need for cloud in core. We have no direct model API or verified backend access.

## 6. Evaluation and time
P0/P1 primitive pass/fail first. Optional harmless two-format write pilot (three matched pairs if time) holds payload, tool and settings constant; different unused destination names; alternate order; fresh sessions; compare initial valid arguments, actual bytes/hash, corrections/time; no publishing. Distinguish invalid call from bad parser evidence. Paired short/long instruction BUILD pilot >=5 each only if time and semantically matched long variant exists, otherwise NOT_RUN. No strong statistical claim. At P1 budget end choose native GO/blocked/manual, no repeated recovery loop. Core record before optional disruptive tests; final 90 min reserve. Time estimates not measurements.

## 7. Source register (public links, accessed 2026-12-05)
1. Qwen official model card: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/README.md (Model Overview, Instruct mode, Agentic Usage, Best Practices).
2. Qwen official template: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/raw/main/chat_template.jinja (tools, history, enable_thinking). Actual assigned Uliya template unknown.
3. UGREEN model repository: https://huggingface.co/ugreen-ai/Qwen3.5-35B-A3B-GGUF (public model identity; exact binary not established).
4. Uliya official user guide: https://support.ugnas.com/detail/article/en-US/850 (indexed official text, full open unavailable; current UI may differ).
5. Model Manager guide: https://support.ugnas.com/knowledgecenter/detail/article/en-US/831?clientType=PC (indexed official description).
6. Competition rules: https://ugreenhackathon.devpost.com/rules ; starter kit: https://ai.ugreen.com/pages/hackathon-starter-kit (indexed official pages; full open unavailable; official checker not rerun here).
7. External issue reports: https://github.com/ggml-org/llama.cpp/issues/20164 ; https://github.com/ggml-org/llama.cpp/issues/20260 ; https://github.com/ggml-org/llama.cpp/issues/21087 ; https://github.com/vllm-project/vllm/issues/39056 .
8. Historical NAS record: https://github.com/jegkiralyfi/TrustSlice/blob/02261d327112326c5d9d439950778d427437574a/tests/nas-round2/NAS_TEST_RECORD.md ; rehearsal: https://github.com/jegkiralyfi/TrustSlice/blob/02261d327112326c5d9d439950778d427437574a/tools/demo/REHEARSAL.md .
9. Runtime contracts: https://github.com/jegkiralyfi/TrustSlice/tree/172ae3f1f6cfe5328a7bc0ceee2df38ade75b9ad/skill/evidence-lens ; original Draft 2: https://github.com/jegkiralyfi/TrustSlice/blob/6b7815ab0f028d139032a87642bc2887526008c7/tests/nas-round3/RUNBOOK_v034.md .
