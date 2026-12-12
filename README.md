<div align="center">

<img src="assets/mark.svg" width="84" alt="OctoBench mark">

# OctoBench

**Eight arms. One bicycle. No shortcuts.**

Beyond the pelican · A demanding AI agent engineering benchmark.

超越鹈鹕测试 · 大模型综合工程能力挑战

[Challenge (EN)](benchmark/challenge.en.md) · [中文原题](benchmark/challenge.zh-CN.md) · [Results](#pilot-results--首轮记录) · [Contribute](CONTRIBUTING.md)

**v0.1 · Exploratory pilot · December 2026**

<img src="evidence/gpt-6.3-astra/desktop.png" width="850" alt="Unretouched GPT-6.3 Astra submission">

<sub>Original submission screenshot · GPT-6.3 Astra · 90/100 provisional review score</sub>

</div>

## What happens when the pelican is no longer hard enough?

Can an AI agent build a convincing eight-armed octopus riding a mechanically coherent bicycle, with real pedal contact, continuous dynamics, interactive controls, and compelling art — **all in a single offline HTML file rendered entirely with SVG**?

OctoBench probes the intersection of spatial reasoning, mathematics, software engineering, visual design, long-horizon execution, and honest self-verification. The same prompt leaves creative and implementation choices to the model.

它不只考察 SVG 绘画，更考察数学、物理、机械传动、软体运动学、审美、长程执行与纠错能力之间的耦合。所有作品均使用同一原始题目。

> [!IMPORTANT]
> These are exploratory pilot records, not a validated or official model ranking. No frozen independent physics evaluator, matched budget, repeated trials or blind panel is available yet. Do not interpret these results as a general model capability ranking.

## Explore the gallery / 作品展廊

<table>
<tr>
<td width="50%"><img src="evidence/minimax-m4/desktop.png" alt="MiniMax M4 screenshot"><br><b>MiniMax M4</b> · 79/100*</td>
<td width="50%"><img src="evidence/gemini-neon/desktop.png" alt="Gemini Neon screenshot"><br><b>Gemini Neon</b> · 76/100*</td>
</tr>
<tr>
<td><img src="evidence/deepseek-1017/desktop.png" alt="DeepSeek 1017 screenshot"><br><b>DeepSeek 1017</b> · 52/100*</td>
<td><img src="evidence/hy4/desktop.png" alt="HY4 screenshot"><br><b>HY4</b> · 35/100*</td>
</tr>
</table>

**New: GPT-6.2 Sol — Pelagic Cycling Club / Low Tide (85/100\*)** · [Review notes](submissions/gpt-6.2-sol/review.md) · [Live gallery](https://kong201315.github.io/OctoBench/). The original HTML is available; screenshot upload is pending.

The repository includes a bilingual static gallery with interactive previews. To view locally:

```bash
git clone https://github.com/kong201315/OctoBench.git
cd OctoBench
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000. GitHub Pages can serve the same site from the root of `main` once enabled in repository settings.

Previewing generated code carries risk. The gallery loads screenshots first and runs submissions only on request in a sandboxed iframe with a restrictive resource policy; this is not a complete security boundary. Use a disposable isolated browser for serious evaluation.

## Pilot results / 首轮记录

| Model | Score / 100* | Original artifact |
|---|---:|---|
| GPT-6.3 Astra | 90 | [HTML](submissions/gpt-6.3-astra/octopus_on_wheels.html) |
| GPT-6.2 Sol | 85 | [HTML](submissions/gpt-6.2-sol/octopus_on_wheels.html) · [Review](submissions/gpt-6.2-sol/review.md) |
| MiniMax M4 | 79 | [HTML](submissions/minimax-m4/octopus_on_wheels.html) |
| Gemini Neon | 76 | [HTML](submissions/gemini-neon/octopus_on_wheels.html) |
| DeepSeek 1017 | 52 | [HTML](submissions/deepseek-1017/octopus_on_wheels.html) |
| HY4 | 35 | [HTML](submissions/hy4/octopus_on_wheels.html) |

\* Historical exploratory review judgments; not computed by the smoke test. See [machine-readable records and artifact hashes](leaderboard/results.json). We retain unfinished and failed cases rather than silently discarding them.

## The challenge / 测试题

- Eight distinct, functional arms with convincing soft-body motion.
- Real coupled drivetrain, crank phase, independent pedal flip and contact.
- Continuous acceleration, braking, coasting, steering and rough-road behavior.
- Multiple synchronized viewpoints, SVG-only UI and debugging.
- Dense cycle verification, honest error reporting and render-driven iteration.
- Exhibition-quality visual design.

[English translation](benchmark/challenge.en.md) · [Unchanged Chinese original](benchmark/challenge.zh-CN.md)

The Chinese original is authoritative for this pilot. The English translation is provided for accessibility; language should be recorded in future runs.

## Evaluation / 评测方法

| Dimension | Points |
|---|---:|
| Visual quality | 25 |
| Structure | 15 |
| Kinematics | 15 |
| Mechanics | 15 |
| Dynamics | 10 |
| UI/UX | 10 |
| SVG compliance | 5 |
| Validation | 5 |
| **Total** | **100** |

[Rubric](evaluation/rubric.md) · [Draft protocol](evaluation/protocol.md)

Run the browser smoke checks in a disposable environment:

```bash
python -m pip install -r evaluation/requirements.txt
python -m playwright install chromium
python evaluation/browser_smoke.py
```

These checks cover basic rendering, runtime errors and SVG DOM structure, not complete physical correctness. Historical pilot scores are not independently reproducible yet.

## Contribute / 参与

Run the unchanged challenge with a model of your choice, preserve the original artifact, and report model settings, tools, runtime and failures. See [the contribution guide](CONTRIBUTING.md). Constructive criticism and independent evaluation adapters are especially welcome.

If this experiment makes you curious, consider [starring the repository](https://github.com/kong201315/OctoBench). It helps others discover the project.

## Roadmap / 路线图

- [x] Preserve initial challenge, six submissions and provisional scores. Archive screenshots where available.
- [x] Bilingual documentation and static gallery source.
- [ ] Standardize independent geometry adapters and rejection gates.
- [ ] Repeat under matched settings; blind visual review and inter-rater agreement.
- [ ] Separate quality and reliability metrics.
- [ ] Confirm redistribution rights and select appropriate licenses.

## Licensing / 发布许可

The repository is publicly visible, but no license has been selected. Public visibility does not grant unrestricted reuse or redistribution rights. Rights to original model outputs and any third-party materials require separate confirmation. Please obtain permission before redistributing submissions.

---

**One task. Many minds. One very tired octopus.**
