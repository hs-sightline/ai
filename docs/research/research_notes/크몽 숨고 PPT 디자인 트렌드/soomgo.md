# Soomgo (숨고) PPT / 프레젠테이션 디자인 pros: portfolio design patterns and what customers praise

Method note: Soomgo pages are a Vue SPA, but its public JSON API (found in the site bundle) returned real data without login: provider search, each pro's full portfolio image list, and recent reviews plus review-tag summaries. I downloaded 33 individual portfolio images and 120+ slide images (full sets for 8 portfolios, tiled into contact sheets) to `C:/Users/SAMSUNG/AppData/Local/Temp/claude/C--piaspace/c85d7154-0f92-4627-b253-af6f18e8d3e8/scratchpad/design_refs/soomgo/` (`*.png/jpg`, `full/`, `sheet_*.png`, `manifest.json`, `reviews.txt`). I viewed 17 portfolio sets from 8 designers. Hex values come from sampling saturated pixels in the downloaded images (binned to steps of 12, so treat them as ±6). Font names are visual estimates unless marked "explicit".

## Q1. Who are the top-reviewed Soomgo presentation designers, and what was sampled?

### Takeaway
Soomgo's "프레젠테이션 디자인" category has about 26k providers and 2.5k reviews averaging 4.9. The most-reviewed PPT specialists (58–130 reviews each) mostly show business decks (IR, 제안서, 회사소개서, 정부 입찰). Few academic or university decks are visible, even though reviews mention 학술대회, 대학원 and 교수님 audiences.

