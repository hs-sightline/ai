# Kmong (크몽) PPT design category: top-selling / top-rated designers' portfolios and the visual patterns they share

Scope: Kmong 디자인 > PPT·인포그래픽 (category id 106, 1,361 gigs on 2026-10-22). I looked at 18 top designers (best-selling by review count plus the highest-rated) and about 130 images: gig gallery and detail images, plus portfolio cover thumbnails. Many detail images are long composites that show 6 to 20 slides each, so several hundred slide thumbnails were seen in total. Soomgo is out of scope for this file.
Local image folder: `C:/Users/SAMSUNG/AppData/Local/Temp/claude/C--piaspace/c85d7154-0f92-4627-b253-af6f18e8d3e8/scratchpad/design_refs/kmong-top/`. It has 18 curated picks at the top level (`01_...` to `18_...`), and also `raw/`, which holds 204 gig images; `pf/`, which holds 174 portfolio thumbnails; and `sheets/`, which holds the contact sheets and zoomed crops. `raw/index.txt` and `portfolios.tsv` map each local file back to its CDN URL.

How I got the data: kmong.com search and category pages render on the client, so curl returned no gig list. The gig detail pages are server-rendered, though, so I fetched them with curl. The ranking came from the public JSON endpoint that the category page calls: `https://api.kmong.com/gig-app/category/v1/categories/106/gigs?page=1&perPage=40&sort=RANKING` (also `sort=RATINGS`). Images live on `static.cdn.kmong.com/gigs/...` (gig gallery and detail) and `static.cdn.kmong.com/members/portfolios/...` (portfolio thumbnails).

---

## Q1. Who are the top-selling and top-rated Kmong PPT designers, and what was sampled?

### Takeaway
The best-selling PPT gigs are clearly dominated by a handful of PRIME/MASTER-grade studios with hundreds to thousands of reviews and ratings of 4.8–5.0. Their public portfolios are mostly 회사소개서, IR, 제안서 and 정부지원사업 decks, and several are AI or tech decks that are very close to Sightline's subject.

