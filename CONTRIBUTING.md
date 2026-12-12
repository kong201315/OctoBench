# Contributing to OctoBench / 投稿指南

We welcome additional model runs, reproducible bug reports, independent evaluators and visual-review feedback. The benchmark is a pilot, not a competition to maximize a score.

## Submit a model run

1. Use the [original challenge](benchmark/challenge.zh-CN.md) unchanged or the [English translation](benchmark/challenge.en.md); record which language you used. Do not add private hints or iterate manually without recording those interventions.
2. Record exact model/version, provider, agent harness, enabled tools, reasoning setting, date, budget, retries, elapsed time and any human edits.
3. Preserve the final HTML exactly as delivered. Compute SHA-256 (e.g. `sha256sum octopus_on_wheels.html` or PowerShell `Get-FileHash octopus_on_wheels.html -Algorithm SHA256`).
4. Record whether the run completed. Unfinished or failed runs are useful evidence; do not fabricate a score or delete failures.
5. Include desktop and mobile screenshots where available, actual errors, model-reported self-tests, and independent observations separately.
6. Open an issue or a pull request. Use a unique run ID rather than overwriting existing submissions. Only include files you are authorized to share; remove credentials, personal information, and unrelated data before uploading.

### Run record template

```yaml
run_id: provider-model-YYYYMMDD-01
model: ""
model_version: ""
provider: ""
agent_harness: ""
reasoning_setting: ""
prompt_language: zh-CN # or en
date_utc: ""
tools_enabled: []
budget_and_reset_window: ""
elapsed_minutes: null
quota_percent_approx: null
actual_cost_and_currency: null
retries: null
human_interventions: []
completion_status: completed # or incomplete / failed
artifact_sha256: ""
self_test_claims: []
independent_observations: []
known_limitations: []
sharing_permission_confirmed: false
```

## Review and evaluation

Follow the [rubric](evaluation/rubric.md) and [protocol](evaluation/protocol.md). Label each requirement verified, failed, or untested. Do not award points for code length, named algorithms or unsupported test claims. Report hard-gate failures even when the visual result is impressive. New submissions should not be inserted into the historical pilot leaderboard as if they were matched trials.

## Security

Generated HTML is executable, untrusted code. Use an isolated disposable environment with networking disabled. Do not include personal data, secrets, malicious scripts or unlicensed assets. The showcase's opt-in iframe is not a substitute for independent sandboxing. Report security issues without publishing sensitive details.

## 中文简要说明

欢迎提交新模型、未完成的实验、独立验证器与审美反馈。请保留原始提示词和原始 HTML，注明模型版本、工具、思考档位、耗时、额度、人工干预、SHA-256 及失败记录。不要覆盖已有作品，不要将自检报告当作独立验证，不要直接将不同套餐额度转换为统一成本。投稿前确认公开权限并检查敏感信息。
