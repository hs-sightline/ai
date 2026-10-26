# Public Korean tech/AI decks: architecture, model-performance, before→after and roadmap slides (for the Sightline midterm redesign)

Scope note: I looked at the slide images myself. Public pages were downloaded with curl, PDFs were rendered with PyMuPDF, contact sheets were built with PIL, and every image was opened in an image viewer. Local copies are in
`C:/Users/SAMSUNG/AppData/Local/Temp/claude/C--piaspace/c85d7154-0f92-4627-b253-af6f18e8d3e8/scratchpad/design_refs/tech-decks/` (each file is named below).
I viewed 12 decks, about 230 slide images in total. Hex values are pixel samples from the images unless they are marked "est." (visual estimate). Font names come from embedded PDF font tables when available. For raster-only Kmong images the font is a visual guess and is marked as an inference.

## Q1. Which references could be accessed, and what are they?

### Takeaway
I could access 6 Kmong designer portfolios (one is the top seller "유별난PPT": 5.0 rating, 330 reviews, 405 sales), 2 listed Korean AI companies' IR decks (마음AI, which is the mentor's company, and 솔트룩스), 3 Korean AI tech-talk decks on Speaker Deck, and 1 university/bootcamp final-project deck (NAVER boostcamp AI Tech). Soomgo pro portfolios and Behance were not reachable without a browser.

