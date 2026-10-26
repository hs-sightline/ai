# Course materials: evaluation criteria, deliverables, milestones and quality checks (team 7-7 Sightline, midterm)

Source keys (all local files; page = PDF page index, 1-based):
- **KICK** = `C:\Users\SAMSUNG\Downloads\00. 2026-2_모바일시스템응용프로젝트_산학협력프로젝트_발표.pdf` (32 pp, image-based; pages 1–4, 7, 14 rendered and read as images)
- **L1** = `[마음AI] 한성대학교 특강1(데이터 기획) 자료.pdf` (12 pp; text + pp3, 4, 8 rendered)
- **L2** = `[마음AI] 한성대학교 특강2(LLM) 자료.pdf` (25 pp; text + p21 rendered)
- **L3** = `[마음AI] 한성대학교 특강3(양자화,Agent) 자료.pdf` (32 pp; text)
- **INT** = `한성대학교_특강2_통합_LLM학습_양자화_포팅.pdf` (39 pp; text + pp14, 32 rendered)
- **PLAN** = `C:\piaspace\docs\LLM_LECTURE_PLAN.md` (team's earlier summary)

Overall caveat (explicit check): **no file uses the words "중간 점검", "midterm", "평가 기준" or "배점" for course grading.** None of the files gives grading weights or a submission checklist for a midterm. Everything below is either a schedule item (KICK) or a technical quality standard from the MaumAI lectures that the team can present against. Items marked **[INFERENCE]** are mine.

## 1. Milestones and schedule: what each milestone expects

### Takeaway
The kickoff deck sets three milestones: M1 plan presentation on 10/1, M2 the 소프트웨어중심대학 festival in late November (open to the public), and M3 a final report in early December (Week 15). It also sets three MaumAI mentoring sessions: Week 3 아이디어 구체화, Week 9 기술 심화 피드백, Week 13 통합·최종 점검. The deck has no explicit "midterm" deliverable. The closest anchor is the **Week 9 "기술 심화 피드백"** mentoring.

### Cited Findings
- Title slide: "2026-2 산학협력프로젝트 계획서 발표회", 모바일시스템응용프로젝트 V021009. 7·8·N분반, 23 teams, 106 students. 지도교수 정병덕 (한성대 컴퓨터공학부). 산학협력 partners are 마음AI · SUDA · QCS6490 · Orange Pi (RK3588S). Schedule: "2026. 10. 1. (목) 계획서 발표". Tagline: "오늘부터 16주". — [KICK p1]
- The MaumAI mentoring card reads "3주 · 9주 · 13주차에 진행되는 심화 특강으로 여러분의 프로젝트를 함께 다듬어갑니다". It shows three tags: **Week 3 아이디어 구체화**, **Week 9 기술 심화 피드백**, **Week 13 통합·최종 점검**. — [KICK p2]
- Section 7 hardware: "퀄컴 QCS6490 개발 키트 — 7분반 8팀이 사용. 음성·온디바이스 LLM·이미지 분석까지 한 박스로, 외부 네트워크 없이 작동합니다." Approx. Capable Workloads: **STT · sLLM · TTS · OCR · GPS**. — [KICK p2]
- Schedule "주요 일정 — 시작점부터 결실까지 · 세 개의 마일스톤이 15주를 받쳐줍니다":
  - **Milestone 1 · Today:** "10. 1. (목) 발표 — 오리엔테이션 + 팀별 발표의 날". 07반 09:10 / 08반 12:10 / 09반 18:10. "team × 15 min · Q&A included".
  - **Milestone 2 · November:** "11월 말 · 페스티벌 출품 — 소프트웨어중심대학 페스티벌. 한 학기 결과를 학과 밖으로 꺼내 관람객과 함께 만나는 자리입니다." "External showcase · OPEN TO PUBLIC".
  - **Milestone 3 · Final:** "12. 초 결과보고 — 최종 결과보고서 제출. 15주간의 성장을 한 권의 보고서로." "Final Report · Week 15".
  - — [KICK p3]
- Footer of the same slide: "완벽보다 진심을. 한 단계씩, 같이 걸어가 봅니다. … 멘토링도 함께 합니다." — [KICK p3]
- Agenda (90 min): "팀당 15분 발표 — **수행계획서 10분 + 주간보고 5분**". The slide also says "사업계획서 확정은 평가가 아니라 15주를 함께 걸어갈 출발선입니다." — [KICK p4]

### Inferences
- **[INFERENCE]** The M1 format was a 15-minute slot: 10 min plan plus 5 min weekly report, with Q&A included. A midterm deck would plausibly reuse it: a 10-minute progress talk, a 5-minute 주간보고 recap, then Q&A. Confirm the format with the professor.
- **[INFERENCE]** Week 9 mentoring is labelled "기술 심화 피드백". MaumAI mentors at that checkpoint will likely expect technical depth: data spec, training results, eval numbers, quantization and porting status. The specifics are in sections 3–4 below.
- **[INFERENCE]** M2 is a public showcase in late November. By then the team needs a demo that runs live for visitors.
- **[INFERENCE]** The kickoff deck says "16주" (p1, p4) but also "15주" (p3, final report in Week 15). The final report closes the 15 weeks and week 16 is presumably the buffer or exam week.

### Gaps
- No file defines a midterm checkpoint, its date, its format or its grading weights. The Week 9 date in calendar terms is not stated; only "10/1 = Milestone 1" is dated.
- The professor's own grading rubric (출석, 주간보고, 보고서 weights) is not in any of these files.
- The 주간보고 format is named but not specified.

## 2. Scoring rubrics and the "핵심 표"

### Takeaway
There are two explicit rubric-like artifacts. INT p14 gives a 3-point comparison (base, trained, quantized) scored 0/1/2 on 질문 적합성, 역할·맥락 and 불확실성. INT p32 calls an original-vs-quantized quality table "최종 발표의 핵심 표", together with four performance metrics and a baseline benchmark table. L2 adds an accuracy-style summary (summary.txt) for function-call models.

### Cited Findings
- INT p14 "6. 모델 평가 — 같은 문항으로 세 지점 비교" (rendered image, verified):
  - Compare **① 기본 모델 (학습 전 · 서버)**, **② 학습 모델 (학습 후 · 서버)** and **③ 양자화 모델 (.rkllm · 보드, Part 2)**.
  - "세 번 모두 같게 고정할 것":
    - 역할 지시 (system) 와 chat template
    - 평가 문항 — 학습에 쓰지 않은 문항으로 고정
    - 최대 생성 길이 · 샘플링 여부 · 종료 조건
    - 멀티턴이면 앞선 대화 이력 포함 방식
  - "채점 기준" table, exact columns **비교 항목 | 판단 기준**:

    | 비교 항목 | 판단 기준 |
    |---|---|
    | 질문 적합성 | 질문에 맞는 답 또는 필요한 확인 질문을 하는가 |
    | 역할 · 맥락 | 정한 말투와 앞선 대화 조건을 유지하는가 |
    | 불확실성 | 정보가 없을 때 근거 없이 지어내지 않는가 |
    | 점수 | 0 미충족 / 1 일부 충족 / 2 충족 |

  - Footnote: "※ 같은 문항과 채점표를 Part 2 의 '원본 vs 양자화' 비교에 그대로 재사용합니다. 체크포인트 선택에는 검증 세트를 씁니다." — [INT p14]
- INT p32 "12. 성능 측정과 품질 검증 — 측정 지표와 원본 vs 양자화 비교" (rendered, verified):
  - Four metric cards:
    - **TTFT (ms):** 첫 토큰까지의 지연 = 프롬프트 처리 비용. 입력이 길수록 커짐, 프롬프트 캐시로 단축 가능.
    - **Tokens/s:** 첫 토큰 이후 생성 속도. 10~15 tok/s 이상이면 사람이 읽는 속도를 넘음.
    - **Memory (MB):** 가중치 + KV 캐시. max_context_len 을 키우면 함께 커짐.
    - **NPU Load (%):** eval_perf_watch_npu.sh. 낮으면 NPU 가 아니라 메모리 대역폭·CPU 가 병목.
  - "기준선 — RK3588 공식 벤치마크 (w8a8, 64 tokens)" table, columns **모델 | 크기 | TTFT | Tokens/s | 메모리**:

    | 모델 | 크기 | TTFT | Tokens/s | 메모리 |
    |---|---|---|---|---|
    | Qwen3 | 0.6B | 214 ms | 32.2 | 774 MB |
    | TinyLLAMA (≈ Llama 3.2 1B) | 1.1B | 239 ms | 24.5 | 1,085 MB |
    | Qwen2.5 | 1.5B | 412 ms | 16.3 | 1,659 MB |

  - "**품질 검증 — 최종 발표의 핵심 표**":
    - 평가셋 100~200 문항을 서버의 원본 모델과 보드의 양자화 모델에 똑같이 입력.
    - Part 1 의 평가 기준 (질문 적합성 · 역할·맥락 · 불확실성 · 응답 품질 0/1/2) 으로 채점해 비교.
    - 이 표가 없으면 "양자화 때문인지 원래 못하는지"를 구분할 수 없음.
    - 1B 이 20 tok/s · 1.1GB 근처면 정상. 절반이면 클럭 고정 · 드라이버 · 코어 수 확인.
  - — [INT p32]
- INT p20: "양자화는 손실 압축 — 변환이 성공했다고 모델이 멀쩡한 것은 아님 … 그래서 마지막에 반드시 '원본 vs 양자화' 정확도 비교표 작성 (32 쪽)". — [INT p20]
- L2 p21 (rendered), "5-2. 모델 선정":
  - Eval output folders are custom_eval, multi_eval, parallel_cloud_eval, parallel_eval, single_cloud_eval and single_eval, each holding `summary.txt` and `incorrect_results.json`.
  - Example summary.txt: "Total Queries: 2531 / Correctly Generated Queries: 2439 / Incorrectly Generated Queries: 92 / Accuracy: 96.37%".
  - Example incorrect_results.json entries are {query, label}, e.g. "바닥이 너무 더러워" → `<maum_0>(object=3, type=1)<maum_end>`.
  - Bullets: summary.txt 로 가장 높은 성능의 모델 선택; incorrect_results.json 에서 실패 사례를 분석하고 학습 데이터 보완.
  - — [L2 p21]
- L2 p24: `10_Evaluation_excel_export.py` aggregates `*_eval.json` against each model's `total_results.json` into "정답률 Summary + 상세 시트" in Excel. — [L2 p24]

### Inferences
- **[INFERENCE]** The INT rubric (질문 적합성 / 역할·맥락 / 불확실성) is written for free-text chat responses. Sightline's LLM does function calls (`<maum_n>(…)<maum_end>`), so the closer fit is L2's exact-match **Accuracy per eval type** (summary.txt). A strong deck would show both:
  - exact-match function-call accuracy per category (single / multi / parallel / cloud / custom);
  - optionally the 0/1/2 rubric for any free-text (cloud / chit-chat or answer-generation) responses.
- **[INFERENCE]** For a midterm, the three-point table (base → trained → quantized) is the natural "progress" artifact. If quantization is not done yet, show columns ① and ② filled and ③ marked as planned.
- **[INFERENCE]** The INT p32 baseline numbers are RK3588 figures, not QCS6490. Team 7-7 uses QCS6490 (KICK p2, p7), so the benchmark table is illustrative only. The team should report its own TTFT, tok/s and memory measured on the QCS6490 using Genie.

### Gaps
- No rubric states pass/fail thresholds for accuracy (e.g., "≥90%"). The only numeric reference is the example 96.37% in L2 p21, which is an example, not a target.
- None of the files gives QCS6490-specific latency or tok/s baselines.

## 3. Data-planning standards (특강1)

### Takeaway
特강1 sets a concrete data spec:
- a Function definition sheet whose Function Description has three parts (name/description, Parameters, Returns);
- `<maum_n>(param)<maum_end>` tokens;
- data in five categories (싱글턴/멀티턴/커스텀/Parallel/클라우드), plus spaced variants for STT errors;
- **400 utterances per Description**;
- four 검수 rules;
- an eval set of **~20 per function**, not overlapping with training;
- six failure-analysis types with remedies.

### Cited Findings
- L1 p2 "LLM 데이터 설계 — 프로젝트 시나리오 및 데이터 구조 구상" (two stages: 프로젝트 시나리오 구상, 데이터 구조 구상). — [L1 p2]
- L1 p3 "학습 데이터 구조 설계":
  - LLM에서 실행해야 할 기능 구분 및 어떤 흐름으로 구현이 진행되는지 파악.
  - 유사한 키워드가 중복되는 기능 간에 혼선이 생기지 않도록 기능 재정의.
  - Function 정의 시트 형식 참고. Sheet columns (rendered): **No. | 기능 | 기능 설명 | Description | LLM Output (single-turn) | 모범발화 (KOR) | 예상 쿼리 | 비고**.
  - Example rows: 1 인덕션 전원 제어 → `<maum_0>(type=1)<maum_end>`, 모범발화 "인덕션이 켜졌습니다", 예상 쿼리 "인덕션 켜줘"; 2 환풍기 전원 제어 → `<maum_1>…`.
  - — [L1 p3]
- L1 p4 "Function Description 설계" (rendered): 기능을 LLM 모델에 학습시키기 위한 명확한 기능 정의. Python-docstring format, e.g. `def control_device(type: int): """Controls the power state (On/Off) of the induction device. Parameters: - type (int): … 1: Turn On, 2: Turn Off. Returns: - int: 0 if the operation succeeds; otherwise, an error code…"""`. Three parts:
  - **상단:** Function 명과 기능 설명
  - **중단:** 해당 Function을 구현하기 위한 세부 Parameter 설정
  - **하단:** 코드 형식의 완결을 위한 Returns 형식 설명
  - — [L1 p4]
- L1 p5: 기능/유형 별 스페셜 토큰 설정. (1) LLM은 "<maum_n>(parameter)<maum_end>" 형식의 스페셜 토큰을 생성. (2) Agent에서 각 스페셜 토큰에 해당되는 모범 발화를 생성. — [L1 p5]
- L1 p6 "핵심 문장, 세부 키워드 설정": 각 기능별 핵심 예시문장과 세부 키워드를 설정하고 cloud LLM을 활용해 증량. The example generation prompt has these conditions:
  - 20 utterances per call;
  - command/request/suggestion forms mixed;
  - 명령 40%;
  - 존댓말:반말 = 4:6;
  - no duplicates;
  - no 감탄사/은어/비표준어;
  - varied endings;
  - one sentence per line, no punctuation.

  Data rules on the same slide:
  - (1) 분류: 싱글턴 (한 번의 명령) / 멀티턴 (두 번 이상 대화) / 커스텀 (위치·시점 변수가 매번 변화) / Parallel (두 가지 명령이 한 번에) / 클라우드 (Chit-chat).
  - (2) STT 오류를 고려, 공백 포함된 데이터를 함께 제작.
  - (3) **데이터 수량: Description당 400개.**
  - — [L1 p6]
- L1 p7 "데이터 제작 및 시트 검수 — 데이터 검수 기준" (4 rules):
  - **문장부호 사용 금지:** 마침표·물음표·느낌표 등 모든 문장부호 금지.
  - **발화 다양성 확보:** 의미는 같더라도 어투·표현·문장 구조가 서로 달라야 함.
  - **중복 문장 금지:** 완전히 동일하거나 표현만 일부 다른 문장은 중복으로 간주.
  - **한글 외 문자 사용 금지:** 영문·숫자·기호·이모지·특수문자 금지.
  - — [L1 p7]
- L1 p8 "학습 평가용 Eval-set 제작 및 검수": Eval-set은 학습 데이터와 같은 기준; 학습 데이터와 중복되면 안 됨; **기능별로 20개 정도의 Eval-set 제작**. Sheet columns: **No | 기능명 | LLM Output | Query**. — [L1 p8]
- L1 p9 "실패 사례 분석" principles:
  - 학습 데이터는 모든 실제 발화 유형을 고려해 제작될 수 없어 주기적 재학습 필요.
  - 토크나이저 및 모델은 대소문자·띄어쓰기에 따라 발화를 다르게 취급.
  - 새로운 유형 추가는 학습 데이터 불균형을 야기하므로 **기존 데이터를 대체하는 방식 선호**.
  - 특정 키워드로 예측하는 경향이 강해 학습 데이터 내 키워드 포함 유무가 가장 중요.
  - 비율·증량 여부는 경험적으로 판단.
  - — [L1 p9]
- L1 p10–11 "실패 사례 유형 (예시)", table columns **유형 | 사례 (예시) | 대처 방안 (예시)**:

  | 유형 | 사례 (예시) | 대처 방안 (예시) |
  |---|---|---|
  | 학습 데이터 부재 | "에어컨+켜줘"는 학습, "에어컨+틀어줘"는 미학습 | 대표 키워드 1~2개를 포함하는 발화 추가 |
  | 발화 유형 부재 | 도치 발화 ("아메리카노 내려줘 한 잔만") 미학습 | 의문문·명령문·간접 발화 유형 추가 |
  | STT 오류 | "블라인드"→"브라이드", "조명"→"조연" 매핑 | 일부 샘플 대체 |
  | 지나치게 단조로운 발화 유형 | 데이터 대부분이 길거나 "켜줘/꺼줘" 위주 | 짧은 발화, "켜다/끄다" 없는 발화 추가 |
  | 기획 오류 | "눈부셔"가 블라인드·조명 둘 다에 포함 | 기획 수정으로 데이터 제거·변경 |
  | 데이터 중복 | "날씨 알려줘"가 블라인드·클라우드 둘 다에 포함 | 필수 키워드 포함되도록 수정 (기획 FIX) |

  — [L1 p10–11]
- Related standards in other decks:
  - L2 p16: with_space (공백 포함) 데이터는 **25%만 활용**. 실험적으로 [0, 25, 50, 75, 100]% 중 가장 우수. 많이 쓸수록 공백 없는 데이터 성능 크게 하락. — [L2 p16]
  - L2 p12: 저장된 결과 내 "NaN" 값이 없는지 확인 후 학습에 활용. — [L2 p12]
  - INT p11: 학습/검증 **8:2 분할**. 학습과 검증에 같은 대화나 유사 변형이 섞이지 않게 분리 (누출 방지). 학습용 발화 300~1,000건을 캘리브레이션용으로 표시. 전체 데이터를 넣기 전에 입력·정답 몇 건을 직접 출력해 확인. — [INT p11]
  - INT p15: 실패 사례를 추가 학습에 썼다면 평가 문항에서는 분리. — [INT p15]

### Inferences
- **[INFERENCE]** A mentor checking "data planning" at the midterm would likely look for six things:
  - (a) a Function definition sheet in the L1 p3 column format;
  - (b) a 3-part Function Description per function;
  - (c) per-function counts against the 400/Description target, broken down by 싱글/멀티/커스텀/Parallel/클라우드;
  - (d) spaced-variant share (~25% used in training per L2 p16);
  - (e) 검수 results against the 4 rules;
  - (f) an eval set of about 20 per function with no overlap with training, plus a failure-type analysis using the L1 p10–11 taxonomy.
- **[INFERENCE]** Sightline's queries involve dates and times ("오늘", "3시") and numbers. That conflicts with the "한글 외 문자 사용 금지" rule. The deck should state how numbers are written (e.g., spelled out in Hangul to mimic STT output) or justify the deviation.

### Gaps
- L1 does not say whether "Description당 400개" is a hard requirement or a MaumAI internal guideline. No minimum number of functions is stated.

## 4. What 특강2/3 (and INT) expect to be shown

### Takeaway
Across the lectures the expected story is:
1. pick a vendor-supported 1B model;
2. add `<maum_#>` tokens and a template;
3. build Excel-based train/val data;
4. train (full, LoRA or QLoRA; the team chooses);
5. evaluate in 8-bit with summary.txt and incorrect_results.json, and iterate;
6. convert (GQA→MHA for QCS6490) and quantize (AIMET PTQ W8/A16) with calibration data;
7. port to the board (QNN context binary + Genie, JNI Android app, adb push);
8. connect a VAD→STT→LLM→TTS voice pipeline;
9. report TTFT, tok/s, memory and NPU load, plus an original-vs-quantized quality table.

### Cited Findings
**Before vs after training**
- INT p14: compare base vs trained vs quantized on the same fixed items. — [INT p14]
- INT p13: "최저 학습 loss 만으로 최종 모델을 정하지 않습니다. 검증 문항의 실제 답변을 확인해 과적합과 말투 변화를 함께 봅니다". Record lr, epoch, scheduler, warmup and seed; log train/val loss, throughput and run time; run a small trial training (load → train → save → reload) first. — [INT p13]
- INT p15, 개선 순서:
  - 실패 유형 분류
  - 설정 점검 (템플릿·종료 토큰·입력 길이·대화 이력)
  - 개선 실험: **한 번에 한 조건만 바꾸고 변경 전후 결과를 기록**
  - 최종 모델 선정: 병합·저장 후 다시 추론해 같은 답이 나오는지 확인
  - — [INT p15]
- INT p8: record the model revision, package list, GPU count and run command in one file. — [INT p8]
- INT p12: 방법은 팀이 선택 (전체 파인튜닝 / LoRA / QLoRA). Conversion input must always be a merged fp16/fp32 HF model. — [INT p12]

**8-bit evaluation, summary.txt and incorrect_results.json**
- L2 p19: 평가 시 bitsandbytes로 8bit 로드. Reason: 실제 NPU 모델 weight가 INT8이므로 유사 환경 보장. eos_token_id 를 separator로 지정. — [L2 p19]
- L2 p20: run several model evals in parallel in the background. — [L2 p20]
- L2 p21: use summary.txt to pick the best model and incorrect_results.json to analyse failures and supplement data. — [L2 p21]

**Model choice and conversion (QCS6490)**
- L2 p5: Llama-3.2-1B chosen because it is supported by Qualcomm Genie. — [L2 p5]
- L2 p22: GQA→MHA conversion (`7_GQA_to_MHA.py`), because Genie supports quantization and porting only for MHA. — [L2 p22]
- L2 p23: calibration data from the training data via `9_datasets.py`. Including the Function Description in calibration data drops the sample count and hurts performance. — [L2 p23]

**Quantization before and after**
- L3 p4: AIMET PTQ, weights int8 and activations int16; calibration dataset needed; tag/date/seed metadata for version control (e.g. IoT-MnD-{TAG}-{EXPORTED_DATE}). — [L3 p4]
- L3 p5–7: ONNX serialization → QNN context binary (`onnx_to_qnn_ctx_bin.sh`) → run on QCS6490 Genie. Three files are needed: Context Binary, Tokenizer, HTP backend config. — [L3 p5–7]
- L3 p2 environment: Ubuntu 22.04, GPU ≥40GB, disk ≥128GB, CUDA 12.2, Python 3.10.15, PyTorch 2.1.2. — [L3 p2]
- INT p20, p32: the original-vs-quantized comparison table is mandatory ("반드시"). — [INT p20, p32]
- INT p22, p25: calibration uses 300~1,000 real utterances in the same chat template. "수보다 다양성"; 생성된 target 은 눈으로 검수 (head 10 + random 10). — [INT p22, p25]

**Latency and performance**
- INT p32 metrics: TTFT, tokens/s, memory, NPU load. 10~15 tok/s 이상이면 사람이 읽는 속도 이상. — [INT p32]
- INT p28: clock fixing is "측정 전 필수". Temperature (throttling), `free -m` and `htop` are also listed. — [INT p28]
- L3 p24: TTS generates sentence by sentence "latency를 줄이기 위해". INT p37 likewise: 문장마다 TTS → 첫 음성까지 지연 최소화. — [L3 p24; INT p37]

**Board demo**
- L3 p8: the reference demo is a "음성 기반 Home IoT 제어 솔루션". An Android (Kotlin) app serves the AI model and the frontend simulates in three.js. — [L3 p8]
- INT p16: demo videos of the trained and quantized model running on the board. — [INT p16]
- L3 p25–31: adb push of `kvcache_1_of_1.serialized.bin`, `tokenizer.json`, `llama32-1b-htp.json` and `htp_backend_ext_config.json` to `/data/local/tmp/model/korean`. — [L3 p25–31]
- INT p27: md5sum integrity check after transfer. — [INT p27]

**Agent and voice pipeline**
- L3 p9–17: JNI three layers (LlmClient.java → native-lib.cpp → main.cpp on Genie Dialog). `ConversationService.kt` runs the agent logic and initializes STT, TTS and LLM. The prompt is "<|im_start|>Below is the query from the users, please choose the correct function and generate the parameters to call the function. Query: ${stt 입력 텍스트} Response:". — [L3 p9–17]
- L3 p18–24: sherpa-onnx VAD (silero, numThreads 1, cpu), STT (SenseVoice, numThreads 4, cpu) and TTS (VITS). — [L3 p18–24]
- L1 p5: the Agent generates 모범 발화 per special token. — [L1 p5]
- INT p31, p34: serving option B is a FastAPI OpenAI-compatible server, described as "대부분의 팀 데모". The pipeline is 마이크 → VAD → STT → LLM(NPU) → TTS → 스피커. — [INT p31, p34]
- INT p38: ignore mic input during playback (echo prevention). — [INT p38]

### Inferences
- **[INFERENCE]** Team 7-7 is in Section 7 (QCS6490), so the binding toolchain is L2/L3 (Genie, QNN, AIMET, JNI, adb). INT is an RK3588/Orange Pi deck (INT p1, p8, p21). Its *evaluation methodology* (p14, p32) is still the clearest stated standard, but its RKLLM steps do not apply to 7-7.
- **[INFERENCE]** A midterm deck aligned with these lectures would show:
  - (1) the function spec and dataset stats;
  - (2) base vs LoRA-trained accuracy (8-bit eval, summary.txt per category);
  - (3) the incorrect_results failure analysis mapped to the L1 failure types;
  - (4) a status for GQA→MHA, AIMET PTQ and Genie on the board, with a plan if not done;
  - (5) the voice pipeline architecture;
  - (6) planned latency metrics (TTFT, tok/s, memory) and the original-vs-quantized table template.

### Gaps
- Neither L2 nor L3 states how quantized-model quality should be reported on QCS6490 (no QCS6490 equivalent of INT p32). No latency targets are given for QCS6490.
- The L3 p8 Home IoT demo is a reference demo, not a stated requirement for teams.

## 5. Kickoff deck: team 7-7 mission, key features and shared principles

### Takeaway
Team 7-7 멋쟁이토마토 (5 members, leader 조윤지) presented "시설 관리업체용 대화형 AI 관제 서비스". The mission is CCTV anomaly detection by AI plus voice queries of incident status and action tracking. All teams share the on-device principles Privacy by Default, Low Latency on Site and Zero API Cost.

### Cited Findings
- Section 7 roster row: 7-7 멋쟁이토마토, 팀장 조윤지. Project "시설 관리 대화형 AI 관제" (sub: "CCTV 이상 상황 음성 질의·조치"). One-line goal: "이상 상황 자동 감지 · 음성 질의로 사건 조회". 5 members. Hardware: **Qualcomm QCS6490**. — [KICK p7]
- Team page:
  - Subtitle: "시설 관리업체용 대화형 AI 관제 서비스".
  - **Mission · 목표:** "CCTV 영상의 이상 상황을 AI가 감지하고, 관리자가 음성으로 사건 현황을 조회하고 조치 상태까지 관리합니다." Tag "Vision anomaly + Voice Q&A".
  - **Key Features · 핵심 기능:**
    - (1) 이상 상황(침입·쓰러짐·군집 등) AI 감지, 사건 정보 저장;
    - (2) SUDA 음성 질의응답 — 자연어로 사건 조회;
    - (3) 담당자 배정·조치 상태 관리, 위험도 우선 대시보드;
    - (4) 이상상황 분류 모델 + 관제 대시보드 웹앱.
  - **Audience · 타깃:** 시설 관리·보안업체 (다중 CCTV 확인 시간 절감, 초기 대응 가속); 상가·캠퍼스·물류센터 (현장 관리 인력 보강, 음성 조회의 선점 영역).
  - **Team members:**
    - 조윤지 (팀장; 기획·백엔드·일정)
    - 유상완 (이상상황 데이터·DB·백엔드)
    - 진성원 (대시보드 UI·UX)
    - 허현 (대시보드·음성AI 연동)
    - 홍주영 (SUDA 음성 인식·응답 AI)
  - — [KICK p14]
- Shared principle card "온디바이스 AI 원칙": "**민감 데이터는 기기 안에, 빠른 응답은 현장에서.** 모든 팀이 이 약속 위에서 출발합니다." The three principles are **Privacy by Default · Low Latency on Site · Zero API Cost**. — [KICK p2]
- QCS6490 kit description: "외부 네트워크 없이 작동합니다". — [KICK p2]

### Inferences
- **[INFERENCE]** Mentors and the professor are likely to check the midterm against the four stated key features and the three principles. Concretely: does video and voice stay on device or on the local PC, is there zero cloud API use, and is latency measured on site?
- **[INFERENCE]** The midterm deck should reconcile any scope change since the kickoff. The kickoff promised "SUDA 음성 질의응답" and an "이상상황 분류 모델"; the repo now has a fine-tuned function-call LLM (commit d4dc008) and possibly different vision models. The deck should say how the current architecture maps to these four features.
- **[INFERENCE]** Cloud-based data augmentation, which L1 p6 recommends via "cloud llm을 활용해 증량", happens offline and does not violate Zero API Cost at runtime. Note this explicitly if asked.

### Gaps
- The kickoff deck has no team-specific acceptance criteria or KPIs for 7-7 (no target detection accuracy or response time).
- What "SUDA" integration concretely requires is not defined in these files.

## 6. Verification of the team's earlier summary (PLAN)

### Takeaway
PLAN (`C:\piaspace\docs\LLM_LECTURE_PLAN.md`) is accurate on the points it covers. It omits 특강1 entirely (data spec, 400/Description, ~20 eval per function, 검수 rules, failure taxonomy) and the kickoff deck (milestones, Week 3/9/13 mentoring, principles).

### Cited Findings
- PLAN says "마감일, 제출물, 수업 평가 기준은 세 자료 어디에도 없습니다". This is correct for L2, L3 and INT, but the kickoff deck does give the milestones and mentoring weeks. — [KICK p2–3]
- PLAN's citations for the 0/1/2 rubric (③ p14), the core table (③ p32), the 8:2 split (③ p11), 300~1,000 calibration samples (③ p22, p25), "방법은 팀이 선택" (③ p12) and the vendor-SDK requirement (③ p24) all match INT. — [INT p11, p12, p14, p22, p24, p25, p32]
- PLAN's "① p16 띄어쓰기 변형" matches L2 p16 (with_space 25%). PLAN does not mention the 25% ratio. — [L2 p16]
- PLAN lists faster-whisper → SenseVoice "(③ p35)". INT p35 is the RK3588 voice setup; the QCS6490 equivalent is L3 p21. — [INT p35; L3 p21]

### Inferences
- **[INFERENCE]** PLAN's statement that only the LLM is in lecture scope (vision models are not retrained) is consistent with the lecture contents. However, the kickoff Key Features list an "이상상황 분류 모델" as a team deliverable [KICK p14], so the vision side is still part of what the team committed to.

### Gaps
- None beyond those noted above.