### Cited Findings
- The category API (sort=인기순 "RANKING") returns 1,361 gigs for PPT·인포그래픽. The first 19 slots are paid (CPC/PLUS/ROOKIE ad types), and the organic list starts after them. — [Kmong category API](https://api.kmong.com/gig-app/category/v1/categories/106/gigs?page=1&perPage=40&sort=RANKING)
- Designers sampled (nickname / grade / rating / reviews at fetch time, all from the API above unless noted):
  - 심퍼니즘 (gig 59753), MASTER, 4.8 ★, 4,301 reviews. This is the category's largest seller. Its description claims "크몽 PRIME·MASTER 등급…10년 경력…누적 거래 4,600건+·평점 4.8(리뷰 4,100건+)", while its own sales GIF says "누적 프로젝트 5,600건+", so the self-reported counts conflict. — [gig 59753](https://kmong.com/gig/59753); [sales GIF](https://static.cdn.kmong.com/gigs/1FKJf1780233149.gif)
  - 올어바웃피피티 (66699), LEVEL3, 4.9 ★, 790 reviews. — [gig 66699](https://kmong.com/gig/66699)
  - 디자인디오 (442355), MASTER, 4.9 ★, 638 reviews. Self-described as "크몽 상위 1% PRIME". — [gig 442355](https://kmong.com/gig/442355)
  - 디자인스튜디오변형 (146913), 4.9 ★, 630 reviews. — [gig 146913](https://kmong.com/gig/146913)
  - Weaver1 (629928), MASTER, 4.9 ★, 497 reviews. — [gig 629928](https://kmong.com/gig/629928)
  - BetterSlide (252435), LEVEL3, 5.0 ★, 460 reviews. This is the top organic result under 평점순. — [gig 252435](https://kmong.com/gig/252435)
  - 스스로작가 (480574), 4.9 ★, 435 reviews. — [gig 480574](https://kmong.com/gig/480574)
  - 디자인티 / Design-t (291700), 4.9 ★, 375 reviews. Claims "세계 4대 디자인어워드 석권" (iF, red dot, IDEA, Good Design logos). — [gig 291700](https://kmong.com/gig/291700)
  - 에쏘피티랩 (321618), 4.9 ★, 363 reviews. — [gig 321618](https://kmong.com/gig/321618)
  - 볼드디자인그룹 (337195), 4.9 ★, 356 reviews. — [gig 337195](https://kmong.com/gig/337195)
  - 드로우업 (418932), 4.9 ★, 311 reviews. — [gig 418932](https://kmong.com/gig/418932)
  - 밸런스디자인 (79025), 4.9 ★, 278 reviews. Premium pricing, "장당 20,000원 부터". — [gig 79025](https://kmong.com/gig/79025)
  - 와피티 (584208), MASTER, 4.9 ★, 217 reviews. Its banner reads "prime 크몽 전문가 TOP 2%", which conflicts with 디자인디오's "상위 1%" wording for the PRIME tier. — [gig 584208](https://kmong.com/gig/584208); [detail image](https://static.cdn.kmong.com/gigs/BOf0t1779273272.png)
  - Eab (409484), 4.9 ★, 147 reviews. Claims "세계 디자인 어워드 3회 수상"; starts at 55,000원. — [gig 409484](https://kmong.com/gig/409484)
  - Also sampled: PPT 디자인 스튜디오 / 프레젠트 스튜디오 (234143, 4.92 ★, 360 reviews), 서희디자인 (558610, MASTER, 4.98 ★, 105 reviews), 아워즈디자인 (597137, 4.86 ★, 122 reviews), and the B2B/B2G gig 533004 (4.96 ★, 239 reviews). — [234143](https://kmong.com/gig/234143); [558610](https://kmong.com/gig/558610); [597137](https://kmong.com/gig/597137); [533004](https://kmong.com/gig/533004)
- Portfolio subjects that are directly relevant to Sightline (AI, tech, university, government evaluation):
  - 심퍼니즘: "초기창업패키지 AI 기업 발표자료", "대학 논문 연구발표 (서울대)", "R&D 사업계획서". — [59753 portfolio cover](https://static.cdn.kmong.com/members/portfolios/8VXfR1776920958.jpg)
  - 와피티: "IR ㅣAI 스타트업" (Metacrowd, 실시간 AI 보이스피싱 탐지 서비스 "그놈목소리") and "컨퍼런스 발표자료ㅣAI 스마트워크" (HANCOM). — [Metacrowd](https://static.cdn.kmong.com/members/portfolios/hk1zq1775555215.jpg); [Hancom](https://static.cdn.kmong.com/members/portfolios/vliRg1775555789.jpg)
  - 드로우업: "AI 에듀테크 정부지원사업 발표자료" (재도전성공패키지 발표평가). — [418932 portfolio](https://static.cdn.kmong.com/members/portfolios/IMxca1781091001.jpg)
  - 볼드디자인그룹: "학술대회 발표자료" (가톨릭대 은평성모병원). — [337195 portfolio](https://static.cdn.kmong.com/members/portfolios/JvtBl1775048810.jpg)
  - 서희디자인: "도시 데이터로 설계하는 외국인 맞춤형…AI 솔루션". — [558610 portfolio](https://static.cdn.kmong.com/members/portfolios/SoGwQ1776239027.jpg)
  - 아워즈디자인: "AI 기업 회사 제안서" and "AI 금융 인프라 기업 정부지원사업 제안서". — [597137 portfolio](https://static.cdn.kmong.com/members/portfolios/pXy4R1776177186.jpg)
  - 에쏘피티랩: "AIGuru 제조 지능화" deck. — [321618 image](https://static.cdn.kmong.com/gigs/rate/PN4281709191558.jpg)

### Inferences
- Review count is the only public proxy for sales volume. Kmong does not expose order counts in the API response I fetched, so "best-selling" here means "most reviews".
- The two AI decks by 와피티 and the 드로우업 정부지원사업 발표평가 deck are the closest analogues to Sightline (an AI product plus a formal evaluation audience). They are the best single references for tone.

### Gaps
- Full portfolio detail pages (all slides of each project) were not fetched. Only the cover thumbnail of each portfolio item and the gig detail composites were viewed, so inner-slide observations rely on those composites.
- The ranking order is a snapshot as of 2026-10-22. The 인기순 list also mixes in a randomization seed ("randomNumber" field), so the order may vary between requests.

---

## Q2. Cover composition, title treatment and section numbering

### Takeaway
Top designers' covers fall into four types: (a) a full-bleed or half photo/render behind a curved or diagonal mask, (b) a dark navy or black field with one glowing or 3D hero object, (c) a white field with a big left-aligned title and a 3D or mockup object on the right, and (d) a soft pastel mesh gradient with a tiny left-top title. Inside the deck, titles almost always use a small colored eyebrow label above a bold title, and a key phrase is highlighted in the accent color.

### Cited Findings
- **Photo plus curved mask** (white left, image right, swoosh edge). 심퍼니즘's 서울대 research cover is white on the left with a navy/red title ("재생과 암의 4D Epigenetic Landscape 연구단") and a bio-cell render on the right behind a curve. Its R&D cover uses the same curve over a landscape photo. — [59753 SNU](https://static.cdn.kmong.com/members/portfolios/8VXfR1776920958.jpg); [59753 R&D](https://static.cdn.kmong.com/members/portfolios/A9PyW1776818989.jpg)
- The same curved-photo cover appears in 디자인스튜디오변형's public deck (인제군, a navy curve over an aerial photo). — [146913 detail](https://static.cdn.kmong.com/gigs/UMlUT1741010060.jpg)
- **Dark field plus hero object.** 아워즈디자인's "Story Factory For The Next Generation" is pure black with a purple planet-edge glow and a small centered white title. 올어바웃피피티's IR covers are cinematic black scenes (wheel, space, car circuit). 에쏘피티랩's AIGuru cover is dark navy with a green bold wordmark and an isometric robot illustration. — [597137](https://static.cdn.kmong.com/members/portfolios/pXy4R1776177186.jpg); [66699 OWLS](https://static.cdn.kmong.com/members/portfolios/szKw81779175051.jpg); [321618](https://static.cdn.kmong.com/gigs/rate/PN4281709191558.jpg)
- **White plus big title plus object.** 와피티's Metacrowd AI cover is a white background with the title "실시간 / AI 보이스피싱 탐지 서비스 / 그놈목소리" in bold navy/blue on the left, and on the right a sound waveform that passes through a glossy 3D phone icon in a blue circle. Its HANCOM cover has a heavy black geometric title "Smart Work with AI 2025", a 3D faceted star on the right, and 일시/장소 info in small black label boxes. — [584208 Metacrowd](https://static.cdn.kmong.com/members/portfolios/hk1zq1775555215.jpg); [584208 Hancom](https://static.cdn.kmong.com/members/portfolios/vliRg1775555789.jpg)
- **Split panel (evaluation deck).** 드로우업's AI-edtech 발표평가 cover has a dark navy left panel with a small "2026년 재도전성공패키지 재창업자 선정 발표평가" kicker. Below that is a two-line title with the key terms in blue ("인지 진단 평가 모델 기반의 AI기술…'리스킷'") and a small meta table (과제번호 / 기술분야 / 기업명 / 신청 주관기관). The right panel is white with a phone mockup and a checklist of "현재까지 성과 / 협약기간 핵심 추진". — [418932](https://static.cdn.kmong.com/members/portfolios/IMxca1781091001.jpg)
- **Pastel mesh gradient.** BetterSlide's Loofit cover is a lavender-to-pink gradient with a tiny two-line title at top left and a logo at bottom left. 아워즈디자인's IR cover is a white-to-mint/sky gradient; its title is black on line 1 and accent blue on line 2 ("PFAS 규제 리스크의 전환, / 물 재이용에서 시작됩니다."). — [252435](https://static.cdn.kmong.com/members/portfolios/z0yTW1780389817.jpg); [597137](https://static.cdn.kmong.com/members/portfolios/Tdyi21767891205.jpg)
- **Academic cover.** 볼드디자인그룹's 학술대회 cover is white with a thick navy vertical bar at the left edge, a small kicker "PI 학술대회", and a heavy navy title "젊은 뇌졸중 환자의 비만관리 프로세스 개발". It has a team/author list in small text, a flat illustration on the right, and a faint line-network texture. — [337195](https://static.cdn.kmong.com/members/portfolios/JvtBl1775048810.jpg)
- **Public-sector proposal cover.** 서희디자인 uses a white field, a light-blue city-skyline line illustration, a navy bottom band and a bold blue title. — [558610](https://static.cdn.kmong.com/members/portfolios/SoGwQ1776239027.jpg)
- **In-slide title system: eyebrow plus title plus one-line message.**
  - 디자인스튜디오변형: a small teal eyebrow, then a mixed-weight title ("**경쟁사** 비교").
  - Design-t: a small English section word ("Problem", "Solution", "Competition", "Financial Plan") in blue above the Korean title.
  - 와피티: "01. 제안 배경 (Background)" at top left.
  — [146913](https://static.cdn.kmong.com/gigs/JwOCe1741010059.jpg); [291700](https://static.cdn.kmong.com/gigs/7kCen1780902962.jpg); [584208](https://static.cdn.kmong.com/gigs/cT22A1779273271.png)
- **Section numbering variants:**
  - Eab: "01 ———" with a long hairline rule, then "Brand | Brand Introduction".
  - BetterSlide (after-version): a vertical left rail of roman numerals I–VI with the current section highlighted.
  - 디자인스튜디오변형 (public deck): "01 사업개요" number chips.
  - 서희디자인 (research deck): "1.1 연구 목적" numeric headings.
  - Design-t's own page: ultra-thin oversized numerals "01 / 02 / 03" next to bold headings.
  — [409484](https://static.cdn.kmong.com/gigs/adajg1790735436.jpg); [252435](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png); [146913](https://static.cdn.kmong.com/gigs/UMlUT1741010060.jpg); [558610](https://static.cdn.kmong.com/gigs/yRjk41726664766.png); [291700](https://static.cdn.kmong.com/gigs/PNwxj1780902962.jpg)

### Inferences
- Tally across the 18 designers' observed covers (my visual count; one designer can be counted in several types):
  - Photo or render with a mask or overlay: about 11/18.
  - Dark navy or black cover: about 8/18.
  - White plus big type plus object: about 5/18.
  - 3D glossy object as the hero: about 6/18.
  - Pastel or mesh gradient: about 4/18.
  - Plain solid-color cover with nothing else: rare (about 2/18, e.g. 321618 "Bluezonwide", 252435 PCCP).
- For a university-industry AI midterm deck, the most transferable cover types are 와피티's white plus waveform/3D-mic-icon cover (voice AI) and 드로우업's split navy evaluation cover with a meta table. Both carry an "evaluation" register without looking like marketing.

### Gaps
- Exact pixel sizes and margins could not be measured, because covers were mostly seen inside device mockups at an angle.

---

## Q3. Typography: Korean font families, weights and type scale

### Takeaway
Top sellers use only commercially-free fonts. The two explicitly named are **Pretendard** and the PPT-oriented **Freesentation (프리젠테이션)** / **Paperlogy (페이퍼로지)** family, plus Noto Sans CJK. Visually, the dominant look is a geometric/neo-grotesque Korean sans at ExtraBold/Bold for titles and Regular/Light for body. Mixed weights inside one title line are a signature move.

### Cited Findings
- 볼드디자인그룹 states its default fonts: "기본 사용폰트 : 프레젠테이션, 프리텐다드, Noto Sans CJK 중에서 사용"; it works in PowerPoint 365 with Photoshop and Illustrator for support. — [gig 337195](https://kmong.com/gig/337195)
- 아워즈디자인's portfolio cover is captioned "with PAPERLOGY", so Paperlogy is the deck font. — [597137 portfolio](https://static.cdn.kmong.com/members/portfolios/Tdyi21767891205.jpg)
- Paperlogy combines G마켓산스 Hangul with Montserrat Latin, can be embedded in PowerPoint, is about 660KB (vs. 2.4MB for Gmarket Sans), and supports tabular (fixed-width) numerals. Freesentation (프리젠테이션) is a free commercial-use font of about 600KB with tabular numerals, made for PPT. — [kgoon-Log on Paperlogy](https://www.kang2oon.com/entry/%ED%94%84%EB%A6%AC%EC%A0%A0%ED%85%8C%EC%9D%B4%EC%85%98-%ED%8A%B9%ED%99%94-%ED%8F%B0%ED%8A%B8-%EB%91%90%EB%B2%88%EC%A7%B8-%ED%8E%98%EC%9D%B4%ED%8D%BC%EB%A1%9C%EC%A7%80Paperlogy-%ED%8F%B0%ED%8A%B8); [freesentation.blog](https://freesentation.blog/paperlogyfont); [kgoon-Log on Freesentation](https://www.kang2oon.com/entry/%ED%94%84%EB%A0%88%EC%A0%A0%ED%85%8C%EC%9D%B4%EC%85%98%EC%97%90-%ED%8A%B9%ED%99%94%EB%90%9C-%ED%8F%B0%ED%8A%B8-%ED%94%84%EB%A6%AC%EC%A0%A0%ED%85%8C%EC%9D%B4%EC%85%98Freesentation)
- Font licensing statements from designers:
  - 에쏘피티랩: "라이센스 계약이 되어있는 유료 이미지와 무료 폰트만 사용" — [321618](https://kmong.com/gig/321618)
  - 드로우업: "사용 폰트 : 무료 폰트 사용" — [418932](https://kmong.com/gig/418932)
  - 스스로작가: "상업적 이용이 가능한 무료 폰트, 무료 이미지" — [480574](https://kmong.com/gig/480574)
  - 와피티: "상업적 이용이 가능한 무료 폰트와 이미지 소스를 기준으로 작업" — [584208](https://kmong.com/gig/584208)
  - 올어바웃피피티: "폰트: 상업적으로 사용 가능한 무료 폰트" — [66699](https://kmong.com/gig/66699)
  - Design-t: "폰트 : 무료 / 이미지·아이콘·일러스트 : 유료" — [291700](https://kmong.com/gig/291700)
- Several sellers deliver the font files along with the PPT, for example BetterSlide: "PPT 원본 파일 및 사용된 폰트 파일은 작업 완료 후 모두 전달". — [252435](https://kmong.com/gig/252435)
- Mixed weight within a title:
  - 디자인스튜디오변형: "이번 여름은 **들림**하세요!", with the bold keyword and the rest in Light.
  - Eab: "**Arvynel** | Brand Introduction".
  - Design-t: "YouTube is **the New Hollywood**", with the accent words in red bold.
  — [146913 cover](https://static.cdn.kmong.com/members/portfolios/115S41693759097.jpg); [409484](https://static.cdn.kmong.com/gigs/adajg1790735436.jpg); [291700](https://static.cdn.kmong.com/gigs/7kCen1780902962.jpg)

### Inferences
- Visual impressions, not confirmed by metadata:
  - Most body slides look like Pretendard or a Pretendard-like neo-grotesque.
  - Heavy display titles (볼드디자인그룹's academic cover, 와피티's Hancom cover, 심퍼니즘's sales GIFs) look like Gmarket Sans Bold or Paperlogy ExtraBold class.
  - English wordmarks use geometric sans with letter-spacing (Eab "ARVYNEL", Design-t "ABOUT US", "Style Gallery").
- Type-scale estimates for a 1920×1080 slide, from screenshot proportions: cover title about 64–96 px ExtraBold; slide title about 32–40 px Bold; eyebrow about 14–16 px in the accent color; body about 14–18 px Regular; KPI numerals about 48–80 px Bold with a unit at 40–50 % of that size. These are estimates only.
- Our current Noto Sans KR is acceptable (볼드디자인그룹 lists Noto Sans CJK), but Pretendard is the more common modern default. Paperlogy/Freesentation are PPT-specific options with tabular numerals, which helps KPI tables.

### Gaps
- No designer published a full type spec. Exact font identification from raster images is not reliable, and the weight/size numbers above are visual estimates.

---

## Q4. Color palettes, accent usage and backgrounds

### Takeaway
Every top designer's deck runs on one brand hue plus neutrals. The accent marks the single most important thing on a slide: the "our" column, the key number, the highlighted title phrase, or the current step. Neutrals stay gray, and backgrounds are white, off-white or tinted near-white. Dark navy/black is used for covers, section dividers and "premium" after-versions. Hex values below were sampled from the JPEGs and are approximate.

### Cited Findings
- **디자인스튜디오변형 (146913).** One hue per deck: a teal→blue deck, a purple deck, an orange deck, a navy/blue public deck, and a grayscale neumorphic deck. Sampled accents: teal #30B4A8 / blue #309CD8 (comparison table, arcs); royal blue #24379E with sky #36A9EF (Dr.MOA cover). — [146913 detail](https://static.cdn.kmong.com/gigs/JwOCe1741010059.jpg); [Dr.MOA](https://static.cdn.kmong.com/members/portfolios/pwem61693758451.jpg)
- **BetterSlide (252435).** Its before→after shows a different single hue per client:
  - deep green #009060 on a mint-tinted background #EFF8E3 (white cards on it)
  - amber #FCB400 with charcoal for donut charts
  - orange #D85400 hotspots on a charcoal #262626 map slide
  - Its portfolio grid also shows coral-pink, purple-on-black, KB yellow and green decks.
  — [252435 detail](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png)
- **와피티 (584208).**
  - After-version slides: black/near-black backgrounds with neon lime #E4FC24 highlight labels and blue #3CA8FC numbered markers.
  - TAM/SAM/SOM slide: pale blue-white background, concentric blues #A8C0E4 → #2454F0.
  - Hancom cover: deep indigo #31316D, violet #5751BB, periwinkle #90A1D5.
  — [584208 detail](https://static.cdn.kmong.com/gigs/cT22A1779273271.png); [Hancom](https://static.cdn.kmong.com/members/portfolios/vliRg1775555789.jpg)
- **Public, academic and evaluation decks use navy plus light blue:**
  - 서희디자인 #1F5086 / #184884 with light gray #EFEFF0
  - 볼드디자인그룹 navy #18306C with light blue #9CC0E4
  - 드로우업 evaluation cover: navy-black #101922 + white, with blue text highlights
  - 에쏘피티랩 AIGuru: navy #132634, blue #006CC0, green #00A848
  — [558610](https://static.cdn.kmong.com/members/portfolios/SoGwQ1776239027.jpg); [337195](https://static.cdn.kmong.com/members/portfolios/JvtBl1775048810.jpg); [418932](https://static.cdn.kmong.com/members/portfolios/IMxca1781091001.jpg); [321618](https://static.cdn.kmong.com/gigs/rate/PN4281709191558.jpg)
- **Weaver1's own sales imagery** uses a bright blue #31A2FF with a pale blue #D1E9FD tint plus black sections. Its portfolio grid shows navy/electric-blue tech decks with circuit/network imagery. — [629928 detail](https://static.cdn.kmong.com/gigs/gQbiy1767760637.jpg); [629928 portfolio grid](https://static.cdn.kmong.com/gigs/b9VFs1767760645.jpg)
- **Design-t's project decks:** white slides with a single red accent (KPI numbers "$303T", "433M", red edge blocks), or white with a single blue accent (COILS: Problem / Solution / Competition / Financial Plan). — [291700 detail](https://static.cdn.kmong.com/gigs/7kCen1780902962.jpg)
- **Chart color rule.** 에쏘피티랩's Bluezonwide bar chart uses gray bars for past years and saturated blue for recent/target years. Its AIGuru inner slide uses one blue donut (76%) plus a light-blue area line. — [321618 Bluezonwide](https://static.cdn.kmong.com/gigs/rate/VZsKv1714443500.jpg); [321618 AIGuru](https://static.cdn.kmong.com/gigs/rate/PN4281709191558.jpg)

### Inferences
- Background split across the inner slides I saw, as a visual estimate: white or off-white (#F4–#FA gray) in roughly 70 %; tinted near-white of the brand hue (mint, lavender, pale blue) in about 15 %; dark navy/black in about 15 %, used for covers, dividers and the "premium" look.
- Sightline's light-blue/navy direction already matches the most common register for public, academic and AI-tech decks. What it lacks is a single saturated accent used sparingly, plus a dark navy cover or divider for contrast. One possible system: navy #101922–#18306C, an electric blue #2454F0–#3CA8FC accent, and a gray scale for everything non-key. An optional neon-lime (#E4FC24-type) "AI highlight" could be used only on dark slides, following 와피티.

### Gaps
- Hex values come from compressed JPEG/PNG mockups, often with lighting or reflections, so treat them as ±10 % estimates rather than brand specs.

---

## Q5. Body-slide components: cards, icons, KPIs, tables, charts, flows, timelines, personas, before→after, footers, density

### Takeaway
Premium body slides turn text into structured, visual objects:
- borderless white rounded cards on a tinted background
- line icons in content and 3D objects only as hero art
- oversized KPI numerals with small units
- comparison tables with one raised, highlighted "our" column
- numbered step badges, hub-and-spoke or stacked-layer diagrams
- a consistent eyebrow / title / logo / page-number frame

### Cited Findings
- **Cards.**
  - BetterSlide's after-versions put white rounded cards (large radius, no visible border) on a mint-tinted background, with pill-shaped outlined tags and a gray → green "기존 방식 → 변화된 방식" circle pair.
  - Its Alibaba slide uses a rounded outlined card with step badges.
  - 스스로작가 and 디자인스튜디오변형 decks use the same white-card-on-light-gray pattern.
  — [252435](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png); [480574](https://static.cdn.kmong.com/gigs/q05xl1747970752.png); [146913](https://static.cdn.kmong.com/gigs/JwOCe1741010059.jpg)
- **KPI emphasis.**
  - BetterSlide: a row of 4 cards, each with a label, a small icon and a big number plus a small unit ("21개 기관 / 436회 / 345회 / 22회"); its pink deck shows "160+ / 41만 / 78만 / 65%".
  - 디자인스튜디오변형: concentric arcs with white circular callouts "22.9% / 19% / 18.3%".
  - Design-t: red "$303T / 433M" and "1,100+ / 436,800+" on a photo strip.
  — [252435 KPI image](https://static.cdn.kmong.com/gigs/Fhbyu1735542853.jpg); [252435 portfolio composite](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png); [146913](https://static.cdn.kmong.com/gigs/JwOCe1741010059.jpg); [291700](https://static.cdn.kmong.com/gigs/7kCen1780902962.jpg)
- **Tables.** 디자인스튜디오변형's "경쟁사 비교" puts row labels in a teal-filled left column. Competitor columns use gray check icons. The "our" column is a raised blue pillar that extends above and below the table, with white checks. One row is lifted as a white card with a shadow. — [146913](https://static.cdn.kmong.com/gigs/JwOCe1741010059.jpg)
- **Charts.**
  - BetterSlide: donut charts in amber + charcoal with the key % in a callout.
  - 에쏘피티랩: gray-then-blue bars, one blue donut.
  - 디자인스튜디오변형 (foodduck): orange bar + line combo; (Dr.MOA) pill-shaped horizontal bars.
  — [252435](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png); [321618](https://static.cdn.kmong.com/gigs/rate/VZsKv1714443500.jpg); [146913](https://static.cdn.kmong.com/gigs/UMlUT1741010060.jpg)
- **Architecture/system diagrams.**
  - 와피티 rebuilt a table titled "8-Layer 아키텍처: 레고처럼 조립하는 AI" as a stack of 8 translucent 3D layers in the center. Numbered callouts ① 데이터 … ⑧ 모니터링 alternate left and right, with neon-lime labels on black.
  - BetterSlide's business-model diagram has a central green rounded-square logo hub with actors as pill nodes (round avatar icons). Flows are shown by labeled arrows in green text (광고료, 굿즈 구매비, 수익 & 원고료).
  — [584208](https://static.cdn.kmong.com/gigs/cT22A1779273271.png); [252435 ecosystem](https://static.cdn.kmong.com/gigs/rate/lKeSn1614194477.png)
- **Market sizing.** 와피티's TAM/SAM/SOM is drawn as concentric semicircles rising from the bottom edge, with outlined callout boxes connected by thin leader lines. — [584208](https://static.cdn.kmong.com/gigs/cT22A1779273271.png)
- **Process/flow.**
  - Weaver1: vertical "STEP 01 … STEP 05" pill badges on stacked translucent bars with a down arrow.
  - 와피티: horizontal dark cards with 3D icons, connected by chevrons.
  - Design-t: circles "1차소통 → 2차소통 → 3차소통 → FINAL", with the current one filled dark.
  - 디자인스튜디오변형: hexagon chains and three-circle chains in the purple deck.
  — [629928](https://static.cdn.kmong.com/gigs/xk7vp1767760643.jpg); [584208](https://static.cdn.kmong.com/gigs/BOf0t1779273272.png); [291700](https://static.cdn.kmong.com/gigs/PNwxj1780902962.jpg); [146913](https://static.cdn.kmong.com/gigs/JwOCe1741010059.jpg)
- **Timeline.** Design-t's "Financial Plan" uses a horizontal year axis (2025–2029) with blue nodes. 서희디자인's template set includes dark-navy timelines with arrow chevrons. — [291700](https://static.cdn.kmong.com/gigs/7kCen1780902962.jpg); [558610](https://static.cdn.kmong.com/gigs/yRjk41726664766.png)
- **Persona / user voice.**
  - 디자인스튜디오변형's Dr.MOA deck has a three-persona row (illustrated people in rounded cards with captions).
  - 와피티's "고객 VOC" slide places two quote bubbles over a darkened train photo, with a center "고객 VOC" people icon and a red alert bar at the bottom for the pain point.
  — [146913](https://static.cdn.kmong.com/gigs/UMlUT1741010060.jpg); [584208](https://static.cdn.kmong.com/gigs/cT22A1779273271.png)
- **Before → After / As-Is → To-Be inside decks.** BetterSlide's gallery thumbnail shows an "As-is → To-be" card pair under "기술 도입에 따른 변화". Its mint slide shows a gray "기존 방식" circle → a filled green "변화된 방식" circle. — [252435 thumbnail](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png)
- **Icons.** Inside content slides, icons are thin line or duotone (Design-t, 서희디자인, BetterSlide's ecosystem). Glossy 3D clay/glass icons appear mainly on covers or hero areas (Metacrowd phone, Dr.MOA hand, 들림 bell, KustodyFi glass tile) and on the designers' own sales pages. — [291700](https://static.cdn.kmong.com/gigs/7kCen1780902962.jpg); [558610](https://static.cdn.kmong.com/gigs/rxT8q1726664763.png); [584208](https://static.cdn.kmong.com/members/portfolios/hk1zq1775555215.jpg); [597137 KustodyFi](https://static.cdn.kmong.com/members/portfolios/efvKG1789178132.jpg)
- **Frame/footer.** Inner slides consistently have a client logo at top right ("초록우산", "Alibaba.com", "Softment", "KORAIL"), a small eyebrow and title at top left, and a small page number at bottom right. 와피티 page numbers are visible ("10", "12"). — [252435](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png); [584208](https://static.cdn.kmong.com/gigs/cT22A1779273271.png)
- **Density.** BetterSlide's problem list includes "내용이 많아질수록 디자인 정리가 되지 않는다". 드로우업 describes "정보를 정리하는 자료 – 신뢰 기반형 디자인: 표·그래프 중심의 안정감 있는 구성" for reports and "배움을 위한 자료 – 정보량을 조절해 발표자는 말하기 편하고". 서희디자인's research/논문 template is visibly text-dense but structured with numbered headings. — [252435](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png); [418932](https://static.cdn.kmong.com/gigs/bD44A1747458405.jpg); [558610](https://static.cdn.kmong.com/gigs/yRjk41726664766.png)

### Inferences
- Estimated text density from screenshots: premium IR/소개서 body slides carry about 30–80 Korean words (one headline sentence plus 3–4 short blocks). Research and public-sector decks run about 100–200 words but always chunk them into numbered sub-blocks. These are estimates.
- Component frequency across the 18 designers (visual tally):
  - one-accent highlight system: about 15/18
  - white or tinted cards: about 12/18
  - big KPI numerals: about 8/18
  - numbered step process: about 8/18
  - photo with overlay text: about 8/18
  - 3D hero object: about 6/18
  - concentric arc/donut KPI: about 5/18
  - hub-and-spoke/system diagram: about 3/18
  - persona cards: about 2/18
  - roman-numeral side nav: 1/18
- Direct mappings to Sightline slides:
  - voice → STT → fine-tuned sLLM → function call → CCTV app: 와피티's stacked-layer diagram or BetterSlide's hub-and-spoke flow
  - accuracy/latency KPIs: big numerals with units, plus gray-vs-accent bars against baselines
  - 기존 관제 방식 vs Sightline: the raised "our column" comparison table or a gray→accent As-Is/To-Be pair
  - 시설 관리자 persona: illustrated persona cards or a VOC quote slide
  - schedule: a horizontal timeline with the current milestone filled

### Gaps
- Card corner radii, shadow values and grid columns could not be measured precisely from mockup photos. No designer publishes their grid; the margins I observed look like about 5–7 % of slide width but are not verified.

---

## Q6. What makes top-rated decks look premium vs. amateur (by designers' own before/after evidence)

### Takeaway
Top sellers market themselves on structure, not decoration: "슬라이드를 꾸미지 않습니다". Their before→after pairs show the same transformation every time. A text table or bullet dump becomes one key message plus a visual structure (diagram, cards or KPI), with one accent color, clean alignment and consistent framing. The "amateur" examples they show have gradient/bevel title bars, clip-art, red text emphasis inside dense paragraphs, centered clutter and template look.

### Cited Findings
- 심퍼니즘 checks three criteria: "핵심 메시지가 선명하게 보이는가 / 말하지 않아도 흐름이 이해되는가 / 보는 사람이 고개를 끄덕이는가". Its process is "STEP 1. 목적 × 구조 설계 … 결론 우선 배치 + 핵심 포인트를 미리 결정", "STEP 2. 흐름 × 메시지 정리", and it says "심퍼니즘은 슬라이드를 꾸미지 않습니다". — [59753 GIF](https://static.cdn.kmong.com/gigs/sBPWF1780233863.gif); [59753 GIF 2](https://static.cdn.kmong.com/gigs/1FKJf1780233149.gif); [59753 GIF 3](https://static.cdn.kmong.com/gigs/TJk8q1780233149.gif)
- Weaver1: "WEAVER은 슬라이드를 꾸미지 않습니다. 판단이 일어나는 흐름을 설계합니다", "의사결정자가 고민하지 않게 만드는 구조 (WHAT → WHERE → WHEN)", "화려한 PPT가 결정을 보장하지는 않습니다". — [629928](https://static.cdn.kmong.com/gigs/gQbiy1767760637.jpg)
- BetterSlide lists why AI-generated or plain decks fail:
  - "내용 정리는 된 것 같은데 어딘가 어색하다"
  - "내용이 많아질수록 디자인 정리가 되지 않는다"
  - "맥락을 자세히 이해하지 못해 설득력이 떨어진다"
  - "우리 회사만의 강점과 색깔이 보이지 않는다"
  - "디자인 통일감과 디테일한 정렬이 부족하다"
  It contrasts "AI 툴: 빠른 초안 / 일반적인 구성 / 획일적인 스타일 / 부족한 디테일 / 템플릿 중심" with "베러슬라이드: 완성도 높은 디자인 / 내용에 맞는 구성 / 브랜드 1:1 맞춤 / 세밀한 디테일 작업 / 콘텐츠 중심". Its philosophy: "불필요한 요소를 덜어내, 핵심 메시지가 돋보이도록". — [252435 detail](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png)
- BetterSlide's before→after pairs:
  - A gray, table-heavy slide with clip-art becomes a mint-tinted slide with two white cards and illustrated steps.
  - A text-dense slide with pie charts becomes a slide with a side-nav rail, amber donuts and step badges.
  - A gray map with a bar list becomes a charcoal map with orange hotspots and one emphasized headline phrase ("200개 이상의 국가").
  — [252435](https://static.cdn.kmong.com/gigs/LTEqn1780384877.png)
- 와피티's before→after: a raw table becomes the 8-layer 3D stack; a text-only 시장현황 becomes TAM/SAM/SOM arcs; a text-only 제안배경 becomes a photo plus VOC quotes plus a red problem bar. — [584208](https://static.cdn.kmong.com/gigs/cT22A1779273271.png)
- 드로우업 shows three anonymized "이런 상황 익숙하지 않으신가요?" amateur slides:
  - gradient/bevel title bars with an old-style banner ("Innovation & Creative")
  - a centered text block with red emphasis lines
  - a dense paragraph wall
  Captions: "멋진 비전을, 초라한 디자인이 가릴 때", "좋은 콘텐츠가 발표용 자료에서 무너질 때", "수많은 정보가 산만하게 흩어질 때". — [418932](https://static.cdn.kmong.com/gigs/mSe9x1747458400.jpg)
- Process norms among top sellers: a 2–3 page sample (시안) confirming "표지, 색상, 컨셉" before full production (와피티 "1차 시안 전달 - 표지, 색상, 컨셉 3장"; Eab "시안 2-3p 발송"; 밸런스디자인 "3~5페이지 컨셉, 폰트, 색상이 담긴 디자인 일부분을 샘플"). — [584208](https://static.cdn.kmong.com/gigs/BOf0t1779273272.png); [409484](https://kmong.com/gig/409484); [79025](https://kmong.com/gig/79025)
- Presentation of the work itself: almost all portfolio thumbnails show slides inside device or print mockups (iMac, MacBook, iPad, spiral catalog, floating perspective stacks on light gray), often with a "CLIENT / KEYWORD" header (심퍼니즘). — [59753](https://static.cdn.kmong.com/members/portfolios/uP13V1777212431.jpg); [409484](https://static.cdn.kmong.com/gigs/adajg1790735436.jpg); [321618](https://static.cdn.kmong.com/gigs/rate/PN4281709191558.jpg)

### Inferences
- **Premium markers** (recurring across sources):
  - one accent hue applied with discipline
  - generous whitespace and left alignment
  - eyebrow + title + one-sentence takeaway on every slide
  - text converted into diagrams, cards or KPI numerals
  - gray for context and the accent for the key item
  - consistent logo and page-number frame
  - high-quality photo or 3D hero imagery used only on covers and dividers
  - mixed-weight titles
  - dark cover or divider slides for rhythm
- **Amateur markers:**
  - bevel/gradient title bars and WordArt-style banners
  - clip-art and generic stock people
  - many competing colors, or red text for emphasis in body copy
  - full-text tables, and bullet walls without hierarchy
  - centered everything
  - inconsistent spacing and alignment
  - template look ("획일적인 스타일")
  - decoration with no structural role
- For Sightline, the current "white cards with #BDD1E1 borders and status chips" reads as functional. To move toward the Kmong-premium register:
  - drop the borders in favor of white cards on a pale tinted background, or soft shadows
  - add a dark navy cover and section dividers
  - introduce one saturated accent for "the key thing per slide"
  - turn the pipeline and comparison slides into diagrams
  - make the metrics large numerals

### Gaps
- The before/after pairs are the designers' own marketing, so they are curated and selection-biased. I found no independent study tying these visual traits to ratings or sales; the link is inferred from what the top sellers choose to show and say.
