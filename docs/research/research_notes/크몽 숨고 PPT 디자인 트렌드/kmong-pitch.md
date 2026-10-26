# Kmong (크몽) IR · 사업계획서 · 정부지원사업 · 공모전 · 발표 PPT: design patterns from real portfolios

Scope: Kmong gigs and portfolio pages for IR, 사업계획서, 정부지원사업, 공모전 and 발표자료 work, read for decks that present technology, data, processes and results. Method: I fetched the gig and portfolio HTML with curl and pulled image URLs from static.cdn.kmong.com and d2v80xjmx68n4w.cloudfront.net. I downloaded 230+ images into `C:/Users/SAMSUNG/AppData/Local/Temp/claude/C--piaspace/c85d7154-0f92-4627-b253-af6f18e8d3e8/scratchpad/design_refs/kmong-pitch/` (raw/, raw3/, with viewable crops in view/, view3/, strips2/, crops/). I opened about 75 of them. Together they cover **22 Kmong sellers or portfolio pages**. 17 of those show real slide designs; the other 5 are cover thumbnails or blurred work. All hex values were sampled from the pixels with PIL, unless a value is marked as an eyeball estimate. The tallies below use N = 17 deck sources.

---

## Q1. Which Kmong references were examined, and how credible are they (sales, ratings)?

### Takeaway
The sample covers Kmong's highest-volume PPT sellers and two specialists: one for public-sector and government-support decks, one for IR decks built in Figma. Review counts and sales act as the "top-rated or best-selling" proxy. Kmong's search and category listings render client-side, so they gave no ranking order.