### Cited Findings
- Category stats in the page state: service "프레젠테이션 디자인", reviewCount 2,535, reviewRate 4.9, providerCount 25,977. — [Soomgo hire page](https://soomgo.com/hire/%ED%94%84%EB%A0%88%EC%A0%A0%ED%85%8C%EC%9D%B4%EC%85%98-%EB%94%94%EC%9E%90%EC%9D%B8)
- Pros featured on that page: [PPT] PaperMaster (4.9 ★, 127 reviews; intro "[숨고 상위 인증 2%] 숨고 만족도 1위 전문 PPT 제작사로 11년 전문 경력의 가독성 높고 창의적인 제작을 추구"), ttnstudio 티티엔스튜디오 (4.9 ★, 116 reviews; "시선을 사로잡고 마음을 전달하는 PPT를 만들어 드립니다"), 키다리 아저씨 (4.9 ★, 150 reviews; planning and consulting), 정하영 (4.9 ★, 100 reviews; business-plan writing). — [Soomgo hire page](https://soomgo.com/hire/%ED%94%84%EB%A0%88%EC%A0%A0%ED%85%8C%EC%9D%B4%EC%85%98-%EB%94%94%EC%9E%90%EC%9D%B8)
- Top results for "PPT 디자인" in the search API: AKI PPT Design (4.9 ★, 130 reviews, 288 hires, 9 yrs; "기획부터 디자인까지, 프리미엄 PPT 제작 … B2B 사업제안서 / IR Deck / 석·박사 논문"), 피피티 마스터 (5.0 ★, 102 reviews, 238 hires, 15 yrs), 디자인다온 (5.0 ★, 73 reviews, 17 yrs), 믿고 맡기는 포코PPT (4.9 ★, 58 reviews; "신뢰,가치,감도 3박자를 살린 느낌좋은 PPT"), 쏘울진 디자인 (4.9 ★, 35 reviews; "연간 150개사 이상"). — [Soomgo search API](https://api.soomgo.com/v2/search/pro?keyword=PPT%20%EB%94%94%EC%9E%90%EC%9D%B8&sort=review_count&page=1)
- "프레젠테이션 디자인" search: JSBRO (5.0 ★, 69 reviews, 166 hires, 20 yrs; "단순한 디자인이 아닌, '결과'를 설계합니다"). JSBRO has no public portfolio images. — [Soomgo search API](https://api.soomgo.com/v2/search/pro?keyword=%ED%94%84%EB%A0%88%EC%A0%A0%ED%85%8C%EC%9D%B4%EC%85%98%20%EB%94%94%EC%9E%90%EC%9D%B8&sort=review_count&page=1); [JSBRO portfolio API (empty)](https://api.soomgo.com/v2/users/12186878/portfolios)
- AKI's service list includes "논문 발표자료 / 학술 발표자료", "보고서형 PPT / 발표용 PPT" and "기존 PPT 리디자인 및 템플릿 정리". Its process is: 자료 확인 및 제작 방향 상담 → 디자인 컨셉 협의 → 초안 기획 및 슬라이드 구성 → …. — [AKI profile](https://soomgo.com/profile/users/509486)
- Per-slide pricing from 피피티 마스터: 기본 디자인 3,000원/장 ("글꼴 및 색감 조정, 레이아웃 재배치를 통해 가독성 높은 PPT"), 템플릿 디자인 5,000원/장 ("도형, 아이콘 적용을 통해 문서 완성도 높임"), 맞춤형 디자인 10,000원/장 ("각 페이지 별 내용에 부합하는 글꼴+도형+이미지 디자인"). Animation costs extra. — [피피티 마스터 profile](https://soomgo.com/profile/users/9109501)
- Soomgo price page for presentation design: average 50,000원 per job, minimum 10,000원, maximum 700,000원. It says cosmetics and fashion need "더 스타일리쉬한" design, while public-sector work favors conservative looks and readability. — [Soomgo prices](https://soomgo.com/prices/%ED%94%84%EB%A0%88%EC%A0%A0%ED%85%8C%EC%9D%B4%EC%85%98-%EB%94%94%EC%9E%90%EC%9D%B8). A search snippet of a related Soomgo page gave a maximum of 500,000원, so the figures conflict or were updated. — [Soomgo PPT 제작 prices](https://soomgo.com/prices/PPT-%EC%A0%9C%EC%9E%91)
- Portfolio caveats:
  - AKI captions its uploads "*해당 이미지는 단순 작업예시 입니다." — [AKI portfolio API](https://api.soomgo.com/v2/users/509486/portfolios)
  - ttnstudio blurs inner slides "클라이언트의 요청에 따라 보안상의 이유로 해당 내용은 가려졌습니다." — [ttn image](https://static.cdn.soomgo.com/upload/portfolio/8d79a79d-71b4-475d-9a4f-0e43a73f5482.png)
  - PaperMaster fills some decks with placeholder text ("PAPER MASTER" repeated; "간단한 내용을 입력해주세요. 폰트는 프리텐다드입니다."). — [PaperMaster data deck](https://static.cdn.soomgo.com/upload/portfolio/dfff734b-2d60-426d-8126-bc8f63964b46.png)
- One Soomgo case study: a university team outsourced only the design of a competition deck and won 1st place. The client said that, judged on PPT quality alone, their deck ranked about 2nd of ~100 teams. A high-quality sample cover won the contract. — [Soomgo brunch 1113](https://brunch.co.kr/@soomgo/1113)

#### Reference list (viewed)
| # | Designer (reviews) | Deck / type | Source image(s) | Short read |
|---|---|---|---|---|
| R1 | AKI (130) | IR Deck template, azure | [d56e420e](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg) | white + #2484F0, gray rounded cards, "Part N" pill, centered titles |
| R2 | AKI | IR Deck, blue-violet isometric | [082a2bf7](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg) | isometric 3D, TAM/SAM/SOM, milestone, staircase % |
| R3 | AKI | Business improvement proposal, indigo | [dfc3025a](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg) | breadcrumb header, keyword-highlight headline, before/after, org chart |
| R4 | ttnstudio (116) | SK실트론 ESG report | [2886e4fb](https://static.cdn.soomgo.com/upload/portfolio/2886e4fb-cdce-4280-8fa6-e0331111b441.png), [8059ae15](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png) | orange gradient, web-style tab nav, KPI capsules, gradient bars |
| R5 | ttnstudio | 메가존→신한카드 GenAI platform proposal | [d8eb9664](https://static.cdn.soomgo.com/upload/portfolio/d8eb9664-28b1-45c0-bc64-6d8546041a1d.png), [8d79a79d](https://static.cdn.soomgo.com/upload/portfolio/8d79a79d-71b4-475d-9a4f-0e43a73f5482.png) | deep-blue AI particle cover; inner pages white, indigo pills (blurred) |
| R6 | ttnstudio | TG Biotech IR | [832b415c](https://static.cdn.soomgo.com/upload/portfolio/832b415c-45ce-4ae8-b317-488b49e44bb8.png) | white + pastel 3D molecules, gradient capsule labels (blurred) |
| R7 | ttnstudio | 화성시 트램 report | [30aaeccc](https://static.cdn.soomgo.com/upload/portfolio/30aaeccc-7783-4dbd-a2ec-3338c751f38f.png) | white, teal corner, character illustration (public sector) |
| R8 | PaperMaster (127) | IR 보고서, dark | [edc9edcb](https://static.cdn.soomgo.com/upload/portfolio/edc9edcb-7013-4226-81d3-b5bf279d2dd8.png) (+8 more) | black + amber #FCC000, flat illustrations, hub diagram |
| R9 | PaperMaster | 사업계획서 (salad brand) | [34305780](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png) (+9) | cream + dark green, "01 label" header, 75% KPI, line icons |
| R10 | PaperMaster | 데이터분석 (survey report) | [9f20558e](https://static.cdn.soomgo.com/upload/portfolio/9f20558e-ac6a-41aa-861b-20eb7409c57e.png), [dfff734b](https://static.cdn.soomgo.com/upload/portfolio/dfff734b-2d60-426d-8126-bc8f63964b46.png) | royal-blue, left sidebar section number, ranked bars |
| R11 | PaperMaster | 회사소개서, marble editorial | [b160289a](https://static.cdn.soomgo.com/upload/portfolio/b160289a-d5f4-4692-8e25-31cb937fa23d.png) (+10) | running header + page no., big "01" left column |
| R12 | PaperMaster | 호텔 마케팅 제안서 | [b7425430](https://static.cdn.soomgo.com/upload/portfolio/b7425430-98a0-4d00-8abb-3cd1ec316541.png) (+10) | full-bleed photos, single huge 漢字 (無/泊/現), navy bands |
| R13 | 피피티 마스터 (102) | 정부 입찰 "라이징 스타를 찾아라" (won bid) | [0522aadd](https://static.cdn.soomgo.com/upload/portfolio/0522aadd-5dcb-49d2-a3bb-2b991bc52130.png) (+9) | dark photo backgrounds, boxed vertical title, orange quote lines |
| R14 | 포코PPT (58) | AI startup proposal (NPM) | [7daad841](https://static.cdn.soomgo.com/upload/portfolio/7daad841-5cf8-4f1f-b1a2-7dabcfc4d807.png), [03139c71](https://static.cdn.soomgo.com/upload/portfolio/03139c71-e956-477c-b65e-613817d2a69c.png) | dark-navy network cover, blue→teal gradient ribbons, 3D icons |
| R15 | 쏘울진 (35) | 발표용 (엘리온스틸 company) | [033b0027](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg) | navy + lime-olive, "01. 기업 개요 —— logo", rising timeline |
| R16 | 쏘울진 | 투자제안서 (여기다 제주 app) | [f4410ddc](https://static.cdn.soomgo.com/upload/portfolio/f4410ddc-cbc7-4285-bbc7-1b96404e306c.jpg) | multi-color (blue/teal/mustard), phone mockups, map callouts |
| R17 | 디자인다온 (73) | IR 분야 overview grid | [cc825d4b](https://static.cdn.soomgo.com/upload/portfolio/cc825d4b-d9c3-4e78-b815-6fa0c38abf70.jpg) | thumbnails too small to judge (low information) |

### Inferences
- The best-reviewed Soomgo PPT pros sell speed, communication and "깔끔한 완성도" for business decks. Their visible portfolios are corporate IR, proposal and report styles, not academic styles. For a professor + AI-mentor audience, the closest models are the IR/proposal/report decks (R1–R5, R9–R10, R14–R15).
- Many showcased decks are templates or redacted client work. Patterns (headers, cards, charts) are reliable to borrow; content density is not, because placeholder text hides it.

### Gaps
- Service-wide portfolio listing (`/v2/portfolios?serviceId=576`) returned empty without login, so I could not rank portfolios by views or likes. Search sort "review_count" did not look strictly sorted.
- I fetched only the 40 most recent reviews per designer (315 total). Older reviews were not analyzed.
- I could not find Soomgo-hosted academic or university project decks to verify academic-style conventions.

## Q2. What cover, title/section, grid, typography and color systems recur?

### Takeaway
The dominant formula has five parts:
- A white or very light content background.
- One saturated brand hue, usually blue or indigo, plus its tints and neutral gray.
- A cover built around one hero visual (3D object, AI imagery or device mockup).
- A persistent header on every slide: section number + label + hairline rule + logo or page number.
- A one-sentence message headline with key words colored in the accent.

### Cited Findings
**Content background** (16 judgeable references): 11 use white or off-white content slides (R1–R7, R9–R11, R14 inner pages). 4 use dark or photo backgrounds (R8, R12, R13, R15) and 1 is multi-color (R16). Examples:
- AKI uses an off-white page (#FAFBFF) under white cards. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- PaperMaster's business plan uses a warm cream page (#FFF9F3). — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)
- SK's report uses pure white with a warm off-white panel (#F7F3F0). — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)

**Cover composition.** 15/16 covers use a hero visual; only 1 (R11) relies on typography alone.
- AI/tech covers are dark blue with generative imagery:
  - The 신한카드 GenAI cover is a deep-blue (#183084) particle human-face image. The title block is right-aligned: small kicker "전사 생성형 AI서비스 활용을 위한", bold title "신한카드 GenAI플랫폼 구축", outlined pill "메가존클라우드 | 2024.06", and a copyright line plus logo bottom-right. — [R5](https://static.cdn.soomgo.com/upload/portfolio/d8eb9664-28b1-45c0-bc64-6d8546041a1d.png)
  - The 포코 AI startup cover is near-black navy (#0C183C) with a network constellation. The title is mint-teal plus white, with the subtitle "생산성 | 인지기능 | 집중력 종합분석 B2B 서비스". — [R14](https://static.cdn.soomgo.com/upload/portfolio/7daad841-5cf8-4f1f-b1a2-7dabcfc4d807.png)
- White covers with a single 3D or illustrated object:
  - SK Siltron: a silver 3D disc bleeds off the right edge; the Latin title mixes weights ("SUSTAINABILITY REPORT **2024**") over a hairline rule. — [R4 cover](https://static.cdn.soomgo.com/upload/portfolio/2886e4fb-cdce-4280-8fa6-e0331111b441.png)
  - AKI: a giant blue "IR Deck" headline with an isometric 3D stack and two small pill tags ("Journey", "Innovation"). — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
  - AKI: a phone mockup with floating "User name" quote cards and a blue bottom band. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
  - TG Biotech: pastel 3D molecules. — [R6](https://static.cdn.soomgo.com/upload/portfolio/832b415c-45ce-4ae8-b317-488b49e44bb8.png)
- Photo covers with dark overlay: R8 (cards on black), R12 (city-at-dusk photo with a translucent black title box), R13 (starry-sky photo). — [R8](https://static.cdn.soomgo.com/upload/portfolio/edc9edcb-7013-4226-81d3-b5bf279d2dd8.png); [R12](https://static.cdn.soomgo.com/upload/portfolio/b7425430-98a0-4d00-8abb-3cd1ec316541.png); [R13](https://static.cdn.soomgo.com/upload/portfolio/0522aadd-5dcb-49d2-a3bb-2b991bc52130.png)
- Typography-only cover: "PAPERMASTER" in wide heavy caps on marble with a small "COMPANY INTRODUCTION". — [R11](https://static.cdn.soomgo.com/upload/portfolio/b160289a-d5f4-4692-8e25-31cb937fa23d.png)

**Section number and title system.** 12/16 have a persistent header:
- A breadcrumb chip ("01 추진배경", "04 현황분석 – 직원 만족도 조사 결과") top-left, logo "MIRI COMPANY" top-right, and a full-width hairline below. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- "01 셀러드카페 및 무인시스템 브랜드의 사업선정 배경": a big squared number plus a small label, a short green underline under the number, a hairline, and the logo top-right. — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)
- "01. 기업 개요" followed by a long thin rule that runs into the logo. — [R15](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg)
- "| Revenue Model 수익모델": a vertical accent bar, an English title, a small Korean subtitle, and "Keyword 09 page" at right. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- A centered blue pill "Part 7" above a centered bold English title, with tiny gray "Company Name … 20XX Presentation" corners. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
- A website-style nav bar: home/refresh/menu icons, tabs "Our Company / Our Story / SK siltron LEAP / Appendix" with the active tab in orange, sub-tabs, and a page number. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- A left vertical blue sidebar with a giant "01/03" and step dots. — [R10](https://static.cdn.soomgo.com/upload/portfolio/dfff734b-2d60-426d-8126-bc8f63964b46.png)
- An editorial running header: "PAPERMASTER COMPANY INTRODUCTION | WHY PAPERMASTER | 7". — [R11](https://static.cdn.soomgo.com/upload/portfolio/b160289a-d5f4-4692-8e25-31cb937fa23d.png)

**Section divider slides:**
- A full-bleed orange→red gradient with "Our Company", an underline, and a right-aligned mini TOC with page numbers. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- A split navy panel ("CHAPTHER 1") next to a photo. — [R12](https://static.cdn.soomgo.com/upload/portfolio/b7425430-98a0-4d00-8abb-3cd1ec316541.png)
- A cream page with an outlined frame and "01 시장성". — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)

**Table of contents slides:**
- A 2-column grid of gray rounded rows, each with a blue number square ("01 Information … 11 Fundraising & Financial Plan"). — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
- 5 white rounded cards on a blue band, each with a pale big number, title and caption. — [R10](https://static.cdn.soomgo.com/upload/portfolio/9f20558e-ac6a-41aa-861b-20eb7409c57e.png)
- An indigo panel listing "01 추진 배경 및 현황 분석 … 3P" with page refs, over an office photo. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- A dark-green top band "목 차" over a 4×2 numbered grid. — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)

**Headlines:**
- Message headlines with accent keywords: "현재 업무 환경 실태의 **핵심 문제**를 간단하게 요약해 보세요" (keywords in brand blue). — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- "[시장 규모]의 시장에서 **가장 매력적인 고객층**에 집중합니다". — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
- "연평균 **70%**의 폭발적인 성장, **MIRIH GROUP** 변화의 중심에 서다". — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- A centered lead sentence in lime under a lime pill ("회사 연혁"). — [R15](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg)
- A quotation-mark headline with body text under it. — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)

**Typography:**
- Explicit font: PaperMaster's template body text reads "폰트는 프리텐다드입니다" (Pretendard). — [R10](https://static.cdn.soomgo.com/upload/portfolio/dfff734b-2d60-426d-8126-bc8f63964b46.png)
- 포코PPT delivers "최종본과 사용폰트를 함께". Fonts are treated as a deliverable. — [포코 profile](https://soomgo.com/profile/users/8991971)
- Visual estimates (unverified):
  - AKI's three decks and the ttn GenAI title use a neo-grotesque Korean sans with Inter-like Latin, consistent with Pretendard or SUIT. Titles are Bold/ExtraBold and body is Regular, with tight negative tracking. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg); [R5](https://static.cdn.soomgo.com/upload/portfolio/d8eb9664-28b1-45c0-bc64-6d8546041a1d.png)
  - SK's Latin titles are a Montserrat-like geometric sans. — [R4](https://static.cdn.soomgo.com/upload/portfolio/2886e4fb-cdce-4280-8fa6-e0331111b441.png)
  - PaperMaster's display numbers and titles ("Contents", "01", "사업계획서", "MAIN MENU") use a heavy squared display face, similar to Black Han Sans or a techno grotesk. — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png); [R10](https://static.cdn.soomgo.com/upload/portfolio/9f20558e-ac6a-41aa-861b-20eb7409c57e.png)
- Type scale (estimated as a share of slide height):
  - Cover titles: about 8–12%.
  - Content headlines: about 4–5%.
  - Body text: about 1.5–2.2%.
  - KPI hero numbers are the largest element on content slides: "75%" is about 12%, and "500 trillion" in the TAM graphic is about 7%. — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png); [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- English section names paired with a small Korean subtitle are common ("Revenue Model 수익모델", "Market Opportunity 시장의 기회", "Our Company", "CEO Message"). — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg); [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)

**Color palettes (sampled hex):**
- R1 AKI: azure #2484F0 (≈#2B84F5), tint #78A8D8, card gray #F3F3F3/#EFEFEF, white. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
- R2 AKI: blue-violet #243CE4→#546CE4, lavender #7884E4, page #FAFBFF, card line #E9ECF5. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- R3 AKI: indigo #3048A8, periwinkle tint #B4C0D8, page #F9FAFC. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- R4 SK: orange #E46024 → red #D83C30 gradient, white, warm #F7F3F0. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- R5 GenAI cover: deep blue #183084/#243C84. — [R5](https://static.cdn.soomgo.com/upload/portfolio/8d79a79d-71b4-475d-9a4f-0e43a73f5482.png)
- R14 포코: navy #0C183C, indigo #3C48C0, pale blue #B4CCE4, mint-teal title (visual estimate only). The designer describes it as "깔끔한 AI 연상되는 컬러 활용, 적절한 그라데이션을 통해 몰입감". — [R14](https://static.cdn.soomgo.com/upload/portfolio/03139c71-e956-477c-b65e-613817d2a69c.png); [포코 portfolio API](https://api.soomgo.com/v2/users/8991971/portfolios)
- R15 쏘울진: navy #132042/#223464, lime-olive accent #90A848. — [R15](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg)
- R10 PaperMaster: royal blue #3060CC→#3078D8 plus black. — [R10](https://static.cdn.soomgo.com/upload/portfolio/9f20558e-ac6a-41aa-861b-20eb7409c57e.png)
- R9 PaperMaster: forest green #183C18 + cream #FFF9F3 + lime. — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)
- R8 PaperMaster: black + amber #FCC000, with one word highlighted ("We Focus **On**"). — [R8](https://static.cdn.soomgo.com/upload/portfolio/8d80f649-d8a6-4481-aeb5-892771d6b0ab.png)
- Blue or indigo is the main hue in 9 of 16 references (R1, R2, R3, R5, R6, R7, R10, R12, R14); 포코 in particular chooses blue/teal for an AI client. — same links as above

**Grid and margins (visual):**
- Outer side margins are roughly 5–7% of slide width.
- The header band takes the top ~10–12%, and a thin footer or page-number zone sits at the bottom.
- Content uses 2-, 3- or 4-column card grids with equal gutters. Two examples are AKI's 3-column analysis cards and its 2-column before/after. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- Titles are centered in AKI decks and left-aligned in PaperMaster, 쏘울진 and SK. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg); [R15](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg)

### Inferences
- The "light page + one blue/indigo hue + tints + gray" system is the safest premium look for a tech/AI audience. It matches Sightline's current light-blue/navy direction, so the upgrade is mostly structural, not a palette change:
  - a persistent header,
  - borderless tinted cards,
  - accent keywords in headlines,
  - hero numbers,
  - a dark AI-imagery cover.
- A dark-navy cover with particle, network or waveform imagery and a right- or left-aligned title block (R5, R14) reads as "AI product" to this market, while inner pages stay white.

### Gaps
- Exact fonts and point sizes cannot be confirmed from raster images. Only Pretendard is explicitly named, and only in one PaperMaster template.
- ttnstudio's best inner pages (R5, R6) are blurred, so their component details are only partly visible.

## Q3. How do they build components (cards, icons, KPIs, charts, tables, flows, timelines, persona, before→after, footers, density)?

### Takeaway
Premium decks use borderless rounded cards filled with light gray or brand tint, never boxed outlines. They make one number per card the hero, color "ours" in the brand hue against gray "others", and draw processes as numbered steps with a phase bar on top. Icons are either one consistent line-icon set or one consistent 3D/isometric set, never mixed with emoji.

### Cited Findings
**Cards:**
- Light-gray filled rounded rectangles (radius about 12–16 px at 1920 width), no border, no shadow. Each card holds a small line icon, a bold 2-line heading, gray body text and numbered blue mini-chips ("수익원 1/2/3"). — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
- Lavender-tint cards (#E9ECF5-ish) topped by a solid tint header pill ("분석 키워드 / 디지털 환경 / 업무 문화"). — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- White cards with a soft shadow on an off-white page. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- White radius-~20 cards on a solid blue band. — [R10](https://static.cdn.soomgo.com/upload/portfolio/9f20558e-ac6a-41aa-861b-20eb7409c57e.png)
- 3-column cards with gradient header bars (blurred view). — [R5](https://static.cdn.soomgo.com/upload/portfolio/8d79a79d-71b4-475d-9a4f-0e43a73f5482.png)

**KPI emphasis.** Hero numbers appear in 7/16 references.
- "+250%" (MAU) and "+1150%" (MRR) in a filled-blue card next to gray cards; "240억원" highlighted as the only blue bar. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
- Capsule KPIs with circular progress rings (12.1% "Global TOP 5", 17.6%, 55%). A bottom KPI row with icons: "20,256 억원 / 2,806 억원 / 6,755 억원", numbers in orange bold and units small. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- Donut rings with large center % (72%, 64%, 40%) and a quoted takeaway under each. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- A giant "75%" with label "이용 편리성" beside a dark-green bar chart. — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)

**Charts:**
- Gray for competitors and brand color for us:
  - Mirrored horizontal bars, 경쟁사 gray on the left vs 자사 blue on the right, with feature labels in the middle (기능A–D). — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
  - A 2×2 positioning map with our "BRAND NAME" as a blue pill and competitors as gray pills. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg); [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- Gradient columns with a line overlay; the last bar is solid and labeled. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- TAM/SAM/SOM as overlapping blue mountains; a staircase of gradient bars (15%→30%→50%→70%). — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- Ranked horizontal bars with circled "1위…5위" labels. — [R10](https://static.cdn.soomgo.com/upload/portfolio/dfff734b-2d60-426d-8126-bc8f63964b46.png)

**Process, flow and diagrams:**
- An arrow process: problem box (tint) → "주요 리스크 키워드" pill → solution box (solid indigo). — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- A hub-and-spoke ecosystem with the logo in the center and labeled arrows (Mining/Reward/fee/pay). — [R8](https://static.cdn.soomgo.com/upload/portfolio/edc9edcb-7013-4226-81d3-b5bf279d2dd8.png)
- A business-model hierarchy with gradient tab labels (MAIN BM / SUB BM). — [R14](https://static.cdn.soomgo.com/upload/portfolio/03139c71-e956-477c-b65e-613817d2a69c.png)
- A concentric governance donut. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- A semicircle orbit linking 3 numbered core features around a 3D product. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- A vision "house": a lime triangle roof over value circles over strategy cards. — [R15](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg)

**Timelines:**
- A milestone slide with a blue phase bar on top ("투자 직후 6개월 (Phase 1)… 18개월 후 (Phase 3)") over icon columns with short captions. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- A diagonal rising lime area with dated dot callouts (2021.06 창업 → 2021.11 연구전담부서 인증). — [R15](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg)
- A circle-node schedule shown inside a laptop mockup. — [R13](https://static.cdn.soomgo.com/upload/portfolio/0522aadd-5dcb-49d2-a3bb-2b991bc52130.png)
- A vertical dated list (20XX.03 …) with blue date chips. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)

**Persona, user voice and people:**
- Floating user cards (avatar + "User name" + quote) around a phone mockup. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
- Speech-bubble quotes with avatars beside survey donuts; an org chart with photo avatars and role tags. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- A CEO cut-out photo on the right of a message page. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)

**Before→after:**
- Two equal photo panels under tab pills "개선 전" (light tint) vs "개선 후" (solid indigo), each with a caption. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)

**Icons:**
- Consistent line icons: thick black line icons in a roadmap. — [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)
- Black line icons in survey steps. — [R10](https://static.cdn.soomgo.com/upload/portfolio/dfff734b-2d60-426d-8126-bc8f63964b46.png)
- Small blue glyphs in milestone columns. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
- 3D or isometric sets:
  - Isometric blue stacks, buildings and devices. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg)
  - Glossy 3D icons in circles. — [R14](https://static.cdn.soomgo.com/upload/portfolio/03139c71-e956-477c-b65e-613817d2a69c.png)
  - A 3D chat bubble on the cover. — [R10](https://static.cdn.soomgo.com/upload/portfolio/9f20558e-ac6a-41aa-861b-20eb7409c57e.png)
- No emoji icons appeared in any slide I viewed. — all references above

**Footers and page numbers:**
- Page numbers sit in the header or top-right in R2 ("Keyword 09 page"), R4 and R11, and at bottom-center in R13. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg); [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png); [R11](https://static.cdn.soomgo.com/upload/portfolio/b160289a-d5f4-4692-8e25-31cb937fa23d.png); [R13](https://static.cdn.soomgo.com/upload/portfolio/0522aadd-5dcb-49d2-a3bb-2b991bc52130.png)
- A logo top-right on every content slide appears in R3, R5, R6, R9 and R15. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg); [R9](https://static.cdn.soomgo.com/upload/portfolio/34305780-3ede-41b5-9d64-c9f916c1e22b.png)
- The closing slide is a split indigo panel with "감사합니다." over a photo, plus a white contact card with icon labels. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)

**Density:**
- AKI/ttn content slides: one headline of about 15–30 Korean characters, a 1–2 line lead, then 3–4 modules of about 20–40 characters each. Roughly 60–120 visible words per slide. — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg); [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- Report-type decks (SK ESG CEO message, survey report) carry paragraph blocks of 150+ words. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png); [R10](https://static.cdn.soomgo.com/upload/portfolio/dfff734b-2d60-426d-8126-bc8f63964b46.png)
- A gray "lead box" under the title summarizes each slide in 1–2 lines (blurred but structurally visible). — [R5](https://static.cdn.soomgo.com/upload/portfolio/8d79a79d-71b4-475d-9a4f-0e43a73f5482.png)

**Tables:**
- A spec table with a vertical label column (사명/설립일/대표/본사주소…) and thin row rules, no fills. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- Navy tables with lime highlighted column cells. — [R15](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg)

### Inferences
Mapping to Sightline's 19 slides:
- Replace #BDD1E1-bordered white cards with borderless tinted cards (e.g. #F2F5FA fill, radius 12–16).
- Give each card one hero metric (accuracy %, latency ms, # functions supported).
- Color Sightline's fine-tuned small LLM in brand blue and the baselines in gray.
- Draw the voice→STT→LLM→function-call→CCTV pipeline as numbered nodes, with a phase bar above for the roadmap.
- Use an AKI-style before→after pair: "기존: 수동 조작/메뉴 탐색" vs "Sightline: 음성 한마디".
- Use an avatar persona card with a quote bubble for the 시설 관리자 persona.

### Gaps
- No public Soomgo example showed code, JSON or function-call visuals. How these designers would style technical content (model architecture, dataset tables, eval metrics) is unknown.

## Q4. What do customers praise in reviews about design quality?

### Takeaway
Structured review tags and free text both rank speed and responsiveness first. When reviewers praise design itself, they use a small vocabulary:
- "깔끔" (clean) is used most.
- 퀄리티/완성도 is next.
- 센스/감각, then 레이아웃·구성·흐름 정리.
- Rarer: 색감/컬러, 가독성/한눈에, 세련/트렌디/고급.

The highest praise goes to designers who restructure the content so the message reads at a glance, not only decorate it.

### Cited Findings
**Review-tag counts:**
- AKI (4.9 ★, 130 reviews): 응대가 친절해요 77, 결과물 완성도가 높아요 75, 작업 속도가 빨라요 73, 요청사항을 정확히 반영해요 64, 응답이 빨라요 64, 가격 대비 만족 56. — [AKI review summary API](https://api.soomgo.com/v3/users/509486/reviews/received/summary)
- PaperMaster (4.9 ★, 127 reviews): 작업 속도가 빨라요 88, 응대가 친절해요 74, 가격 대비 65, 결과물 완성도 44, 요청사항 반영 42. — [PaperMaster summary API](https://api.soomgo.com/v3/users/11847857/reviews/received/summary)
- 피피티 마스터 (5.0 ★, 102 reviews): 작업 속도 81, 친절 73, 가격 대비 65, 요청사항 반영 59, 경험과 노하우 50, 완성도 30. — [summary API](https://api.soomgo.com/v3/users/9109501/reviews/received/summary)
- JSBRO (5.0 ★, 69 reviews): 결과물 완성도 52 is its top tag. — [summary API](https://api.soomgo.com/v3/users/12186878/reviews/received/summary)

**Keyword frequency** across 315 recent reviews from 8 top designers:

| Theme | Reviews mentioning it |
|---|---|
| 빠르/속도/신속/당일 | 116 |
| 퀄리티/완성도 | 69 |
| 깔끔 | 35 |
| 레이아웃/구성/흐름/정리/구조 | 19 |
| 센스/감각 | 16 |
| 예쁘/멋진 | 11 |
| 색감/컬러/톤 | 9 |
| 세련/트렌디/고급 | 6 |
| 가독성/한눈/직관 | 5 |
| 스토리/메시지/설득 | 5 |
| 교수/학술/대학원/논문 | 4 |
| 아이콘/도식/인포그래픽 | 2 |

Sources: my count over [AKI reviews](https://api.soomgo.com/v3/users/509486/reviews/received), [PaperMaster reviews](https://api.soomgo.com/v3/users/11847857/reviews/received), [ttnstudio reviews](https://api.soomgo.com/v3/users/3335810/reviews/received), [피피티 마스터 reviews](https://api.soomgo.com/v3/users/9109501/reviews/received), [디자인다온 reviews](https://api.soomgo.com/v3/users/2485966/reviews/received), [포코 reviews](https://api.soomgo.com/v3/users/8991971/reviews/received), [쏘울진 reviews](https://api.soomgo.com/v3/users/4306016/reviews/received), [JSBRO reviews](https://api.soomgo.com/v3/users/12186878/reviews/received)

**Design-specific praise, quoted:**
- "제가 드린 원본 이미지는 솔직히 구조도 복잡하고 가독성이 많이 떨어지는 상태였는데 … 색감 배치, 아이콘 활용, 레이아웃 균형감까지 어느 하나 흠잡을 데가 없었습니다. 덕분에 그림만 보아도 전체적인 흐름이 한눈에 들어오고 … 단순히 예쁘게 꾸미는 수준이 아니라, 전달하고자 하는 요지가 확실히 드러나도록 구조를 다시 짜주신 점이 제일 만족" — [PaperMaster reviews](https://api.soomgo.com/v3/users/11847857/reviews/received)
- "속해 있는 분야에 따른 대표 컬러부터 딱 정해주시고 사진이 우선인지 내용이 우선인지 딱 파악해서" — [PaperMaster reviews](https://api.soomgo.com/v3/users/11847857/reviews/received)
- "작업자분의 센스와 꼼꼼함이 그대로 드러난 결과물이라, 교수님께 보여드려도 자신 있게 설명할 수 있을 것 같아요 … 그림이나 도식 정리" (thesis diagrams) — [PaperMaster reviews](https://api.soomgo.com/v3/users/11847857/reviews/received)
- "학술대회 발표용 PPT … 논문 주제랑 발표 분위기에 맞게 전체 톤을 잘 잡아주신 게 너무 좋았어요" — [AKI reviews](https://api.soomgo.com/v3/users/509486/reviews/received)
- "덕분에 교수님께도 칭찬받을 수 있었습니다" — [AKI reviews](https://api.soomgo.com/v3/users/509486/reviews/received)
- "블루 톤 버전까지 추가로 제작해 주셨어요 … 세심하게 색감·레이아웃까지 맞춰주셔서 수정할 것도 거의 없었고" — [AKI reviews](https://api.soomgo.com/v3/users/509486/reviews/received)
- "단순히 깔끔하고 예쁜 PPT를 만들어주신 게 아니라 … 연구의 출발점부터 이론적 배경, 선행연구, 인물 분석 … 각각의 성격에 맞게 디자인해주셔서, 단순한 템플릿이 아니라 제 발표를 위해 만들어진 자료라는 느낌" (대학원 발표) — [JSBRO reviews](https://api.soomgo.com/v3/users/12186878/reviews/received)
- "디자인도 전문적이고 고급스러운 느낌으로 … 내용 전달이 잘 되도록 구성까지 세심하게" — [JSBRO reviews](https://api.soomgo.com/v3/users/12186878/reviews/received)
- "다른 업체 … 퀄리티가 너무 안좋고 올드했어요 … 깔끔하고 컬러배합도 굿" — [ttnstudio reviews](https://api.soomgo.com/v3/users/3335810/reviews/received)
- "PPT의 레이아웃은 사람들의 시선, 말하고자 하는 핵심내용을 어디에 배치하느냐에 따라 청중의 집중도가 달라지고" — [ttnstudio reviews](https://api.soomgo.com/v3/users/3335810/reviews/received)
- "단순히 보기 좋게 만드는 수준을 넘어, 전체 흐름과 메시지 전달력까지 고려해서" — [디자인다온 reviews](https://api.soomgo.com/v3/users/2485966/reviews/received)
- "적절하고 깔끔한 디자인으로 내용의 가독성과 프레젠테이션 준비도를 높여주셨어요" — [디자인다온 reviews](https://api.soomgo.com/v3/users/2485966/reviews/received)
- "투자유치 관련 중요한 자료 … 깔끔하고 가독성 높게 제작" — [쏘울진 reviews](https://api.soomgo.com/v3/users/4306016/reviews/received)
- "짧은 PPT 장수 안에 내용을 콤팩트하게 … 간결하고 한 눈에 보기 쉽게 정리" — [쏘울진 reviews](https://api.soomgo.com/v3/users/4306016/reviews/received)
- "별다르게 수정할 것 없이 깔끔하고 세련되게" — [포코 reviews](https://api.soomgo.com/v3/users/8991971/reviews/received)
- "장황했던 내용도 깔끔하게 잘 정리" — [포코 reviews](https://api.soomgo.com/v3/users/8991971/reviews/received)
- "고딕 스타일과 색감이 마음에 들어서 이 고수분께 작업을 의뢰" — [피피티 마스터 reviews](https://api.soomgo.com/v3/users/9109501/reviews/received)

**Negative signal (PaperMaster, 1 ★):** "전문가 손길이 느껴지기 보단.. 급하게 만든 티가 났고 디테일한 작업이 부족했습니다." Rushed look and missing detail are what disappoint. — [PaperMaster reviews](https://api.soomgo.com/v3/users/11847857/reviews/received)

**Designers' own claims:**
- 디자인다온: "획일적인 템플릿이 아닌 … 가독성과 완성도: 내용의 핵심이 돋보이도록 정보의 흐름과 시…" — [디자인다온 profile](https://soomgo.com/profile/users/2485966)
- JSBRO: failures come from "'논리의 부재'와 '설득력 없는 스토리텔링'", and it refuses "템플릿에 끼워 넣는 디자인". — [JSBRO profile](https://soomgo.com/profile/users/12186878)
- A Soomgo article quotes a client who rejected free templates as "너무 뻔하고 특색 없어 보이더라고요". — [Soomgo brunch 1990](https://brunch.co.kr/@soomgo/1990)

### Inferences
- For a professor and mentor audience, the review language points to three goals:
  - Clean (깔끔): plenty of whitespace and few colors.
  - Readable at a glance (한눈에/가독성): one message per slide, with the key word highlighted.
  - Restructured into a logical flow (구성/흐름), not decorated.
- "Old-looking" (올드) is the explicit failure word. It usually means default Office shapes, heavy borders and dated gradients.
- Topic-matched tone (AKI's 학술대회 review; PaperMaster's "분야에 따른 대표 컬러") suggests Sightline should pick a palette that signals security/AI monitoring, such as deep navy plus one electric blue or cyan, and use it consistently.

### Gaps
- Reviews rarely name specific fonts, chart types or slide components. Design praise is mostly holistic, so links between specific components and satisfaction cannot be shown.
- Review photos (imageInfos) were mostly empty or redacted, so I could not see reviewed deliverables.

## Q5. What makes the top work look premium vs amateur?

### Takeaway
Premium work is systematic. The same header, the same card style, one hue with tints, one icon family, real photos or 3D renders, and hero numbers repeat on every slide. Weaker work shows template placeholders, duplicated slides, typos, clip-art people, small text over busy dark photos, and mixed visual languages.

### Cited Findings
**Premium markers:**
- The same header system and logo on every content slide (R1–R4, R9, R11, R15). — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg); [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- One-hue palettes with tints, plus gray used semantically for "others". — [R1](https://static.cdn.soomgo.com/upload/portfolio/d56e420e-a29d-4ccb-a36c-206723e20005.jpg)
- Coherent 3D or isometric illustration sets in the brand hue. — [R2](https://static.cdn.soomgo.com/upload/portfolio/082a2bf7-f97e-4145-85f9-fbaa6a5d711f.jpg); [R14](https://static.cdn.soomgo.com/upload/portfolio/03139c71-e956-477c-b65e-613817d2a69c.png)
- Full-bleed brand-gradient section dividers with a mini TOC. — [R4](https://static.cdn.soomgo.com/upload/portfolio/8059ae15-26c3-4ba9-9f08-8d59d55bd2c9.png)
- Large real photos with consistent grading: AKI's business deck uses only bright office photography. — [R3](https://static.cdn.soomgo.com/upload/portfolio/dfc3025a-9e7e-42ec-9df9-c833593099dc.jpg)
- Presentation of the work: decks are shown in iMac or laptop mockups on dark gradients, tilted perspective grids, and floating glass slides. This is portfolio marketing that signals premium. — [R5](https://static.cdn.soomgo.com/upload/portfolio/d8eb9664-28b1-45c0-bc64-6d8546041a1d.png); [R14](https://static.cdn.soomgo.com/upload/portfolio/7daad841-5cf8-4f1f-b1a2-7dabcfc4d807.png); [R15](https://static.cdn.soomgo.com/upload/portfolio/033b0027-71f6-40c0-a9d7-70ee1177598f.jpg)

**Amateur or weaker markers seen even in top-reviewed portfolios:**
- The typo "CHAPTHER 1" on a chapter divider. — [R12](https://static.cdn.soomgo.com/upload/portfolio/b7425430-98a0-4d00-8abb-3cd1ec316541.png)
- Placeholder text left in showcased slides ("# Paper Master" ×6; "PAPER MASTER" in every label). — [R8](https://static.cdn.soomgo.com/upload/portfolio/8d80f649-d8a6-4481-aeb5-892771d6b0ab.png); [R10](https://static.cdn.soomgo.com/upload/portfolio/dfff734b-2d60-426d-8126-bc8f63964b46.png)
- Duplicated slides inside one portfolio: the cover is repeated in R8 and R9, and "WE WILL ROCK YOU" is repeated in R13. — [R8 image 1](https://static.cdn.soomgo.com/upload/portfolio/edc9edcb-7013-4226-81d3-b5bf279d2dd8.png) vs [R8 image 2](https://static.cdn.soomgo.com/upload/portfolio/88faec67-e80d-41f9-a1d8-96cf2812b0d8.png); [R13](https://static.cdn.soomgo.com/upload/portfolio/0522aadd-5dcb-49d2-a3bb-2b991bc52130.png)
- Generic flat clip-art people in white cards on a dark photo background. — [R8](https://static.cdn.soomgo.com/upload/portfolio/edc9edcb-7013-4226-81d3-b5bf279d2dd8.png)
- Small, low-contrast body text over busy dark photos. — [R13](https://static.cdn.soomgo.com/upload/portfolio/0522aadd-5dcb-49d2-a3bb-2b991bc52130.png)
- Mixed styles in one deck: crypto 3D coins, flat illustration, a rainbow donut and white rounded cards together. — [R8](https://static.cdn.soomgo.com/upload/portfolio/edc9edcb-7013-4226-81d3-b5bf279d2dd8.png)
- Low-resolution or blurry imagery in a company intro. — [R11](https://static.cdn.soomgo.com/upload/portfolio/b160289a-d5f4-4692-8e25-31cb937fa23d.png)
- Customer complaint words for weak work: "올드" (ttn review) and "급하게 만든 티 … 디테일한 작업이 부족" (PaperMaster 1 ★). — [ttnstudio reviews](https://api.soomgo.com/v3/users/3335810/reviews/received); [PaperMaster reviews](https://api.soomgo.com/v3/users/11847857/reviews/received)

### Inferences
Concrete "Soomgo-premium" spec for Sightline. These are synthesized from the patterns above and are not any single designer's layout.
1. Cover: deep navy (#0C183C–#183084) with an abstract AI particle or network field, or a waveform turning into a CCTV grid. Left-aligned title block: small kicker ("마음AI 산학협력 중간발표"), bold title "Sightline", a 1-line subtitle, and an outlined pill with team/date.
2. Content pages: white or #F8FAFD.
   - Top-left breadcrumb: "02  문제 정의" with a bold number and regular label.
   - A hairline full-width rule.
   - Top-right "Sightline" wordmark and "05 / 19".
3. Headline: a one-sentence claim, 15–30 characters, with 1–2 keywords in the accent blue. An optional gray lead box gives a 1-line summary.
4. Cards: borderless tint fill (#F1F4F9 or a 6–8% blue tint), radius 12–16, padding about 24 px. Use a header pill for categories.
5. Numbers: one hero KPI per module, 48–72 pt, with the unit at about 40% size. Ours in the accent color, baselines in gray (#B8BEC8).
6. Diagrams: numbered pipeline nodes with a single accent connector line; a roadmap with a phase bar on top.
7. Icons: choose one family, either line (2 px stroke) or 3D renders. No emoji.
8. Section dividers: a full-bleed accent gradient (e.g. #2F5BEA→#1B2F8F) with a large section title and the mini agenda on the right.
9. Fonts: Pretendard is the only font explicitly evidenced here. It works for Bold/ExtraBold headings and Regular body. Keep at most 2 families.

### Gaps
- Could not verify whether the observed Soomgo "premium" looks match academic juries' or AI mentors' preferences specifically. Evidence is from business clients.
- Kmong portfolios were out of scope for this note; they are covered by the parallel researcher.
