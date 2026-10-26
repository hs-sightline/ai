# How On-Device sLLM Function-Calling Projects Are Evaluated and Presented Credibly (checklist for a Korean voice→function-call sLLM on QCS6490)

## Standard metrics for function-calling evaluation (BFCL, Octopus v2, Gorilla, When2Call)

### Takeaway
Reviewers expect accuracy broken down, not one blended number: format/parse validity → function-name accuracy → required-argument presence → argument-value accuracy → exact match. They also expect a separate "should not call" score (irrelevance/refusal), because small models score high on calls and much lower on no-calls.

### Cited Findings
- BFCL splits test cases into Simple (one function), Multiple (pick 1 of 2–4 functions), Parallel (several calls for one query), Parallel Multiple, and **Function Relevance Detection** ("scenarios where none of the provided functions are relevant"), plus a chat-only category — [BFCL blog v1](https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html)
- BFCL's **AST evaluation** checks (1) the function name matches, (2) required parameters are present, (3) types match, recursively for nested structures, (4) values are correct per type (strings compared case-insensitively), and (5) no hallucinated parameters. **Executable evaluation** runs the call and checks the output by exact, real-time or structural match — [BFCL blog v1](https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html)
- BFCL reports **latency** (each request timed) and **cost per 1000 calls** next to accuracy, so efficiency sits on the same table as quality — [BFCL blog v1](https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html)
- BFCL v3 multi-turn uses state-based checks (backend state after the calls) plus response-based checks (the ground-truth calls must be a subset of the model's calls). An entry counts as correct only if it passes both checks in every turn — [BFCL v3 blog](https://gorilla.cs.berkeley.edu/blogs/13_bfcl_v3_multi_turn.html)
- Octopus v2 (functional tokens `<nexa_0>`…`<nexa_N-1>` turn function selection into predicting a single token) reports **one accuracy number plus latency** against baselines: Octopus v2 2B scored 99.524% at 0.38 s, GPT-4 98.571% at 1.02 s, GPT-3.5 97.143% at 1.18 s, GPT-3.5+RAG 98.095% at 1.97 s, Llama-7B+RAG 68.095% at 13.46 s. Scope was 20 Android APIs in 3 groups (system, app, smart device) — [Octopus v2, arXiv 2404.01744](https://arxiv.org/html/2404.01744)
- Octopus v2 ablations that reviewers will recognize: LoRA vs full fine-tune (99.048% vs 99.524%), and samples per API of 1000/500/100 giving 99.524/99.048/98.095%. Training used negative samples (unrelated functions) at an equal positive:negative ratio. Quantized on-device inference took 1.1–1.7 s per call on ordinary Android phones — [Octopus v2](https://arxiv.org/html/2404.01744)
- When2Call (NVIDIA, NAACL 2025) scores 4 behaviours: make a tool call, ask a follow-up question, say it cannot answer, or answer directly. Models showed "high call accuracy but much lower no-call accuracy", with overall accuracy of 55–70%. Preference optimization beat plain SFT at fixing this — [When2Call arXiv 2504.18851](https://arxiv.org/pdf/2504.18851); [GitHub](https://github.com/NVIDIA/When2Call/blob/main/README.md)
- A 2026 sub-2B edge tool-calling benchmark scores parseability, tool-selection accuracy, argument completeness, value agreement, memory and latency. Only 5 of 1,000 raw outputs were directly JSON-parseable, Qwen2.5-0.5B fell from 72% to 32% under sampling vs greedy, and Qwen2.5-1.5B used 7,960 MiB. It recommends schema validation, constrained generation and human escalation for consequential actions — [arXiv 2609.07370](https://arxiv.org/abs/2609.07370) (a recent single-author-group preprint; treat as indicative)

### Inferences
- Slide: a "metric ladder" table with Parse/format validity % → function-name acc % → arg-key acc % → arg-value acc % → exact match %, each with n (number of test examples).
- Report irrelevance (non-command or out-of-scope utterances → no call or refusal) as its own row with its own n. For CCTV control, false-positive calls (for example an unintended "delete recording") matter more than misses. Say this out loud and show a confusion matrix of call vs no-call.
- If the app has multi-action commands ("1번 카메라 확대하고 녹화 시작"), report parallel/multi-call accuracy separately, the way BFCL's Parallel category does.
- Report greedy decoding (temperature 0) and state the decoding settings. Small models are sensitive to sampling.
- If using functional tokens, the analogue of Octopus v2's single-token selection is "function-token accuracy" (top-1 over N functions) shown separately from argument accuracy.

### Gaps
- No Korean-language function-calling benchmark comparable to BFCL was found in this search; the team will likely need its own held-out set.
- The exact BFCL v4 overall-score weighting was not checked.

## What on-device reviewers expect: latency, memory, size, quantization drop (Qualcomm AI Hub / Genie)

### Takeaway
Qualcomm's own model cards define the vocabulary to use: TTFT (time to first token, given as a range that depends on prompt length) and tokens/s, at a stated precision (w4, w4a16), context length and chipset. Accuracy after quantization is not reported there, so the team has to measure the fp16→quantized drop itself.

### Cited Findings
- Qualcomm AI Hub Llama-v3.2-1B-Instruct: weights are w4 with some parts w8 (w4/w4a16 variants). TTFT = latency of the PromptProcessor (prompt-processing graph); time per additional token = latency of the TokenGenerator (token-generation graph). Prompt-processor input sequence length is 128, max context 4096 — [Qualcomm AI Hub model page](https://aihub.qualcomm.com/mobile/models/llama_v3_2_1b_instruct); [HF qualcomm/Llama-v3.2-1B-Instruct](https://huggingface.co/qualcomm/Llama-v3.2-1B-Instruct)
- Published w4a16 numbers: Snapdragon X2 Elite 83.56 tok/s with TTFT 0.035–1.10 s; Snapdragon 8 Elite Gen 5 65.24 tok/s with TTFT 0.035–1.10 s; Dragonwing IQ-9075 41.57 tok/s with TTFT 0.053–1.71 s, all at 4096 context. **QCS6490 is not listed**, and **no accuracy or perplexity** numbers are given — [HF qualcomm/Llama-v3.2-1B-Instruct](https://huggingface.co/qualcomm/Llama-v3.2-1B-Instruct)
- A known QCS6490 (Hexagon v68) failure: Llama 3.2-1B exports via qai-hub-models 0.58.0 gave degenerate output ("a token or two then EOS, or repetitive loops"). genie_config had rope-scaling 8.0 instead of 32.0 (a config fix was committed Aug 31, 2026). The reporter also traced a separate collapse of per-position logits inside the compiled HTP graphs, linked to AIMET-ONNX quantization and v68 compilation (QAIRT 2.45). That issue was closed as stale with no confirmed workaround — [ai-hub-models issue #337](https://github.com/qualcomm/ai-hub-models/issues/337)
- The reference Llama-3.2-1B config: `tie_word_embeddings: true`, vocab_size 128256, rope_scaling factor 32.0 — [config.json](https://huggingface.co/unsloth/Llama-3.2-1B-Instruct/blob/main/config.json)

### Inferences
- Slide: one on-device table with these columns: device/SoC (QCS6490, Hexagon v68) | runtime (Genie/QNN, QAIRT version) | precision (w4a16, etc.) | model file size (MB) | peak RAM | TTFT for a typical command prompt length | tokens/s | end-to-end latency (speech end → STT → LLM → function executed) | accuracy at this precision.
- Always pair speed with accuracy at the same precision: rows for fp16 on PC, quantized on PC (simulated, e.g. AIMET QuantSim), and quantized on device. The drop between rows is the headline evidence that quantization worked.
- Since QCS6490 has no official AI Hub benchmark, present the team's own measurements as a contribution and give the method: number of runs, warm-up, median and p90.
- For short function-call outputs (~10–30 tokens), TTFT and total generation time matter more than steady-state tok/s. State the output token count.
- Issue #337 is a strong slide point for risk/next steps: "a known v68 export bug exists, and we verify the rope_scaling factor and on-device logits against the PC reference."

### Gaps
- No official Qualcomm-published Llama-3.2-1B numbers for QCS6490 were found.
- Genie documentation on reporting peak memory was not fetched; check the Genie/QAIRT docs directly.

## Known pitfalls reviewers challenge (leakage, synthetic eval sets, STT noise, baselines, ablations)

### Takeaway
The most common criticism of Octopus-style results is that the test set comes from the same LLM-generated distribution as the training data, so ~99% accuracy mostly measures in-distribution template recall. Credible projects add a held-out human-written set and real STT transcripts, and they compare against fair baselines.

### Cited Findings
- Octopus v2's evaluation set is itself drawn from **Gemini-generated queries** (manually labeled ground truth), with training data generated by the same Gemini pipeline. The ~99% figure is in-distribution — [Octopus v2](https://arxiv.org/html/2404.01744)
- Three contamination sources have been identified: direct leakage, **indirect leakage through synthetic data**, and overfitting to the eval set during model selection. In one example, fine-tuning on synthetic (evol-instruct) data raised HumanEval by 9% and MBPP by 2% while the uncontaminated LBPP score did not move — [On Leakage of Code Generation Evaluation Datasets, EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.772.pdf)
- A common decontamination check is n-gram overlap (often 10-gram) between training and test examples — [Open-Source Data Contamination Report, EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.30.pdf) (as summarized in search results)
- Language models trained on clean transcripts degrade significantly on ASR output. SLURP has median WER of 25% (Google ASR) and 60% (wav2vec 2.0). ATIS/TREC6 noisy-transcript variants have WER of 29–32% — [Contrastive Learning for ASR Robustness in SLU](https://arxiv.org/pdf/2205.00693); [ASR-GLUE, Interspeech 2022](https://www.isca-archive.org/interspeech_2022/feng22c_interspeech.pdf); [Interventional Speech Noise Injection, 2024](https://arxiv.org/pdf/2410.15609)
- The Octopus v2 baselines included both a much larger model with retrieval (Llama-7B+RAG) and frontier APIs (GPT-3.5/4), all given the same 20 APIs — [Octopus v2](https://arxiv.org/html/2404.01744)
- Small models are fragile to decoding settings: greedy vs sampling gave 72% vs 32% for a 0.5B model — [arXiv 2609.07370](https://arxiv.org/abs/2609.07370)

### Inferences (checklist items)
- Leakage: split by **template or paraphrase family**, not by row, so no paraphrase of a test sentence appears in training. Report exact-duplicate and n-gram-overlap counts between train and test. Freeze the test set before tuning hyperparameters.
- Synthetic vs real: report at least two test sets. (a) a synthetic held-out set; (b) a **human-written set** written by people who did not see the training data (team members' friends, mentors), ideally ≥100–200 utterances. Show the gap as the honest number.
- Speech: report (c) **real recorded speech → actual STT → LLM** accuracy, with STT WER/CER stated. Korean is usually reported with CER. Include noise conditions relevant to a CCTV control room, and spacing variants. The team's "with_space" ratio is exactly the kind of STT-output variation to show as an ablation.
- Baselines (same prompt, same function schema, same test set): base Llama-3.2-1B zero-/few-shot without fine-tuning; a rule/regex or keyword-classifier baseline (reviewers ask "why not rules?"); a larger model (e.g. a GPT-class API or 3B/8B open model) as an upper bound. Say whether baselines got the function list in the prompt.
- Ablations reviewers expect: data size (Octopus-style 100/500/1000 per function), with_space ratio, LoRA rank/targets, functional tokens vs plain-text function names, and with vs without negative (irrelevant) samples.
- Robustness probes: unseen camera numbers or names, Korean numerals ("삼번" vs "3번"), colloquial endings, code-mixing ("줌인"), typos and STT errors, out-of-scope requests.
- Safety: for destructive functions, show a confirmation step or confidence threshold. This follows the 2609.07370 recommendation to use schema validation, constrained generation and human escalation.

### Gaps
- No specific published study measuring how much LLM-generated Korean command test sets inflate scores; the inflation claim is general, not Korean-specific.
- No Korean voice-command SLU benchmark with reported CER was found in this search.

## Best practices for presenting ML results in a short deck

### Takeaway
Credible short decks lead with one headline number that has its conditions attached ("N=…, human-written, on QCS6490, w4a16"). They then show the metric breakdown, a before/after vs baseline, an error analysis table, and explicit limitations and next-step risks. Octopus v2 and BFCL present accuracy and latency side by side as the core comparison.

### Cited Findings
- Octopus v2's core table puts accuracy and latency for each baseline in one table — [Octopus v2](https://arxiv.org/html/2404.01744)
- BFCL presents accuracy per category alongside latency and cost — [BFCL blog](https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html)
- When2Call shows that a single "call accuracy" hides weak no-call behaviour (overall 55–70%) — [When2Call](https://arxiv.org/pdf/2504.18851)

### Inferences (slide recipe)
1. Headline slide: "Exact-match X% on N human-written Korean commands (synthetic held-out: Y%), Z ms end-to-end on QCS6490 NPU, model W MB." Give both numbers and the gap.
2. Metric ladder table (format → name → args → exact), plus irrelevance accuracy and a call vs no-call confusion matrix.
3. Before/after: base 1B (no FT) vs LoRA FT vs larger reference model, on the same test set.
4. Quantization slide: fp16 PC → quantized simulation → on-device. Accuracy and latency per row.
5. Error analysis table: category (wrong function / wrong camera number / missing arg / spurious call / format break) | count | example utterance → output | planned fix.
6. Ablation mini-chart: data size and with_space ratio vs accuracy, at most 1 chart.
7. Limitations and risks said plainly: synthetic origin of the data, test set size, no real-speech test yet (if true), the QCS6490 export bug, decoding sensitivity.
8. Next steps with measurable targets (for example "≥90% exact match on ≥200 recorded utterances; <1 s end-to-end").
- Things presenters should be ready to say: how the test set was built and who wrote it; how the split prevents paraphrase leakage; the n behind every percentage, with a confidence interval if n is small. A 95% interval on 100 samples at 95% accuracy is roughly ±4 points by the standard binomial approximation; this is general statistics, not from a cited source.

### Gaps
- No authoritative source (e.g. a published reviewer rubric) for "ML midterm deck" practices was found; the recipe above is inferred from how BFCL, Octopus v2 and When2Call present results.

## Adding new special tokens and quantizing lm_head/embedding (accuracy collapse)

### Takeaway
New functional tokens start with untrained or random embeddings. In Llama-3.2-1B the embedding is **tied** to lm_head, so the same matrix decides both reading and emitting those tokens. Practitioners train only the new token rows (PEFT `trainable_token_indices`) or the full embedding (`modules_to_save`), initialize new rows to the mean of existing embeddings, and keep embedding/lm_head at higher precision (8-bit or 16-bit) during w4 quantization.

### Cited Findings
- PEFT `LoraConfig(trainable_token_indices={'embed_tokens': ids})` trains only the selected token rows alongside LoRA. The token weights are saved in the adapter state dict, and the documented workflow is `tokenizer.add_special_tokens` → `model.resize_token_embeddings(...)`. Unlike `modules_to_save=["embed_tokens"]`, it preserves the existing token embeddings. Example VRAM: 15,562 MB vs 15,581 MB (LoRA) vs ~16,500 MB (full) — [PEFT LoRA developer guide](https://huggingface.co/docs/peft/developer_guides/lora)
- `modules_to_save` makes listed modules (e.g. an output head) fully trainable and saved alongside the adapter — [PEFT custom models guide](https://huggingface.co/docs/peft/developer_guides/custom_models)
- Llama-3.2-1B uses `tie_word_embeddings: true`: input embedding and output head share weights — [config.json](https://huggingface.co/unsloth/Llama-3.2-1B-Instruct/blob/main/config.json)
- Initialization: Hewitt (2021) recommends initializing new embeddings to the average of the pretrained embeddings, or sampling from N(μ, Σ) of the existing embeddings, rather than random values — [john-hewitt/embed-init](https://github.com/john-hewitt/embed-init); a comparison of vocabulary-expansion initialization methods is in [arXiv 2407.05841 (CoNLL 2024)](https://arxiv.org/pdf/2407.05841)
- Standard W4A16 recipes (e.g. LLM Compressor GPTQ) **ignore lm_head**, leaving it at 16-bit, because precision loss there damages next-token selection — [LLM Compressor W4A16 example](https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/quantization_w4a16/); [HF blog on LLM Compressor](https://huggingface.co/blog/rishiraj/llm-compressor)
- Qualcomm's own Llama-3.2-1B ships as "w4 with part of the model w8", i.e. mixed precision — [Qualcomm AI Hub](https://aihub.qualcomm.com/mobile/models/llama_v3_2_1b_instruct)
- AIMET offers advanced PTQ techniques, such as SeqMSE (per-layer encoding optimization) — [AIMET GitHub](https://github.com/qualcomm/aimet); [AIMET white paper arXiv 2201.08442](https://arxiv.org/pdf/2201.08442)

### Inferences
- Why collapse happens: new token rows are a few vectors among 128k+ rows. If their norm or scale differs from the rest, per-tensor or per-channel w4 encodings either clip them or swamp them. With tied weights this breaks both recognizing and emitting the functional token, which shows up as "never emits `<func_k>`" or garbage. This is a hypothesis consistent with the sources, not a documented Qualcomm statement.
- Mitigations to say or show: (1) mean-initialize the new rows and check their norms match existing rows; (2) keep embedding/lm_head at w8 or fp16 (mixed precision via AIMET/QNN per-layer overrides); (3) calibrate with in-domain prompts that contain the functional tokens; (4) compare logits on the PC reference vs on device for the first few positions (the issue-#337 debugging method); (5) fallback: drop special tokens and use existing vocabulary strings for function names, which avoids new rows entirely. Report it as an ablation: functional tokens vs text names after quantization.
- Slide: a "quantization recovery" mini-table: all-w4 → collapsed (X%), +lm_head/embed w8 → Y%, +in-domain calibration → Z%.

### Gaps
- No Qualcomm/AIMET document was found that specifically discusses adding special tokens and lm_head precision for Genie exports; the exact AIMET per-layer override syntax for QNN LLM exports was not verified.
- No primary source was found that documents "accuracy collapse with new special tokens + quantized tied lm_head" as a named issue; it is inferred from the general lm_head-sensitivity guidance.