### Cited Findings
- **R1 · Medical-device IR pitch deck (Kmong portfolio, Jan 2026).** The listing describes it as "메디컬 디바이스 IR 피치덱 · 임상 지표 시각화 · FDA/성장 로드맵 · 파스텔 레드". There are 11 images, all intentionally blurred by the designer, so the layout is readable but the text is not. Files: `km242866/*.jpg`, `sheet_km242866_a.jpg`, `km242866/UrfV91770036108.jpg` — [Kmong portfolio 242866](https://kmong.com/portfolio/view/242866)
- **R2 · "유별난PPT" gig (top seller).** The listing reads "PPT | 평점 5.0 (330개 리뷰) | 30,000원부터 | 405건 판매 | 포트폴리오 16개". Its mockups include an **AI 언어재활 플랫폼 (언어발전소) IR deck** in blue, an "IT 회사소개서" in teal and navy, and a dark-navy 제안서. Files: `km334236/*`, `crop_km334236_ai_rehab_top.jpg`, `crop_km334236_ai_rehab_bot.jpg`, `crop_km334236_it_company.jpg`, `sheet_km334236_*.jpg` — [Kmong gig 334236](https://kmong.com/gig/334236)
- **R3 · Food-tech IR pitch deck by "Project Studio" (Sep 2025).** The listing reads "IR 피치덱 · 시장그래프·문제정의·제품 소개 · 파란 톤 인포그래픽". There are 4 sharp images. Files: `km214673/*`, `sheet_km214673.jpg`, `km214673_tOCsy_small.jpg` — [Kmong portfolio 214673](https://kmong.com/portfolio/view/214673)
- **R4 · WAUG 2023 IR (mobile travel service).** The listing reads "화이트 미니멀 레이아웃 · 핑크 포인트 · 모바일 서비스 투자자료". The images are blurred except the cover. File: `km168350/U11sf1736846230.jpg` — [Kmong portfolio 168350](https://kmong.com/portfolio/view/168350)
- **R5 · AI-consulting company IR (Sep 2025).** The listing reads "네이비-노랑 포인트 · 3D 테크 비주얼". File: `km216356/*` — [Kmong portfolio 216356](https://kmong.com/portfolio/view/216356)
- **R6 · Concept app-introduction deck, Banksalad concept (Jul 2024).** The listing reads "초록 그라데이션 · 기기 목업". File: `km157030/*` — [Kmong portfolio 157030](https://kmong.com/portfolio/view/157030)
- **R7 · 마음AI IR "Enterprise AI Platform 마음AI의 혁신과 성장" (2023-12-05).** 43 pages, 720×405 pt. This is the mentor company's own investor deck. Files: `maumai/p01–p43.png`, `sheet_maumai_1..3.jpg` — [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf)
- **R8 · 솔트룩스 "CEO 간담회" (FY25.3Q, KIND disclosure).** 38 pages, including the LUXIA LLM 3 benchmark, an IPO roadmap and architecture slides. Files: `saltlux/p01–p38.png`, `sheet_saltlux_1..2.jpg`, `sheet_saltlux_hi.jpg` — [Saltlux IR PDF on KIND](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- **R9 · "RAG 아키텍처 – 개념부터 구현까지".** AWS Startups, AWS Unicorn Day Seoul, 2024-03-20. 48 slides viewed. Files: `sd_rag/*.jpg`, `sheet_sd_rag_1..2.jpg` — [Speaker Deck ksmin23](https://speakerdeck.com/ksmin23/rag-akitegceo-gaenyeombuteo-guhyeonggaji)
- **R10 · "GPU 클라우드 환경에서의 회복탄력적 AI 운영".** Lablup at kt cloud summit, 26 slides. Files: `sd_gpu/*.jpg`, `sheet_sd_gpu.jpg` — [Speaker Deck inureyes](https://speakerdeck.com/inureyes/resilient-ai-gpu-cloud-strategies)
- **R11 · "음성 뉴비의 Whisper Fine-tuning 해보기".** lab | up > /conf/3, 30 slides. Files: `sd_whisper/*.jpg`, `sheet_sd_whisper.jpg` — [Speaker Deck lablup](https://speakerdeck.com/lablup/eumseong-nyubiyi-whisper-fine-tuning-haebogi-coeseongceol)
- **R12 · NAVER boostcamp AI Tech 3기 final project "산타백준"** (personalized coding-problem recommender: model comparison, service architecture, MLOps). 43 pages. Files: `bc_santa/*.png`, `sheet_bc_santa*.jpg` — [GitHub boostcampaitech3/final-project-level3-recsys-05](https://github.com/boostcampaitech3/final-project-level3-recsys-05)
- **Soomgo.** The "PPT 제작" price page is publicly reachable and shows min 10,000원, avg 50,000원 and max 500,000원 per project. The images on that page are generic category stock photos, not pros' slide work (I checked 21 of them, `sheet_soomgo.jpg`) — [Soomgo PPT 제작 가격](https://soomgo.com/prices/PPT-%EC%A0%9C%EC%9E%91)

### Inferences
- The best sources for "AI architecture + model metrics" slides were listed-company IR decks (R7, R8) and tech talks (R9, R10). The best sources for "premium look" were Kmong designer portfolios (R1–R3). Sightline needs both: the information density of R7/R8 with the visual system of R2/R3.
- R7 is 마음AI's own investor deck. It shows what the mentor sees as normal: Malgun Gothic, dense text, color coding per product line. A cleaner deck will stand out, but the mentor is used to information-rich architecture slides, so diagrams should not be simplified into vagueness.

### Gaps
- Soomgo pro profile and portfolio pages: the keyword search URL returned unrelated (cleaning) pros, and I did not find PPT-designer profile URLs through search. No Soomgo slide work was viewed.
- Behance returned a 453-byte JS challenge page to curl, so Korean AI IR decks there could not be viewed. Search snippets mention "Sionic AI | Enterprise AI-Native Solution IR PitchDeck" and "GENDATA | IR Pitch Deck" projects, but I did not see them.
- I found no university 공모전/캡스톤 award deck with a polished design as a downloadable PDF. Seoultech ITM and Inje list award PPTs, but those are board attachments I did not open. R12 (boostcamp) is the only student-team deck in this set.
- R1 and R4 images are deliberately blurred by the designers, so their copy, exact type sizes and fonts cannot be read.

## Q2. How do premium decks render system architecture and pipeline flows?

### Takeaway
Strong architecture slides use (a) container groups with solid header bars that name each tier, (b) numbered circular step badges on the arrows, (c) one accent color reserved for "our component", and (d) the same diagram repeated with one highlighted region per slide. Weak ones use black 1px boxes with equal visual weight everywhere.

### Cited Findings
- 마음AI "AICC – 인공지능 콜센터" (p25) uses three column containers with solid blue header bars (`Contact Channel | AI Contact Center | AI Contact Center/Management`, blue ≈ #1870B8). Light-blue-outlined inner boxes group the modules (STT/TTS, QA bots). Line icons are in one blue. Solid-filled rounded "pill" labels (음성봇, 챗봇, 상담 지원봇, TA) mark the AI components. Solid arrows show live flows and dashed arrows show alternate/hand-off flows. Above the diagram is a bold one-line claim plus a 4-line paragraph. File `maumai/p25.png` — [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf)
- The AWS RAG deck draws the RAG flow with white line icons on a dark slate background (≈#232F3E est.), with **numbered circle badges (1, 2, 3, 4) placed on the arrows** (Query → Search Relevant Information → Prompt+Query+Enhanced Context → Generated Text Response). A dashed purple outline groups the retrieval sub-system, and a single accent color (magenta/purple) labels "Enhanced Context". The same diagram is reused on slides 7, 8 and 19 with different parts highlighted or annotated, which builds the explanation progressively. Files `sd_rag/s07.jpg`, `s08.jpg`; second sheet #19 — [Speaker Deck RAG 아키텍처](https://speakerdeck.com/ksmin23/rag-akitegceo-gaenyeombuteo-guhyeonggaji)
- The AWS RAG deck's embedding pipeline (Audio/Text/Image → Embedding model → Vector embeddings → Vector DB) is a strict left-to-right row with a gray outlined input group, line icons, and one colored element (cyan vector bars) carrying the key concept. Second sheet #16–18 — [Speaker Deck RAG 아키텍처](https://speakerdeck.com/ksmin23/rag-akitegceo-gaenyeombuteo-guhyeonggaji)
- The boostcamp "산타백준" deck shows the service architecture as a full-slide raster diagram with tool logos (Airflow, BigQuery, MLflow, FastAPI, Spring). "모델 API 서버 아키텍처" uses black 1px square-cornered containers (Backend → Crawling → Preprocessing → Candidate → Ranking → User) with thick black arrows and a bracketed caption "[모델 API 서버 아키텍처]" under the figure. The "사용자 요청 흐름" slides repeat one flow diagram and **draw a red rectangle around the current step** on each repeat (pp. 31, 33, 35), alternating with demo-video slides. Files `bc_santa/hi_p24.png`, `sheet_bc_santa_2.jpg` — [GitHub boostcamp final project](https://github.com/boostcampaitech3/final-project-level3-recsys-05)
- The Saltlux ontology-platform slide (p15) uses a layered "stack" architecture. A pill title bar ("솔트룩스 파운드리 : 온톨로지 플랫폼") sits on a dark panel, with color-filled tiers (green and yellow) containing small white module chips, and a side column for admin tools. Product screenshots on the right carry green pill labels ("관리도구", "시각화"), and three bullet takeaways sit at the bottom. File `saltlux/hi_p15.png` — [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- The 유별난PPT AI-language-rehab IR draws a process as "STEP 01 → STEP 02": circular icon badges, each wrapped by a partial gradient arc in navy→cyan, a small down-arrow between steps, and one bold line of copy per step ("담당 언어재활사가 선별한 커리큘럼" → "AI 추천 코스웨어로 고도화 예정"). Patient-app and therapist-app screenshots in device frames sit beside it, labeled with small blue square-arrow tags ("환자용", "재활사용"). File `crop_km334236_ai_rehab_bot.jpg` — [Kmong gig 334236](https://kmong.com/gig/334236)
- The same deck draws a problem chain as outlined blue pills joined by "+" ending in a solid navy pill: "증가하는 언어재활 수요 + 반면 부족한 치료 기회 ➜ 심각한 수급 불균형 야기". Demand is shown as a formula row of boxes with "×" operators (환자 수 × 1명당 치료 횟수 × 기간 = 연간 필요 치료 횟수 3,750만회). File `crop_km334236_ai_rehab_top.jpg` — [Kmong gig 334236](https://kmong.com/gig/334236)
- The Lablup GPU deck keeps architecture to neon line-icon illustrations (cyan/magenta strokes on black). Each slide carries a white label chip "문제점" or "해결책" before the title, followed by dense bullets. File `sheet_sd_gpu.jpg` — [Speaker Deck resilient-ai](https://speakerdeck.com/inureyes/resilient-ai-gpu-cloud-strategies)

### Inferences
- For Sightline (voice → STT → fine-tuned small LLM → function-call JSON → CCTV app action), the strongest transferable patterns are:
  1. A left-to-right pipeline with numbered badges ①–⑤ on the arrows.
  2. Tier containers with solid header bars (e.g., "Mobile App", "Analysis Server (PC)", "Fine-tuned sLLM").
  3. Our fine-tuned model drawn as the only accent-filled block, with everything else in gray outline.
  4. Re-use of the same diagram on later slides with one highlighted region, instead of a red rectangle.
- The R12 red-box walkthrough works for narrative but reads as student-level because of black 1px boxes and default red. An accent-colored glow or tint over the active step achieves the same thing.
- A sample JSON function call shown as a code card next to the diagram (like the AWS deck's `invoke_model()` code panels with yellow arrow markers) would make the "voice → function call" idea concrete.

### Gaps
- None of the Kmong designer portfolios I could view contained a software system-architecture diagram. Designer portfolios lean to market, problem and solution slides. For architecture, the evidence comes from corporate and tech-talk decks.

## Q3. How do they render model-performance results, metric comparisons and before→after?

### Takeaway
Premium decks always make "ours" visually unique: accent color against gray competitors, a frame or outline around our column, checkmarks on wins, and a callout (curved arrow, circle badge, speech bubble) pointing at the hero number. Student decks list numbers in a plain table without emphasis.

### Cited Findings
- Saltlux "LUXIA LLM 3" benchmark slide: a dark table split into category row-groups ("Chat": MT-Bench 80.6, LogicKor 94.5, BiGGen-Bench 80.5; "Agentic": IFEval 82.3, Ko-IFEval 70.5, LongRAG 56.8, RAGEval 91.9, Ko-RAGEval 87.5, FunctionChat-Bench 87.6). **The model's value column is framed by a bright blue outline box with cyan numerals**, wins carry a ✓ checkmark, and the release date sits in tiny gray text under the table. The left half is the hero: wordmark "LUXIA LLM 3", three numbered capability notes, and "Hugging Face 누적 다운로드 45만회 1위" with a large green "1위". File `saltlux/hi_p13.png` — [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- Note for Sightline: Saltlux reports **FunctionChat-Bench** (a Korean function-calling benchmark) as a headline metric. This is directly analogous to Sightline's voice→function-call accuracy. Same source — [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- Saltlux before→after market bar (p6): a gray "2024년 $8.7 billion" bar next to a tall green-gradient "2035(추정) $20.9 billion" bar. A thin diagonal arrow links the bar tops, with a green circle badge "CAGR 8.3%" on it and a green speech-bubble card "24년 대비 140% 증가예상". The whole chart sits on a white rounded card over a dark photo background. File `saltlux/hi_p6.png` — [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- Saltlux IPO slide (p23): vertical-gradient bars (blue→cyan for revenue, green for operating profit), value labels on top, no y-axis, a yellow circle badge "CAGR 16.4%" placed at the end of a thin trend line. File `saltlux/hi_p23.png` — same source
- Medical-device IR (R1): a "10년 누적 파열/구형구축률" comparison bar chart. Our product's bar is pastel-red (≈#E88080) and short; competitor bars are gray gradients. **A thick curved red arrow sweeps from a callout box down to our value (3.7%, 6.6%)**, and the value label is in red. File `km242866/dYria1770036107.jpg` — [Kmong portfolio 242866](https://kmong.com/portfolio/view/242866)
- R1 also shows clinical KPIs as three overlapping translucent circles ("502명 / 10년 / 94%+"), each a bold number with a tiny label, placed on a "Study Start → 2014 Approval → 10 Years" axis. It shows the investment ask as a big gray "USD 10M" block next to a donut chart of fund use. Files `km242866/UrfV91770036108.jpg`, `cA0oy1770036107.jpg` — [Kmong portfolio 242866](https://kmong.com/portfolio/view/242866)
- Food-tech IR (R3) "Technology" slide: a "기존 건조 닭가슴살 파우더 vs SB" comparison as paired bars, ours in solid blue (≈#4880F8) and the baseline in gray. The market slide uses a two-series line chart (accent blue ≈#4880F8 and navy ≈#203868) with white-filled round markers, values printed at each point, no y-axis and faint gridlines. A "»" chevron leads from the evidence chart to three conclusion cards. Files `km214673/ELaQX1757919642.png`, `km214673_tOCsy_small.jpg` — [Kmong portfolio 214673](https://kmong.com/portfolio/view/214673)
- AI-rehab IR (R2): a past-vs-future bar pair (gray "약 12만 건" → blue "약 35만 건") with a cyan-ringed circle badge "192% 증가". TAM/SAM/SOM is drawn as three nested circles in blue shades (5.7조 → 0.9조 → 0.4조). The lead sentence highlights its numbers in blue ("연간 12만건의 뇌졸중 발생 환자 중 65%는 언어장애 동반"). File `crop_km334236_ai_rehab_top.jpg` — [Kmong gig 334236](https://kmong.com/gig/334236)
- boostcamp R12 "모델 개요" table: a dark-gray header row (No | 모델명 | 특징 | 사용 데이터 | 검증 방법 | HIT@10). The best value (EASE 0.5495) is **not highlighted**, and one cell is "X". Learning curves are default matplotlib line charts pasted in, and a gray rounded "➡ 결론" banner sits at the bottom of each model slide. Files `bc_santa/hi_p13.png`, `sheet_bc_santa.jpg` #21 — [GitHub boostcamp final project](https://github.com/boostcampaitech3/final-project-level3-recsys-05)
- The Whisper fine-tuning talk (R11) shows STT outputs as raw side-by-side text tables (GT / Model 1 / Model 2) and as quoted Reference vs. Naver Clova prediction. Large single-sentence slides deliver the conclusion ("근데 그 부족함을 LLM이 해결", "소음이 심한곳에서도 잘되요?"). File `sheet_sd_whisper.jpg` — [Speaker Deck lablup Whisper](https://speakerdeck.com/lablup/eumseong-nyubiyi-whisper-fine-tuning-haebogi-coeseongceol)

### Inferences
- For Sightline's base-vs-LoRA results, the premium recipe is: baseline bars in gray (#C9CED6 range), the fine-tuned bar in the accent color, a delta badge ("+xx%p") on a thin connecting arrow, and the exact value printed on top. No y-axis, and the source/eval-set note in 12–14px gray under the chart.
- For multi-metric results (function-name accuracy, argument exact-match, JSON validity, latency), use a Saltlux-style table with category row-groups, the fine-tuned column framed by an accent outline, and ✓ on wins. Avoid an R12-style unemphasized table.
- A before→after example of one real utterance (voice text → wrong/no call vs. correct JSON call) in two cards, gray "Before" and accent "After", mirrors R11's GT-vs-prediction comparisons but in a cleaner form.

### Gaps
- None of the viewed decks showed a confusion matrix or a per-class error breakdown, so I have no Korean premium reference for that chart type.

## Q4. How do they render tables?

### Takeaway
Premium tables are borderless or hairline-ruled, with a tinted or dark header, grouped row labels, and one emphasized column. Amateur tables use Office defaults with full grids and a black or dark-gray header.

### Cited Findings
- Saltlux benchmark table: dark rows with thin dividers, merged category cells ("Chat", "Agentic") in a darker tone, metric names in small white text with sub-captions ("strict prompt", "in-house"), and the value column outlined in blue. File `saltlux/hi_p13.png` — [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- AI-consulting IR (R5) scenario tables: a bold yellow-underlined section label ("| Conservative Scenario", "| Aggressive Scenario"), thin white horizontal rules only, and years as columns, on a dark navy photo slide. On light slides, small yellow and navy filled header chips label the two scenario columns. File `km216356/Qft9J1758640663.jpg` — [Kmong portfolio 216356](https://kmong.com/portfolio/view/216356)
- 마음AI customer/project tables (pp. 18, 19, 28): a red or blue solid header row, white body with thin gray rules, and outlined pill labels on the left ("진행 프로젝트", "진행 예정 프로젝트") grouping two stacked tables. Dense, 8–9 pt text. Files `sheet_maumai_2.jpg` #2, #3, #12 — [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf)
- 유별난PPT "IT 회사소개서" (teal): a two-column comparison in which each table has a tall dark-gray vertical label block on the left and rows ruled with teal hairlines. File `crop_km334236_it_company.jpg` — [Kmong gig 334236](https://kmong.com/gig/334236)
- boostcamp R12: full-grid table, dark-gray (#545454 area) header with white bold text, centered cells, no emphasis on the best row. File `bc_santa/hi_p13.png` — [GitHub boostcamp final project](https://github.com/boostcampaitech3/final-project-level3-recsys-05)

### Inferences
- Sightline's dataset/eval tables should use horizontal hairlines only (#E3E8EF), a light-tint header (#F1F5F9) with 600-weight text, numerals right-aligned in tabular figures, and the "fine-tuned" column filled or outlined in the accent at about 8% tint.

### Gaps
- Font numerals (tabular vs. proportional) could not be verified from raster images.

## Q5. How do they render timelines, roadmaps and milestones?

### Takeaway
There are three recurring forms: (1) a horizontal line with circular nodes, callout boxes above and bullets below; (2) a row of outlined phase boxes with solid date chips underneath, ending in an arrowhead; (3) a two-tier staircase of short-term and long-term tables. The current or next milestone is distinguished by fill or color.

### Cited Findings
- Saltlux IPO roadmap (p23): six dark rounded rectangles with white 2px outlines (기술평가 준비 → Pre-IPO → 본기평 신청 → 예비심사 신청 → 증권신고서 제출 → 공모 및 상장) on a thin connector line that ends in a white arrowhead. Each has a **solid blue date chip** underneath ("2025년 3~11월" … "2026년 9월"). "Pre-IPO" is set in yellow text to mark the current stage. File `saltlux/hi_p23.png` — [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- 마음AI milestones (WoRV p14, Orchestra p23): a horizontal axis labelled at the left ("2024 WoRV Biz Milestone") and right ("2025"), with three ring nodes. Solid rounded callout boxes with a downward pointer sit above (teal for WoRV, orange for Orchestra) and short bullet lists below. Files `sheet_maumai_1.jpg` #14, `sheet_maumai_2.jpg` #7 — [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf)
- Medical-device IR (R1) "Traction & Milestones": four large outlined circles (pastel-red stroke) on stems above a single horizontal line. Years (2014, 2024, Current) are red and bold under the line, and a "10 Years" span bracket sits between 2014 and 2024. File `km242866/8o67g1770036107.jpg` — [Kmong portfolio 242866](https://kmong.com/portfolio/view/242866)
- R1 "Business Model" uses a rising pastel-red area curve across the slide as the background of three phase columns (Phase1 Core Revenue → Phase2 Expansion Revenue → Phase3 Scale-up) with dots on the curve. File `km242866/7nfK91770036107.jpg` — same source
- AI-consulting IR (R5) "로드맵 (Roadmap)": two stepped panels, "단기로드맵 2025년" (lower) and "장기로드맵 2026Q1~2028H1" (raised), each with a navy header band and date-labelled rows. File `km216356/Qft9J1758640663.jpg` — [Kmong portfolio 216356](https://kmong.com/portfolio/view/216356)
- boostcamp R12 uses the timeline form for its agenda: a horizontal rule with blue dots, and section names (Introduction / Model / Product Serving / Result / Appendix) alternating above and below with sub-items. Its "후속 개발" is a list of gray "#TODO n" bars with 목적 및 기대효과 bullets. File `sheet_bc_santa.jpg` #2, `sheet_bc_santa_2.jpg` #7–8 — [GitHub boostcamp final project](https://github.com/boostcampaitech3/final-project-level3-recsys-05)

### Inferences
- For a midterm deck, the roadmap should mark Done / Now / Next: filled accent nodes for completed work (dataset, LoRA fine-tune, PR #1 merge), a ring node with a "NOW · 중간발표" chip, and gray outlined nodes for remaining work up to the final presentation. Put date chips under the nodes (the Saltlux pattern), and use at most one line of copy per node.
- The R12 "agenda as timeline" idea can double as a progress indicator if repeated small at the top of section dividers.

### Gaps
- No viewed deck used a Gantt-style chart. Korean premium Gantt references were not found in this set.

## Q6. Global visual system: cover, section numbering, grid, fonts, type scale, palettes, cards, icons, footer, density

### Takeaway
The 2025–26 Kmong IR look for tech startups is: off-white or white background, one saturated accent (most often royal blue #1D5BD8–#4880F8), navy for secondary text and data, a section chip "01 + English label" above a 2-line message headline with the key phrase in the accent, logo top-right, tiny source footnotes, and soft white cards with hairline borders. Corporate AI IR decks (R7, R8) are denser and use Malgun Gothic, NanumSquare and S-Core Dream.

### Cited Findings
- **Header system, R3:** a small filled blue rounded chip with "01" plus an English label in blue ("Market trend", "Problem", "Solution", "Technology", "Scale up") at top-left. Below it sits a 2-line bold headline, line 1 in near-black and **line 2 (the key phrase) in accent blue** ("단백질, 운동 보조제를 넘어 / 이너뷰티·프리미엄 식품까지 확산"). The client logo is at top-right. A tiny gray source note ("출처: …") sits at bottom-left. Measured accent ≈ #4070E0–#4880F8, secondary navy ≈ #203868. Left margin ≈ 5.6% of width (≈107 px at 1920). File `km214673/ELaQX1757919642.png` — [Kmong portfolio 214673](https://kmong.com/portfolio/view/214673)
- **Header system, R2:** a filled blue square numeral ("01") plus a bold section title ("시장 현황"), with the brand logo at top-right. Full-width banner pills in royal blue (≈#1D5BD8) are linked by "+" circle connectors. Check-circle icons mark sub-points. Page number is at bottom-right, footnotes at bottom-left. File `crop_km334236_ai_rehab_top.jpg` — [Kmong gig 334236](https://kmong.com/gig/334236)
- **Header system, R1:** a tiny bilingual breadcrumb ("투자 소개 (Company Overview)") over a full-width hairline rule, with the logo at the right end of the rule. Below are a bold headline and a one-line gray sub-copy. The background is warm off-white (≈#F9F9F9–#FAFAFA). File `sheet_km242866_a.jpg` — [Kmong portfolio 242866](https://kmong.com/portfolio/view/242866)
- **Header system, R5:** a tiny breadcrumb plus a black chip with the company name, a large light-gray numeral ("06", "12", "15") next to a bold bilingual title ("온라인 생태계 (Digital Ecosystem)"), and the logo at top-right. Accent pair: navy ≈ #384F7C and yellow ≈ #E8C868. File `km216356/Qft9J1758640663.jpg` — [Kmong portfolio 216356](https://kmong.com/portfolio/view/216356)
- **Header system, R8:** a numbered breadcrumb ("2. 주요성과-기술 / 루시아 3 - 추론과 VLM 강화") at top-left on a darker top band, an event and logo lockup ("솔트룩스 CEO 간담회 / Saltlux" in green) at top-right, and a centered cyan message sub-headline under the band. File `sheet_saltlux_hi.jpg` — [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- **Covers:**
  - R3: solid royal-blue full-bleed (≈#2964C0) with a duotone product photo bleeding off the right edge, a small sub-tagline above a large bold product name, and logo plus copyright at bottom-left.
  - R4 (WAUG): off-white (#F2F2F2), the logo at left, "2023 INVESTORS RELATIONS" at right, and a magenta bar (est. #E0186E) on the bottom edge.
  - R5: a dark 3D render of chrome "AI" letters on a circuit grid, "Save the Job…" tagline, "컨벤져스 IR", and a blue date pill.
  - R12: navy (#1B2137) with faint line-art, hashtags as subtitle, and team name.
  - R8: black with a green particle network.
  - Files `km214673/elMaW1757919612.jpg`, `km168350/U11sf1736846230.jpg`, `km216356/Qft9J1758640663.jpg`, `bc_santa/p01.png` — [Kmong 214673](https://kmong.com/portfolio/view/214673), [Kmong 168350](https://kmong.com/portfolio/view/168350), [Kmong 216356](https://kmong.com/portfolio/view/216356), [boostcamp](https://github.com/boostcampaitech3/final-project-level3-recsys-05)
- **Section dividers:**
  - R2: a full-bleed photo on the top two-thirds, a white band below with a blue vertical bar at left, a huge thin blue numeral "03", a bold title "사업화 전략 (Scale-up)", numbered sub-items (❶ 주요 성과 ❷ Scale-up), and a light-blue wordmark at right.
  - R12: just "Introduction." / "Model." / "Product Serving." / "Result." in navy bold with a period.
  - R7: the product icon and name over a hairline, then a big centered statement ("완전 자율주행 AI 시장에 본격 뛰어 들었습니다").
  - R8: "2.주요성과 / 사업&기술" on a dark particle background.
  - Files `crop_km334236_ai_rehab_bot.jpg`, `sheet_bc_santa.jpg`, `sheet_maumai_1.jpg` #9, #15 — [Kmong gig 334236](https://kmong.com/gig/334236), [boostcamp](https://github.com/boostcampaitech3/final-project-level3-recsys-05), [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf)
- **Cards:** R3 uses white cards on a #FBFBFB page with a 1px light border (≈#E5E8EE est.), about 12–16 px radius and almost no shadow. Above each card group is an **outlined pill header** (blue 1px border, blue centered text, e.g., "이너뷰티, 단백질 시장 18'대비 약 5배 성장"). Each card holds a 3D emoji-style icon, a blue bold line and a gray "→ consequence" line. File `km214673/ELaQX1757919642.png` — [Kmong portfolio 214673](https://kmong.com/portfolio/view/214673)
- **Icons:**
  - R3: glossy 3D/emoji-style icons (seniors, heart-dumbbell, protein tub).
  - R2: single-color line icons inside circles, plus device mockups.
  - R7: single-blue line icons.
  - R9: white line icons on dark.
  - R10: neon line illustrations.
  - R12: Memoji avatars for the team slide and tool logos in diagrams.
  - Files as above — [Kmong 214673](https://kmong.com/portfolio/view/214673), [Kmong gig 334236](https://kmong.com/gig/334236), [Speaker Deck RAG](https://speakerdeck.com/ksmin23/rag-akitegceo-gaenyeombuteo-guhyeonggaji), [boostcamp](https://github.com/boostcampaitech3/final-project-level3-recsys-05)
- **Problem framing (R3):** a full-width gray band runs across the slide with a product photo breaking out of the band, large chevron arrows splitting it into stages, and dark-gray pictogram icons with 2-line captions ("여전히 복잡한 공정을 사용하는 단백질 원료 / 제조업체들"). File `km214673/LqeXA1757919658.png` — [Kmong portfolio 214673](https://kmong.com/portfolio/view/214673)
- **Product screens:** R2 places real app screens in phone, tablet and browser-window frames, with gray dark-arrow ribbon headers ("언어 검사", "환자-언어재활사 매칭", "온라인 재활 기록"). R6 uses floating phones on a green gradient with a large translucent arc. R7 uses phone and monitor renders. Files `crop_km334236_ai_rehab_bot.jpg`, `km157030/2tuq71731760536.png`, `sheet_maumai_2.jpg` #10–11 — [Kmong gig 334236](https://kmong.com/gig/334236), [Kmong 157030](https://kmong.com/portfolio/view/157030), [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf)
- **Navigation tabs (R2 "IT 회사소개서", teal ≈ #1EA392 + navy):** a thin dark-teal bar along the top edge and a row of section tabs under it, with the active tab underlined in teal. The deck also has isometric mini-illustrations, a hub-and-spoke diagram around a central circle, and a 3-step triangle process with arrows. File `crop_km334236_it_company.jpg` — [Kmong gig 334236](https://kmong.com/gig/334236)
- **Fonts (embedded, measured):**
  - R7 마음AI: 맑은 고딕 (Malgun Gothic) Regular/Bold for about 99% of text, plus Calibri.
  - R8 Saltlux: Calibri, NanumSquare EB/R/B, S-Core Dream 3 Light / 4 Regular / 7 ExtraBold.
  - R12 boostcamp: NanumSquare R/B/EB/L.
  - Sources: PyMuPDF font tables of [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf), [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf), [boostcamp PDF](https://github.com/boostcampaitech3/final-project-level3-recsys-05)
- **Type scale (measured from PDFs, converted to a 1920-px-wide canvas):**
  - R7 is dominated by 10–11 pt body (27–29 px), 8 pt small (21 px), 20 pt titles (53 px) and 40–44 pt cover. Median about 29 words per slide, max 115.
  - R8 body is 14 pt (28 px) and 9–10 pt (18–20 px), titles 24 pt (48 px), and hero numerals 60–138 pt (120–277 px). Median about 67 words per slide, max 206.
  - R12 body is 14–18 pt (28–36 px) and titles 36 pt (72 px). The median of 6 extractable words per slide is low because many diagrams are raster.
  - Measured left text margin at 10th-percentile x0: R12 ≈ 103 px, R7 ≈ 153 px, R8 ≈ 219 px (at 1920).
  - Same PDF sources as above.
- **Palette measurements (pixel samples):**
  - R3: accent #4070E0–#4880F8, navy #203868, page #FBFBFB, card tint #EBEFF6.
  - R2: accent royal blue #1D5BD8.
  - R1: accent pastel red #E88080, neutrals #F9F9F9 / #DFDDDD / #C2BEBE.
  - R2-teal deck: #1EA392 plus navy (est. #1B3A4B).
  - R5: navy #384F7C, yellow #E8C868.
  - R7 blue #1870B8 (plus section colors #75A843 green, #F9A21B orange, #2BB0C1 teal, #DC3923 red, #1F73BE blue from the text-color table).
  - R8: background #021927 / #0C2D41, cyan #00A8F8, yellow badge #F0B808, table #003050.
  - R12: title navy #084870, cover #1B2137.
  - Sources as listed per deck: [Kmong 214673](https://kmong.com/portfolio/view/214673), [Kmong gig 334236](https://kmong.com/gig/334236), [Kmong 242866](https://kmong.com/portfolio/view/242866), [Kmong 216356](https://kmong.com/portfolio/view/216356), [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf), [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf), [boostcamp](https://github.com/boostcampaitech3/final-project-level3-recsys-05)
- **Footer:** R7 puts the logo at bottom-left and the page number at bottom-right above a hairline. R12 does the same (boostcamp logo at left, number at right). R1 and R2 put tiny page numbers at bottom-right and footnotes at bottom-left. R5 has a "Save the Job, Save the Asset, Save the World" tagline at bottom-left and a number at bottom-right. — [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf); [boostcamp](https://github.com/boostcampaitech3/final-project-level3-recsys-05); [Kmong 242866](https://kmong.com/portfolio/view/242866); [Kmong 216356](https://kmong.com/portfolio/view/216356)

### Inferences
- The R3 designer deck's glyph shapes (geometric, tight, single-story forms) look like Pretendard. This is an inference from rasters, not a confirmed font. Pretendard is also the font named in the "스타트업 IR DECK 22매" template listing returned by search. That was a search snippet I did not open, so treat it as weak evidence.
- The Sightline deck can keep its blue/navy identity and move it toward the R3/R2 system:
  - Accent royal blue about #2F6BEF (between #1D5BD8 and #4880F8) and navy about #1E2F55 for data and secondary text.
  - Page #F7F8FA, cards #FFFFFF with a 1px #E5E8EE border and 16 px radius.
  - Status chips kept only for "Done / Now / Next".
  - The current #BDD1E1 borders retired in favor of neutral hairlines, with color reserved for meaning.
- Suggested scale at 1920×1080: section chip 16–18 px / 700; headline 44–52 px / 700 (2 lines max, key phrase in accent); sub-copy 22–24 px / 500 gray #5B6676; body 20–22 px; captions and footnotes 13–14 px; KPI numerals 96–140 px / 800. Margins about 100–110 px left/right (R3 ≈ 107 px, R12 ≈ 103 px) and about 80–90 px top to the chip.
- A light theme suits the professor and mentor audience in a lecture room. R8-style dark decks look premium on screens, but they are text-dense (67 words per slide) and depend on photo backgrounds.

### Gaps
- Exact border, shadow and radius values for the Kmong decks are visual estimates from compressed mockups.
- Font identity for the Kmong rasters is unverified.

## Q7. What separates premium from amateur, and what this implies for Sightline's architecture, metric, table and roadmap slides

### Takeaway
"Premium" in this set comes from restraint and hierarchy (one accent, message headlines, emphasized hero numbers, consistent chrome, real product UI). Decorative effects are not what makes the difference. "Amateur" comes from defaults: Office tables, black 1px boxes, many unrelated colors, unhighlighted best results and paragraph text.

### Cited Findings
- **Premium marker: message headline with accent keyword.** Seen in R3 and in R2's lead sentence with highlighted numbers — [Kmong 214673](https://kmong.com/portfolio/view/214673); [Kmong gig 334236](https://kmong.com/gig/334236)
- **Premium marker: our item in accent, competitors in gray, with an explicit callout** (R1 curved arrow, R2 "192% 증가" badge, R8 CAGR badge and speech bubble) — [Kmong 242866](https://kmong.com/portfolio/view/242866); [Kmong gig 334236](https://kmong.com/gig/334236); [Saltlux IR PDF](https://kind.krx.co.kr/external/dst/irReference/17710/FY25.3Q_CEO%20%EA%B0%84%EB%8B%B4%ED%9A%8C_%EC%86%94%ED%8A%B8%EB%A3%A9%EC%8A%A4_v2.0_%EA%B3%B5%EC%8B%9C_.pdf)
- **Premium marker: credibility details.** Tiny source footnotes on every data slide (R2, R3, R1) and a benchmark release date under the table (R8) — same sources as above
- **Premium marker: real UI in device frames with labeled feature ribbons** (R2) — [Kmong gig 334236](https://kmong.com/gig/334236)
- **Amateur or default markers in R12:** black 1px boxes, a default dark-gray table header, the best HIT@10 not emphasized, matplotlib screenshots, and red rectangles for highlighting — [boostcamp](https://github.com/boostcampaitech3/final-project-level3-recsys-05)
- **Corporate-default markers in R7:** Malgun Gothic plus Calibri, five section colors (#75A843, #F9A21B, #2BB0C1, #DC3923, #1F73BE), 4-line paragraphs above diagrams, and clip-art-like icon headers — [마음AI IR PDF](https://files-scs.pstatic.net/2023/12/05/7No84ZPqR1/20231205_IR_%EB%A7%88%EC%9D%8CAI_%EB%B0%9C%ED%91%9C%EC%9A%A9_%EC%B5%9C%EC%A2%85v.2.pdf)
- **Risk marker: generic stock 3D "AI" imagery on the cover and finance slides** (R5's chrome "AI" letters, glowing bar-chart hand). It looks impressive but template-like, and it carries no project information — [Kmong 216356](https://kmong.com/portfolio/view/216356)
- **Pacing device:** R11 alternates dense evidence slides with one-sentence statement slides in very large black type, which works for live talks — [Speaker Deck lablup Whisper](https://speakerdeck.com/lablup/eumseong-nyubiyi-whisper-fine-tuning-haebogi-coeseongceol)
- **Kmong portfolio presentation habit:** designers present decks as perspective mockups on monitors, laptops and printed booklets on gray or tinted studio backgrounds, and blur client text (R1, R2, R4). This is a portfolio-thumbnail convention, not an in-deck style — [Kmong gig 334236](https://kmong.com/gig/334236); [Kmong 168350](https://kmong.com/portfolio/view/168350); [Kmong 242866](https://kmong.com/portfolio/view/242866)

### Inferences (actionable for the 19-slide Sightline midterm)
- **Architecture slide:**
  - A 3-tier container diagram (📱 Android app / 🖥 PC analysis server / 🧠 fine-tuned sLLM) with solid header bars, numbered flow badges ① voice input → ② STT → ③ LLM function-call JSON → ④ app executes (camera switch / playback / alert) → ⑤ response.
  - Only the fine-tuned model is accent-filled.
  - A JSON code card annotated with arrows to "function name" and "arguments".
  - Reuse the diagram on later slides with the active step tinted.
- **Results slide:**
  - Left: a hero KPI (e.g., function-call accuracy) at 120 px, with a delta badge versus the base model.
  - Right: a gray-vs-accent bar pair per metric, plus a compact Saltlux-style table with the fine-tuned column framed and ✓ on wins.
  - Eval-set size and date in a 13 px footnote.
- **Before→after slide:** two cards with the same utterance. The gray "Before (base model)" card shows the wrong or missing call; the accent "After (LoRA)" card shows the correct call. Draw a curved accent arrow between them (R1 style).
- **Dataset table:** hairline rows, a tinted header, and counts right-aligned with tabular numerals.
- **Roadmap:** Done / Now / Next nodes on one horizontal line with date chips beneath (Saltlux style) and a "NOW · 중간발표" chip.
- **Chrome on every slide:** section chip ("03 Architecture") at top-left, a 2-line message headline with the key phrase in accent, a small Sightline wordmark at top-right, page number "07 / 19" at bottom-right, and sources at bottom-left.
- **Section dividers:** a large thin numeral plus title on a white band with a blue left bar (R2 pattern), or a plain big-type divider (R12 pattern) if space is tight.
- **Avoid:** stock 3D "AI" renders, multi-color section coding, black outlines, paragraphs over 2 lines, and unhighlighted best numbers.

### Gaps
- I found no evidence of what the professor or the 마음AI mentor specifically prefer. The inference about the mentor's taste rests only on the R7 deck style.
- The Kmong sample is small (6 portfolios). Sales and rating data were available only for gigs, not for individual portfolio items. The link between "top-rated" and specific design features is therefore suggestive, not established.