### Cited Findings
- **심퍼니즘 / SIMFUNISM** (gig 59753): 4.9 average from 4,299 reviews, 4,727 sales, from ₩8,000, MASTER tier, 22 portfolios. This is the largest seller in the sample. — [Kmong gig 59753](https://kmong.com/gig/59753)
- Gig 480574 (회사소개서·IR·투자 제안서): 5.0 average from 434 reviews, 701 sales, 29 portfolios. — [Kmong gig 480574](https://kmong.com/gig/480574)
- **present studio** (gig 234143): 4.92 from 360 reviews, 629 sales. — [Kmong gig 234143](https://kmong.com/gig/234143)
- **"Designed by Garden"** (gig 94508, 투자IR·지원사업 발표): 4.96 from 275 reviews, 316 sales. This is the premium tier at **from ₩555,000**. — [Kmong gig 94508](https://kmong.com/gig/94508)
- **김뚝딱뚝딱** (gig 481746): 4.98 from 263 reviews, 313 sales, 75 portfolios. — [Kmong gig 481746](https://kmong.com/gig/481746)
- **인피니크 디자인** (gig 633865, "글로벌 No.1 브랜딩 에이전시 출신"): 5.0 from 38 reviews. — [Kmong gig 633865](https://kmong.com/gig/633865)
- **윤앤디자인그룹** (gig 269440): public-sector specialist. A web-search summary of the gig says it has done about 1,000 projects over 18+ years for 서울시, 과기정통부, 삼성전자 and others. The gig itself shows 2 reviews. — [Kmong gig 269440](https://kmong.com/gig/269440)
- Gig 432911 (사업계획서·IR): 4.83 from 43 reviews. — [Kmong gig 432911](https://kmong.com/gig/432911)
- Gig 445610 (사업계획서 PPT/HWP): 4.95 from 65 reviews. — [Kmong gig 445610](https://kmong.com/gig/445610)
- **PPT디자인팀** (gig 495524, 정부지원사업 전문): 4.88 from 18 reviews. — [Kmong gig 495524](https://kmong.com/gig/495524)
- **zibyo studios** (gig 660652, "IR PPT / 회사소개서를 피그마로"): 5.0 from 7 reviews. This one designs IR decks in Figma. — [Kmong gig 660652](https://kmong.com/gig/660652)
- **PPT해결사** (gig 358110): 5.0 from 42 reviews. — [Kmong gig 358110](https://kmong.com/gig/358110)
- **ListennDesign** (gig 292719, 기업·공공기관): 4.9 from 39 reviews. — [Kmong gig 292719](https://kmong.com/gig/292719)
- Bid-proposal (입찰) seller (gig 697573). Its portfolio images are blurred, so I used it only for mood. — [Kmong gig 697573](https://kmong.com/gig/697573)
- Portfolio pages carry machine-readable style descriptors in their meta descriptions:
  - "IR·사업계획서 PPT · 오렌지 포인트 · 미니멀 그리드 · 인포그래픽 구성 … 업종: IT·미디어 · 스타일: 단순한, 현대적인" — [Kmong portfolio 86259](https://kmong.com/portfolio/view/86259)
  - "정부지원 소개서 PPT · 파랑 톤 · 카드형 인포그래픽" — [Kmong portfolio 242259](https://kmong.com/portfolio/view/242259)
  - "공공기관 사업계획서 · 청록 블루 톤 · 에너지/정책 인포그래픽 · 3D 목업 표지" — [Kmong portfolio 124530](https://kmong.com/portfolio/view/124530)
  - "기관소개PPT · 공공기관 IR · 16:9 와이드 · 파랑 톤 인포그래픽" — [Kmong portfolio 107528](https://kmong.com/portfolio/view/107528)
  - "WAUG IR PPT · 화이트 미니멀 레이아웃 · 핑크 포인트" — [Kmong portfolio 168350](https://kmong.com/portfolio/view/168350)
  - "IR 피치덱 · 시장그래프·문제정의·제품 소개 · 파란 톤 인포그래픽" — [Kmong portfolio 214673](https://kmong.com/portfolio/view/214673)
  - "법률·세무 PPT 표지/목차 · 네이비 그라데이션 · 도시 사진 배경 · 2분할 편집" — [Kmong portfolio 29532](https://kmong.com/portfolio/view/29532)
  - "명품 플랫폼 사업계획서 · 금박 타이틀 · 네이비-베이지 대비 · 데이터 차트" — [Kmong portfolio 64790](https://kmong.com/portfolio/view/64790)

### Inferences
- Blue or navy is named in 5 of the 8 portfolio descriptors. The other "point" colours are orange, pink and gold. Kmong's own taxonomy describes these decks as one tone plus one point colour, laid out on a card or infographic structure.
- The very large sellers (심퍼니즘, gig 480574) show a uniform "house style" across clients. That sameness is part of what reads as professional: one grid and one header system, reused everywhere.

### Gaps
- Kmong search and category pages (`/search?keyword=…`, `/category/…`) are rendered client-side (React Server Components), and curl returned no gig list. I could not get Kmong's own ranking order, so review counts stand in for "best-selling".
- The search-result summaries also mention **스피드 PPT**. The gig 59753 meta description begins with "스피드 PPT", and its detail images are branded "심퍼니즘 / SIMFUNISM", so these seem to be one seller. I could not confirm this beyond those two pages.

---

## Q2. Cover (표지) composition

### Takeaway
The dominant cover is a **photo or 3D object cut by a large geometric mask** (curve, diagonal or circle) on one side, with a **left-aligned text block** on white or a solid colour. Covers that use only big typography are a minority, and they are for brand-led decks. Dark navy or black covers with a 3D or tech image are the norm for AI and tech decks.

### Cited Findings
- **Photo or 3D-object covers appear in 12 of 16 sources** with a visible cover: 59753, 481746, 94508, 234143, 269440, 432911, 445610, 358110, 480574, 660652, 214673 and 64790. Sources: [59753](https://kmong.com/gig/59753), [481746](https://kmong.com/gig/481746), [94508](https://kmong.com/gig/94508), [234143](https://kmong.com/gig/234143), [269440](https://kmong.com/gig/269440), [432911](https://kmong.com/gig/432911), [445610](https://kmong.com/gig/445610), [358110](https://kmong.com/gig/358110), [480574](https://kmong.com/gig/480574), [660652](https://kmong.com/gig/660652), [portfolio 214673](https://kmong.com/portfolio/view/214673), [portfolio 64790](https://kmong.com/portfolio/view/64790).
- **Masked photo** (curved, diagonal or circular crop that leaves the left 45–55% for text) appears in 4 sellers:
  - 59753 uses a curved mask on 한솔감정평가법인 and a diagonal glass-shard mask on the 2026 민관협력 오픈이노베이션 deck. — [image](https://static.cdn.kmong.com/members/portfolios/399tu1777076320.jpg), [image](https://static.cdn.kmong.com/members/portfolios/ABuUi1777075480.jpg)
  - 94508 cuts a diagonal photo panel for the 한국교통대 최종평가 cover. — [image](https://static.cdn.kmong.com/gigs/c2DaR1610582841.png)
  - 269440 uses circle crops on the LH deck and a red/blue curved band on the 외교부 deck. — [image](https://static.cdn.kmong.com/gigs/9vjZm1740615285.jpg), [image](https://static.cdn.kmong.com/gigs/rJHq61740615282.jpg)
  - 234143 adds a diagonal colour wedge on RSQUARE. — [image](https://static.cdn.kmong.com/members/portfolios/MTiwt1674914795.jpg)
- **The cover text stack repeats almost verbatim** across 59753's decks:
  1. a solid-colour **label chip** (e.g. "2026년 「민관협력 오픈이노베이션 지원」", or a red tag such as "History of Popular Music")
  2. a **2–3 line heavy title** whose last line is in the accent colour
  3. a small date (e.g. "2026. 04. 13.")
  4. partner logos at the bottom left in white boxes

  Sources: [ABuUi](https://static.cdn.kmong.com/members/portfolios/ABuUi1777075480.jpg), [t12Ei](https://static.cdn.kmong.com/members/portfolios/t12Ei1776771475.jpg), [ksZbj](https://static.cdn.kmong.com/members/portfolios/ksZbj1777000966.jpg)
- **The tech and AI covers in 59753's detail page** include:
  - **ETRI** "Looking at Next-generation Artificial Intelligence Technology": white, rotated-square photo tiles of AI imagery, a pill subtitle
  - **FLATMUSIC** "AI MUSIC NOTE": dark navy with a gold keyword
  - **AI 여행 테마 분석**: full-bleed blue with a 3D isometric diorama

  — [image](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg)
- **481746 uses a centred cover**: a light-weight upper line ("2035 김뚝딱뚝딱스튜디오 1조"), then an ExtraBold title with the second word in a blue→green gradient ("중장기 **성장전략**"), a thin rule, an English all-caps subtitle, and a bottom band with logo and URL. A navy variant runs on #0C203B (sampled) with fine line-wave texture and a white contact footer band. — [image](https://static.cdn.kmong.com/members/portfolios/7fD0i1742523099.jpg), [image](https://static.cdn.kmong.com/members/portfolios/hUZob1717723246.jpg)
- **Typographic / solid covers appear in 4 sources**:
  - 94508: PINCRUX on coral #EA5A5A, and MODUMENT on an orange→olive gradient with a giant translucent logo mark — [image](https://static.cdn.kmong.com/gigs/b9bAi1592555880.png), [image](https://static.cdn.kmong.com/gigs/e45C51606268113.png)
  - 242259: solid #356ED7 with orange numerals and a giant translucent "2025" watermark — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/RWKuI1769786919.jpg)
  - WAUG: off-white with the logo left and "2023 INVESTORS RELATIONS" right — [image](https://kmong.com/portfolio/view/168350)
  - 234143: Storelink, blue with a search-bar motif — [image](https://static.cdn.kmong.com/members/portfolios/1RsxJ1674915329.jpg)
- **660652 (Figma IR)** has two cover types: a blue gradient in an **inset rounded panel** inside a white frame (Blaybus), and a dark-teal gradient with a photoreal 3D object (CUBE PLANET). Both use a heavy geometric Latin + Korean title. — [image](https://static.cdn.kmong.com/members/portfolios/vAAQS1772678758.jpg), [image](https://static.cdn.kmong.com/gigs/4EY4H1773125173.png)

### Inferences
- For Sightline, the strongest recipe is the one the top seller repeats on its tech decks. In practice:
  - a dark navy or blue cover, or white with a masked image (CCTV / control-room photo or a 3D render) on the right 50%
  - a small label chip such as "2026 산학협력 프로젝트 · 중간발표"
  - a two-line ExtraBold title with "Sightline" or its key phrase in the accent colour
  - the date, then university and 마음AI logos in white boxes at the bottom left
- This is my synthesis, not an observed deck. Section-divider slides could reuse the cover's dark background, following 445610's TOTAL GYM dividers (see Q3).

### Gaps
- I found no Kmong cover for a CCTV or video-surveillance product. The closest analogues are the AI and digital-twin covers (ETRI, 타워크레인 AI 영상 분석) from 59753.

---

## Q3. Title and section-number treatment, grid, header and footer

### Takeaway
Content slides from professionals almost always have a **fixed header system**: a number badge ("01") or an English micro-label above or beside a bold Korean title, often with one accent-coloured keyword. The logo or project name sits small at top-right, and the page number or copyright sits small at the bottom. Side margins are roughly 4–7% of slide width.

### Cited Findings
- **A numbered section badge before the title appears in 9 of 17 sources**:
  - 59753: a solid "01" box plus a title bar such as "01 사업 운영 역량" or "06 사업화 전략", with a section-tab breadcrumb across the top — [image](https://static.cdn.kmong.com/members/portfolios/t12Ei1776771475.jpg)
  - 481746: orange "01 Overview / 03 Details / 06 Budget" boxes — [image](https://static.cdn.kmong.com/gigs/5dbD21697048903.jpg)
  - 269440: navy "01. 과업의 개요", "02 국내외 적용사례" — [image](https://static.cdn.kmong.com/gigs/27B4r1740615421.jpg)
  - 445610: "2 Solution 실현가능성", "3 Scale-up 성장전략" — [image](https://static.cdn.kmong.com/gigs/xNG841742660637.jpg)
  - 358110: "02 | 사업 개요 및 창의성" — [image](https://static.cdn.kmong.com/gigs/A382r1751000414.jpg)
  - 214673: a blue "01 Market trend" badge — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/tOCsy1757919629.jpg)
  - 480574: circled "01" with "브랜드 소개" — [image](https://static.cdn.kmong.com/members/portfolios/KWZPR1750296847.jpg)
  - 94508: "03_RESULT", "1-2 제품 서비스의 목적" — [image](https://static.cdn.kmong.com/gigs/9A9MY1673498401.png)
  - 660652: small "1. Market" labels — [image](https://static.cdn.kmong.com/gigs/4EY4H1773125173.png)
- **An English micro-label above the Korean title appears in about 7 of 17 sources**:
  - 432911: "Background 탄생배경", "TREND 마켓 트렌드", "Plan 확장 플랜" — [image](https://static.cdn.kmong.com/gigs/vhsz61727409940.jpg)
  - 445610: "Sales Plan 매출 계획", "Marketing Strategy" — [image](https://static.cdn.kmong.com/gigs/V3y6w1788091118.jpg)
  - 480574: "Background", "Clinical Trial Results", "Customer Experience" in a thin serif italic — [image](https://static.cdn.kmong.com/members/portfolios/XLAwL1767852740.jpg)
  - 214673: "Market trend / Problem / Solution / Technology / Scale up" — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/tOCsy1757919629.jpg)
  - 59753 (FLATMUSIC): "Market Now / Problem 01 / Solution 01 / Market Opportunity" — [image](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg)
- **Two-tone titles** (the second line or keyword in the accent colour; a Light line above a Bold line) appear in at least 9 of 17 sources:
  - 214673: "단백질, 운동 보조제를 넘어 / **이너뷰티·프리미엄 식품**까지 확산", second line blue
  - 94508: a Light line, then a Bold line, in the PINCRUX KPI slide
  - 242259: a blue Bold title, then a subtitle mixing Bold and Regular ("**최저임금과 복지 수준이 높아지고, 금융 안정성을 강화**하는 실질적 변화…")

  — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/tOCsy1757919629.jpg), [image](https://static.cdn.kmong.com/gigs/NgWN71591699333.png), [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/MGrU51769786919.jpg)
- **A logo or project name small at top-right of content slides** appears in 7 of 17 sources (59753, 269440, 432911, 214673, 86259, 445610, 94508). — [image](https://static.cdn.kmong.com/members/portfolios/t12Ei1776771475.jpg), [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/IIXoF1694502090.jpg)
- **Section-divider slides** in 445610's TOTAL GYM deck have:
  - a giant English word ("Problem", "Solution", "Scale-up") in a lavender gradient at the bottom-right
  - a small Korean label above it ("문제인식", "실현가능성", "성장전략")
  - a big numeral ("1", "2", "3") at the top-right
  - a desaturated duotone photo, on #161127 (sampled)

  — [image](https://static.cdn.kmong.com/gigs/xNG841742660637.jpg)
- **Header-band variant** (242259): a full-width #3672D2 band about 10% of slide height holds a small white section label at the left ("생활·공통 혜택"). The page title is centred below in blue Bold, followed by a one-line summary sentence. — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/MGrU51769786919.jpg)
- **Footer and page number**:
  - 86259: "Confidential and Proprietary. Copyright (c) by 2023 AGORA CLASS" plus a small page number at the bottom-right — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/EaxgH1694502087.jpg)
  - 94508: a centred "Copyright©2020 PINCRUX Design All rights reserved." in light gray — [image](https://static.cdn.kmong.com/gigs/NgWN71591699333.png)
  - 445610: section name at top-right ("Section 3 실행전략") with page numbers like "39" and "48" at the bottom-right — [image](https://static.cdn.kmong.com/gigs/V3y6w1788091118.jpg)
  - WAUG: "Made with ♥. Do not Distribute." — [image](https://kmong.com/portfolio/view/168350)
- **Margins** (measured in px on the 1568-px-wide renders):
  - 242259 section label: about 66 px from the left, about 4.2% of width
  - 94508 covers: title starts about 100 px in, about 6.4%
  - 94508 PINCRUX content: about 52 px, about 3.3%
  - 242259: the three-card row spans about 12%–88% of the width, with gutters of about 5% between cards

  — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/MGrU51769786919.jpg), [image](https://static.cdn.kmong.com/gigs/c2DaR1610582841.png), [image](https://static.cdn.kmong.com/gigs/NgWN71591699333.png)

### Inferences
- A Sightline header system could be:
  - a small blue "01" badge, then an English micro-label (e.g. "Problem", "Pipeline", "Evaluation")
  - a bold Korean title with one keyword in the accent colour
  - "Sightline" plus a small logo at top-right
  - the page number and "2026 산학협력 중간발표" at the bottom
- That covers the "section/progress" need that status chips serve today. A thin section tab bar like 59753's breadcrumb could also show where a slide sits among the 19.
- On a 1920×1080 frame, a side margin of about 96–120 px (5–6%) matches the observed range.

### Gaps
- Most portfolio images are tilted 3D mockups, so grid and margin values are estimates from the few flat renders (94508, 242259).

---

## Q4. Korean typography: families, weights, scale

### Takeaway
Recent work (2023–2026) consistently uses a **modern neo-grotesque Korean sans** that looks like Pretendard: tight tracking, with ExtraBold or Black titles paired with Light or Regular subtitles. Older work (2020–21, 94508) looks like Noto Sans CJK / Source Han Sans. Display covers sometimes use a heavier rounded-geometric face. **No gig names its font**; sellers only promise commercially free fonts.

### Cited Findings
- Gigs say only things like "폰트/이미지는 모두 상업적 이용이 가능한 무료 소스를 활용합니다" and "최종 PPT, PDF 및 폰트파일 전달드립니다". No font family is named in the 18 gig descriptions I scanned. — [Kmong gig 234143](https://kmong.com/gig/234143), [Kmong gig 59753](https://kmong.com/gig/59753), [Kmong gig 495524](https://kmong.com/gig/495524)
- Visual identification (my estimate, not confirmed by the sellers):
  - 242259 (2025), 214673 (2025) and 660652 (2026) have the open-aperture, low-contrast Hangul and flat terminals of **Pretendard**.
  - 660652's own detail page is set in the same face, so this seller designs in Figma with a Pretendard-like font.

  — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/MGrU51769786919.jpg), [image](https://static.cdn.kmong.com/gigs/PgzF21773125612.png)
- 94508 (2020–21) uses the **Noto Sans CJK / Source Han Sans** look: the distinctive Light + Bold pairing in "다년간의 마케팅 수행 경험을… / **동종업계 내 금융업 마케팅 분야에서 독보적인 포지션**…", with Latin set in the same family. — [image](https://static.cdn.kmong.com/gigs/NgWN71591699333.png)
- Heavy display titles use a geometric, rounded-terminal Black or ExtraBold face, close to Gmarket Sans Bold or Paperlogy ExtraBold by eye:
  - 269440: "2022년 사업운영 업무보고"
  - 59753 detail page: "심퍼니즘 PPT가 성공하는 이유"
  - 59753 cover: "소유자들의 재산권을 보호하는 한솔감정평가법인"

  — [image](https://static.cdn.kmong.com/gigs/27B4r1740615421.jpg), [image](https://static.cdn.kmong.com/gigs/1FKJf1780233149.gif), [image](https://static.cdn.kmong.com/members/portfolios/399tu1777076320.jpg)
- Latin display faces are geometric sans (Montserrat or Poppins-like by eye): "FLATMUSIC", "TOTAL GYM", "PORTFOLIO", "Investor Relations". Accents include an italic display serif (480574's "Background") and script ("Inspiring Story of FASHION", 481746). — [image](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg), [image](https://static.cdn.kmong.com/members/portfolios/XLAwL1767852740.jpg), [image](https://static.cdn.kmong.com/gigs/5dbD21697048903.jpg)
- Type scale, measured on flat renders:
  - **94508 PINCRUX KPI slide**: headline glyphs about 34 px high, labels ("계좌개설") about 30 px, **KPI numerals "60" and "120" about 80 px, "1위" about 110 px**, footnotes about 14 px. KPI numerals run about 2.5–3× the title size.
  - **242259**: title about 38 px, summary line about 22 px, card headers about 24 px, KPI numbers about 26 px with a peach highlight, footnote about 15 px. Title to body is about 1.6–1.8×.

  — [image](https://static.cdn.kmong.com/gigs/NgWN71591699333.png), [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/MGrU51769786919.jpg)

### Inferences
- Noto Sans KR, the user's current font, is the "2020-era" look in this sample. Switching body and UI text to **Pretendard** (free, OFL) would match the current Kmong look at almost no cost.
- Contrast should come from weight (Light versus ExtraBold), not only size.
- A heavy display face such as Pretendard Black, or Gmarket Sans Bold for cover only, can carry the cover and the section numerals.

### Gaps
- Fonts could not be identified with certainty from rasters, and no seller listed font names. A designer interview or a downloaded .pptx with embedded fonts would be needed to confirm.

---

## Q5. Colour palettes, backgrounds and accent usage

### Takeaway
The standard palette is **blue as the single primary**, with navy for depth and **one warm point colour** (orange or peach) used sparingly for numbers and keywords, on white or a very light gray. Dark navy, black or deep purple backgrounds are reserved for covers, dividers and AI or tech decks.

### Cited Findings
- **Blue or navy as the primary in at least one showcased deck: 11 of 17 sources** (59753, 481746, 234143, 269440, 432911, 445610, 242259, 660652, 214673, 480574, 94508). See the image links in Q2 and Q3.
- Sampled accents (PIL, most frequent saturated pixels):
  - 242259 header and cards: **#3672D2** / #356ED7; peach highlight on numbers about #F9D2AE (eyeball)
  - 214673: **#2A66C6**
  - 660652 Blaybus: **#4E8AF6 → #2A5ADE** gradient
  - 59753 ETRI: navy **#062A66** with an electric blue of about **#2A66F6**
  - 59753 ABLEARN: #2A72BA plus a coral red
  - 59753 Hansol: green **#06664E**
  - 86259: orange about **#FF5A2A** plus black #0B0D11
  - 94508 PINCRUX: coral **#EA5A5A**
  - 432911: orange-red **#D24206** with yellow and green on cream
  - 633865 glass deck: violet **#724EA2**
  - 445610 TOTAL GYM: background **#161127** with lavender accents
  - 481746 navy cover: **#0C203B**
  - 94508 NPL cover: duotone navy **#101C3F–#203367**

  — [242259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/MGrU51769786919.jpg), [214673](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/tOCsy1757919629.jpg), [660652](https://static.cdn.kmong.com/members/portfolios/vAAQS1772678758.jpg), [59753 ETRI](https://static.cdn.kmong.com/members/portfolios/ABuUi1777075480.jpg), [86259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/IIXoF1694502090.jpg), [94508](https://static.cdn.kmong.com/gigs/NgWN71591699333.png), [432911](https://static.cdn.kmong.com/gigs/vhsz61727409940.jpg), [633865](https://static.cdn.kmong.com/gigs/IISky1770742164.jpg), [445610](https://static.cdn.kmong.com/gigs/xNG841742660637.jpg), [481746](https://static.cdn.kmong.com/members/portfolios/hUZob1717723246.jpg), [94508 NPL](https://static.cdn.kmong.com/gigs/vkX1a1612083068.png)
- **Light backgrounds dominate content slides.** Pure white and #FAFAFA–#FBFBFB are most common. Very light cool grays (#EEF0F2, #F7F8FA) appear in 214673 and 660652, and a warm cream (about #F4F1EC, eyeball) in 432911. 480574 uses near-white plus pale blue-gray #D1DFE9 / #DAE4ED. — [214673](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/tOCsy1757919629.jpg), [480574](https://static.cdn.kmong.com/members/portfolios/XLAwL1767852740.jpg), [432911](https://static.cdn.kmong.com/gigs/vhsz61727409940.jpg)
- **At least one dark deck is showcased in 7 of 17 sources**, mainly AI and tech:
  - 59753 FLATMUSIC "AI MUSIC NOTE": navy-black with charts in blue and gold
  - 633865 "HABILIS Brain" robot IR: dark indigo with a 3D robot, plus "MINDSYNC" black with neon lime and purple
  - 234143: Cubig 사업계획서 on dark navy with 3D teal cubes; TikTok on black
  - 445610: TOTAL GYM
  - 481746: navy and blue covers
  - 94508: NPL

  — [59753](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg), [633865](https://static.cdn.kmong.com/gigs/wA3JP1770738657.jpg), [234143](https://static.cdn.kmong.com/gigs/l2Jr21692085526.png)
- **Accent discipline.** In 242259 the saturated blue covers about 15% of pixels and the warm accent is under 2%, used only behind key figures. In 214673 blue covers about 10%, and everything else is white or gray. — [242259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/MGrU51769786919.jpg), [214673](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/tOCsy1757919629.jpg)
- **Sellers explain the palette.** present studio adds a "Design Concept." panel per project, e.g. "'원오브원'의 차콜그레이와 함께 사용된 블루 색상은 비즈니스의 정직과 신뢰감을 전달합니다", or olive green for SK forest ESG. — [image](https://static.cdn.kmong.com/gigs/VQAvZ1692085520.png)

### Inferences
- The user's light blue and navy direction is already "on trend". What separates it from pro work is **accent discipline and depth**:
  - one saturated primary (about #2F6BFF–#3672D2) instead of many light blues
  - a deep navy (about #0B1F3A–#101C3F) for the cover and dividers
  - a single warm highlight (orange #FF6A2A or peach #F9D2AE) reserved for numbers like accuracy or latency
  - an off-white #F7F8FA canvas
- This is a recommendation drawn from the sampled pros, not something a single seller prescribes.

### Gaps
- Exact hex values are approximate. JPEG compression and mockup lighting shift colours, and median-cut quantising mixes in the background.

---

## Q6. Cards, boxes, chips and icon style

### Takeaway
Pro decks have moved from bordered boxes to **large-radius cards with soft shadows**, often with a **solid colour header band** or a **pill label**. Icons are either one family of monoline icons in the primary colour, or **3D / glossy emoji-style icons**. The 3D style is rising in 2025–26 work.

### Cited Findings
- **Rounded cards with soft shadow appear in 8 of 17 sources.** Radius is about 20–28 px at 1568 px width. Examples:
  - 242259 cards with a #3672D2 header band, no border, diffuse shadow
  - 59753 cards with coloured header bars and a thin outline
  - 480574, 214673, 660652, 445610 Phase cards, 432911, and 292719 KPI cards

  — [242259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/kN7k31769786919.jpg), [59753](https://static.cdn.kmong.com/members/portfolios/t12Ei1776771475.jpg), [480574](https://static.cdn.kmong.com/members/portfolios/0AxaS1785136183.jpg), [292719](https://static.cdn.kmong.com/members/portfolios/1r6vs1722576951.jpg)
- **Pills and chips appear in 9 of 17 sources**:
  - 59753 solid-colour cover tag chip
  - 432911 pill headers on charts ("세계 베이커리&시리얼 시장규모 및 구성비율")
  - 480574 STEP 01/02/03 pills in green, yellow and purple, connected by a dotted line
  - 86259 black pills ("Mentoring", "Comunity") and orange pills ("멘토링 + 커뮤니티")
  - 214673 outlined blue pills and dark "CASE 1" tabs
  - 242259 small value pills ("1만원", "+25만원", "X 2배")
  - 94508 green slogan pill
  - 481746 and 660652

  — [480574](https://static.cdn.kmong.com/members/portfolios/0AxaS1785136183.jpg), [86259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/IIXoF1694502090.jpg), [242259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/MGrU51769786919.jpg)
- **3D / glossy icons appear in 6 of 17 sources**:
  - 59753 GIF: 3D org-chart, speech bubble and monitor icons on white cards
  - 214673: 3D emoji (heart, stomach, people)
  - 660652: 3D AI chip and calendar
  - 633865: 3D trophy and calendar on glass cards
  - 292719: 3D arrows and buildings
  - 521093: 3D chart, clipboard and monitor icons

  — [59753](https://static.cdn.kmong.com/gigs/1FKJf1780233149.gif), [660652](https://static.cdn.kmong.com/gigs/4EY4H1773125173.png), [633865](https://static.cdn.kmong.com/gigs/IISky1770742164.jpg)
- **Monoline icons in the primary colour appear in 4 of 17 sources** (242259, 86259, 432911 simple concept, 269440). — [242259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/ULPhc1769786919.jpg)
- **Glassmorphism** (translucent white cards on a lavender-blue blur) is pitched explicitly: "최신 트렌드, 글라스모피즘 느낌의 IR 및 PPT도 가능하구요". — [633865](https://static.cdn.kmong.com/gigs/IISky1770742164.jpg)
- **Device mockups** (phone or laptop showing the product UI) appear in 6 of 17 sources:
  - 94508 phone with KPIs either side
  - 234143 여다 / Treasurer
  - 86259 AGORA
  - 445610 TOTAL GYM: 4–5 phone screens in a row with numbered captions
  - 214673
  - 59753 OMO KOREA

  — [445610](https://static.cdn.kmong.com/gigs/xNG841742660637.jpg), [94508](https://static.cdn.kmong.com/gigs/NgWN71591699333.png)

### Inferences
- Replacing the user's #BDD1E1-bordered white cards with **borderless cards** would remove most of the "plain" feel:
  - radius 16–20 px
  - shadow around 0 8 24 rgba(16,40,80,0.08)
  - an optional solid-blue header strip or a pill label
- The status chips can stay, restyled as filled pills like 242259's or 480574's STEP pills.
- For a CCTV and voice app, **phone mockups of the actual app screens with numbered captions** (445610 pattern), plus one family of 3D icons (mic, camera, chip), match current pro decks.

### Gaps
- Exact shadow and radius values cannot be read precisely from perspective mockups.

---

## Q7. Numbers and KPIs, charts, tables, process and flow, timeline, persona, before→after

### Takeaway
Pro decks turn text into a **few standard visual modules**:
- giant KPI numerals with small units and source footnotes
- donut or gauge charts with one highlighted segment
- annotated bar and line charts
- TAM/SAM/SOM concentric circles
- circle-icon or STEP-pill process flows
- Phase cards
- device mockups
- explicit **before→after or "일반 vs 우리" comparisons**

### Cited Findings
- **Giant KPI numerals plus a small unit in the accent colour appear in 7 of 17 sources**:
  - 94508: "60만건+", "120만건+", a "1위" ring gauge, "46.7%", "66.3%"
  - 59753 FLATMUSIC: "28.99B", "250", "690"
  - 633865: "377조", "50,000,000"
  - 242259: "10,030원" with a peach highlighter
  - 292719: "610% / 803% / 869%" on 3D growth arrows
  - 445610: "1,000+"
  - 358110: "76%", "51%"

  — [94508](https://static.cdn.kmong.com/gigs/NgWN71591699333.png), [94508 strip](https://static.cdn.kmong.com/gigs/9A9MY1673498401.png), [633865](https://static.cdn.kmong.com/gigs/wA3JP1770738657.jpg), [292719](https://static.cdn.kmong.com/members/portfolios/1r6vs1722576951.jpg)
- **Source footnotes under data**: 94508 has "*2020년 1~4월 동종업계 내 집행된 금융 캠페인 총 114건 중…" and "*2018.01~2020.04까지 자사 내부 데이터 기준" in small gray. — [94508](https://static.cdn.kmong.com/gigs/NgWN71591699333.png)
- **Donut, gauge and pie charts appear in 5 of 17 sources**:
  - 94508: a gray ring with one coloured segment
  - 234143: TikTok donuts
  - 358110: 76% / 51% donuts flanking a photo
  - 59753: 47% / 67% donuts
  - 432911: an icon-annotated pie

  — [358110](https://static.cdn.kmong.com/gigs/A382r1751000414.jpg), [59753](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg)
- **Annotated bar and line charts appear in 6 of 17 sources**:
  - 445610: monthly bars with speech-bubble callouts ("가맹점 확대", "프로모션") and a dashed BEP line
  - 432911: 2019→2024 bars with year tags; a CAGR area chart
  - 214673: a two-series line chart with circle markers
  - 234143: Storelink growth line with KPI circles "94→3,532→11,135"
  - 59753 VisionInnovation: market-size bar charts
  - 481746: Chaplin revenue bars

  — [445610](https://static.cdn.kmong.com/gigs/V3y6w1788091118.jpg), [432911](https://static.cdn.kmong.com/gigs/vhsz61727409940.jpg), [214673](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/tOCsy1757919629.jpg)
- **TAM/SAM/SOM concentric circles appear in 5 of 17 sources** (59753 ×2, 86259 in orange tints, 432911 in blue, 660652 in blue). This is a stock IR module. — [86259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/IIXoF1694502090.jpg), [432911](https://static.cdn.kmong.com/gigs/Z7ufe1678018512.jpg)
- **Process and flow diagrams appear in 6 of 17 sources**:
  - 269440: chevron arrow steps (navy to blue) with dates under them, plus a vertical red progress marker ("75%")
  - 432911 and 234143: circle-icon nodes joined by arrows or a pill bar
  - 480574: STEP pills on a dotted line, and "Pain Point » Solution" columns
  - 445610 and 94508: Phase 1/2/3 cards with arrows
  - 86259: a dashed-line business-model flow around a phone

  — [269440](https://static.cdn.kmong.com/gigs/27B4r1740615421.jpg), [480574](https://static.cdn.kmong.com/members/portfolios/XLAwL1767852740.jpg), [86259](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/IIXoF1694502090.jpg)
- **Comparison and before→after layouts appear in 5 of 17 sources**:
  - 94508: "BEFORE / AFTER" pairs, raw Word-style text next to a designed slide
  - 358110: "before & after", turning a text-heavy plan into donuts plus a one-sentence takeaway at the bottom
  - 59753: an overlapping-card comparison, "일반 디자이너" (muted gray card with x marks) vs "심퍼니즘 디자인" (navy→blue gradient card with check marks)
  - 59753 ETRI: a 3-column table with a dark-blue centre "VS" column
  - 214673: gray "problem" cards vs blue "solution"

  — [94508](https://static.cdn.kmong.com/gigs/9A9MY1673498401.png), [358110](https://static.cdn.kmong.com/gigs/A382r1751000414.jpg), [59753](https://static.cdn.kmong.com/gigs/TJk8q1780233149.gif), [59753 ETRI](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg)
- **Timelines appear in 2 of 17 sources**: 481746 has a vertical timeline with circle nodes (프로젝트 A–D); 59753 has a gantt-style schedule table with green cells. — [481746](https://static.cdn.kmong.com/gigs/5dbD21697048903.jpg), [59753](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg)
- **Persona and team slides appear in 3 of 17 sources**:
  - 59753: 3D memoji-style avatar portraits on a team slide
  - 94508: user-feedback rows with avatar illustrations and speech cards
  - 495524 "#AI 스타트업": a photo-based "기술 활용 시나리오" with a quoted user moment ("아침 7시 알람") beside a phone mockup

  — [59753](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg), [94508](https://static.cdn.kmong.com/gigs/9A9MY1673498401.png), [495524](https://static.cdn.kmong.com/gigs/moUmO1691744699.png)
- **Tables**: 269440 public-sector tables with navy headers; 59753 tables with a coloured left label column ("연계프로그램 / 추진 목적 / 투자 활용 계획"). — [59753](https://static.cdn.kmong.com/members/portfolios/ABuUi1777075480.jpg)
- **Sellers' stated method**:
  - 59753: "STEP 1. 목적×구조 설계… 결론 우선 배치 + 핵심 포인트를 미리 결정", "STEP 2. 흐름×메시지 정리… 말하지 않아도 이해되는 구조", "STEP 3. 디자인×시각화: 컬러·폰트·그래프·아이콘을 목적에 맞게 조합" — [59753 GIF](https://static.cdn.kmong.com/gigs/1FKJf1780233149.gif)
  - 445610: "요약, 도식화, 리디자인, 가독성을 높이는 작업" — [Kmong gig 445610](https://kmong.com/gig/445610)
  - 481746: lists "텍스트 워싱" in its premium package — [Kmong gig 481746](https://kmong.com/gig/481746)

### Inferences
Mapping these modules onto Sightline is my synthesis:
- **Voice → function call pipeline**: a circle-icon or STEP-pill flow (음성 입력 → STT → 소형 LLM → function call JSON → CCTV 앱 동작).
- **Before→after**: "자연어 발화" vs "생성된 함수 호출", using the 59753 overlapping-card comparison or the gray/blue problem-solution cards.
- **Results**: accuracy, latency and dataset size as giant numerals with small units and a source footnote ("자체 평가셋 n=…").
- **Model comparison**: a table with the fine-tuned model highlighted as the coloured column.
- **Persona**: a 시설관리자 scenario slide in the 495524 style, with a photo, a quote bubble and a phone mockup.
- **Schedule**: a gantt-style plan for the rest of the semester.

### Gaps
- I found no Kmong example of an ML-specific chart (confusion matrix, loss curve). The data modules seen are business KPIs.

---

## Q8. Density (words per slide) and what separates premium from amateur

### Takeaway
Premium Kmong slides typically hold **one headline sentence plus 3–4 modules of about 10–25 words each**, with whitespace of about 40% or more and one visual per idea. The "before" slides that sellers show as the problem are text walls in default fonts with ad-hoc red or underline emphasis. Public-sector decks are denser by design.

### Cited Findings
- In 242259 each slide has about 60–80 words: a title, one summary sentence, three cards with 3–8 words of header plus a figure, and a footnote. The background is about 46% #FAFAFA plus 16% white by pixel share. — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/kN7k31769786919.jpg)
- 94508's PINCRUX KPI slide has about 70 words in total. Three numbers carry the message. — [image](https://static.cdn.kmong.com/gigs/NgWN71591699333.png)
- **Amateur "before" examples** come from the sellers themselves:
  - 358110: a centred Gulim/Batang-like title on plain white, a full paragraph of bullet text with red underlined phrases and asterisked footnotes, and a plain list price table — [image](https://static.cdn.kmong.com/gigs/A382r1751000414.jpg)
  - 94508: Word-document pages and HWP tables shown as "BEFORE" — [image](https://static.cdn.kmong.com/gigs/9A9MY1673498401.png)
- **The 59753 comparison card** names the amateur traits as "기존 내용을 꾸미는 수준 / 디자인 완성이 목표 / 발표자 역량에 좌우 / 핵심 메시지 분산". It names the pro traits as "구조부터 다시 설계 / 결과 도출이 목표 / 구조 자체가 설득 / 결론이 먼저 보임". — [image](https://static.cdn.kmong.com/gigs/TJk8q1780233149.gif)
- Public-sector work (269440: 서울시, LH, 외교부) packs dense bullets, tables and maps onto each slide, with navy section boxes and chevrons. The style is acceptable for 업무보고 but busier. — [image](https://static.cdn.kmong.com/gigs/27B4r1740615421.jpg)
- Visual markers I judged less polished (my own judgement):
  - 64790: glitter-gold "WOW COMMERCE" title text — [image](https://static.cdn.kmong.com/members/portfolios/bzscZ1681432622.jpg)
  - 269440 thumbnail: a rainbow gradient border with a red-and-green title mix — [image](https://static.cdn.kmong.com/gigs/y7J8j1604570044.jpg)
  - 86259: flat clip-art crowd illustration with a heavy "Platform" wordmark — [image](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/EaxgH1694502087.jpg)
- **Premium markers seen across the top sellers**:
  - a consistent header system and grid on every slide
  - one primary plus one point colour
  - masked hero imagery
  - Light/ExtraBold type contrast with tight tracking
  - numbers as the hero, with source footnotes
  - a single icon family (all line or all 3D)
  - device mockups of the real product
  - logos and page numbers placed small
  - presentation of the deck itself in tilted isometric grids or laptop/book mockups (portfolio framing, not slide content)

  — [59753](https://static.cdn.kmong.com/gigs/DKTDh1780234232.jpg), [480574](https://static.cdn.kmong.com/members/portfolios/0AxaS1785136183.jpg), [214673](https://d2v80xjmx68n4w.cloudfront.net/members/portfolios/tOCsy1757919629.jpg), [660652](https://static.cdn.kmong.com/gigs/4EY4H1773125173.png)
- **The "AI PPT 업그레이드" service now exists as a gig** (323734: 5.0 from 21 reviews). It sells refining AI-generated decks by unifying fonts and colours and fixing alignment, which suggests consistency itself is what clients pay for. — [Kmong gig 323734](https://kmong.com/gig/323734)

### Inferences
- For a 19-slide midterm for a professor and an AI-company mentor, the right density is the 242259 / 214673 level: one claim per slide, written as the title sentence, then 2–4 visual modules.
- Detail can move to speaker notes or an appendix, since evaluators (교수, 마음AI 멘토) value clarity of structure and results over decoration.
- The decoration-heavy styles (glitter, rainbow, mascot clip art) and the dense public-sector style are the ones to avoid.

### Gaps
- Word counts are estimates from about 10 legible flat slides. Most portfolio images are tilted or blurred, which prevents systematic counting.
- 학술/졸업 발표 gigs were sampled only through 59753's university examples: 전남대 연구계획 (green), 대학 강의안 "록 음악의 역사와 발전" and 충남대 산학협력단 사업계획서. I found no dedicated 졸업발표 seller page. — [59753](https://static.cdn.kmong.com/members/portfolios/aTLJZ1776858072.jpg), [59753](https://static.cdn.kmong.com/members/portfolios/ksZbj1777000966.jpg), [59753](https://static.cdn.kmong.com/members/portfolios/t12Ei1776771475.jpg)
- Soomgo was outside this file's scope and is covered separately.
