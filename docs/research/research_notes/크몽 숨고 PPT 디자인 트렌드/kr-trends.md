# Korean PPT design trend sources, 2023–2026: fonts, licenses, color and grid rules, and what example slides look like

Scope note: this file covers Korean blog, brunch, Threads and agency posts on "PPT 디자인 트렌드", "고퀄 PPT 만드는 법" and "IR 피치덱 디자인", plus licenses for Korean PPT fonts, plus 5 real slide decks (15 slide images) downloaded from those posts and one Kmong portfolio page. Images are in `C:/Users/SAMSUNG/AppData/Local/Temp/claude/C--piaspace/c85d7154-0f92-4627-b253-af6f18e8d3e8/scratchpad/design_refs/kr-trends/`. Hex values are estimates from PIL quantization of the downloaded images.

## Q1. What concrete rules do 2023–2026 Korean "how to make a high-quality PPT" posts give for type scale, grid, margins, density and color?

### Takeaway
The Korean posts mostly agree on the same rules. Use 2–3 fonts at most, put one message on each slide, and make the title a sentence that states the message. Color follows a 60/30/10 split (some posts say 6:3:1), with one main color and an accent used only on key numbers and keywords. Keep margins of at least 1.5 cm, align to a 12–16-column grid, and in a presentation deck keep to about 3–5 sentences per slide. One agency's 2026 guide gives a type scale of title ≥32pt Bold, subtitle 24–28pt SemiBold and body 18–20pt Regular.

### Cited Findings
- **Type scale:** title 32pt or larger, Bold; subtitle 24–28pt, SemiBold; body 18–20pt, Regular. Use 2–3 font types at most per presentation. The guide recommends Pretendard (free), Noto Sans KR or KoPub Dotum. — [파란컴퍼니 PPT 디자인 잘하는 법 (2026-05-01, CEO 김미경)](https://parancompany.co.kr/blog/ppt-design-guide)
- **Layout:** margins of at least 1.5 cm from the slide edge; align to a 12–16-division grid; 3–5 sentences per slide and at most 6–8 words per line; 3 or fewer images per slide; images at least 1920px wide. — [파란컴퍼니](https://parancompany.co.kr/blog/ppt-design-guide)
- **Message:** one core message per slide, and the slide title should carry that message rather than a generic label. A deck that is presented uses keywords and visuals; a report-style deck read alone can carry detailed explanation. — [파란컴퍼니](https://parancompany.co.kr/blog/ppt-design-guide)
- **Charts and motion:** remove unneeded axes and gridlines, use at most 3 colors, and label the data directly. Keep icons in one consistent style (the post names Flaticon as a source). Use only Appear and Fade animations, never rotations or bounces. — [파란컴퍼니](https://parancompany.co.kr/blog/ppt-design-guide)
- **6:3:1 color rule:** 60% background (white or light gray), 30% body text (dark gray or navy), 10% accent (brand color or highlight). — [파란컴퍼니](https://parancompany.co.kr/blog/ppt-design-guide)
- **Three colors plus neutrals:** at most 3 colors (main, sub, accent) plus white, black and gray. Main covers 40–60% of the slide, sub 30–40%, accent 10% or less. Example pair: navy main #1A3A5C with light-blue sub #5B8DB8. — [HADA Company 색조합 가이드 (2026-06-13)](https://hadacompany.com/insight/11)
- **Palette by industry:** for IT and startups, use deep blue or dark gray as the main color with mint or lime as the accent. For finance and legal, use navy or charcoal with gold or burgundy. — [HADA Company](https://hadacompany.com/insight/11)
- **Building the palette:** lower saturation about 20% from the pure hue. Derive the sub color by changing only the brightness of the main color. Choose a complementary or high-contrast accent (navy + coral is the recommended pairing). Restrict the accent to key metrics, important keywords and CTAs. On a dark background, lighten the accent by one step. — [HADA Company](https://hadacompany.com/insight/11)
- **Text and background color:** text should use the primary color's family rather than pure black, for cohesion. Light backgrounds read as energetic and positive; dark backgrounds read as refined and professional. Check contrast with the Coolors contrast checker. The post also covers monochromatic, analogous, complementary and triad schemes. — [SIMPLE P. PPT 색조합 완벽 가이드 (2024-07-25)](https://simplep.net/guide-to-ppt-color-combinations/)
- **Kmong's own blog:** use 2–3 font styles consistently, unify slide layouts, and repeat one palette across logo, titles, text and backgrounds. Keep image spacing consistent, use one alignment style, structure bullets in a hierarchy, and avoid heavy animation. The article gives no numeric sizes. — [크몽 아티클 "PPT 깔끔하게 만드는 Tip 6가지" (2023-09-12)](https://kmong.com/article/1508--PPT-%EA%B9%94%EB%81%94%ED%95%98%EA%B2%8C-%EB%A7%8C%EB%93%9C%EB%8A%94-Tip-6%EA%B0%80%EC%A7%80)
- **IR pitch-deck design:** the core is "단순함과 명확함" (simplicity and clarity). Visualize scientific data and use the brand color with a calm, trustworthy tone. — [이노그라운드 IR, 피치덱 디자인 (tistory)](https://www.innoground.biz/5)
- **IR deck structure:** 3-minute pitch = Product / Market / B.M. / Traction / Team. 5-minute pitch = 아이템 (Problem, Solution, Product) → 사업성 (Market, B.M., Competition) → 신뢰성 (Traction, Team). The full list is Cover, Team, Problem, Advantages, Solution, Product, Traction, Market, Competition, Business Model, Marketing, Milestone, Investing, Financial Plan, Business Plan, Closing. — [위너스피티 IR 피치덱 기본 스토리 구성 (2024-05, slides 28/30/31)](https://winnerspt.kr/ir/ir-%ED%94%BC%EC%B9%98%EB%8D%B1pitch-deck-%EA%B8%B0%EB%B3%B8-%EC%8A%A4%ED%86%A0%EB%A6%AC-%EA%B5%AC%EC%84%B1%ED%95%98%EA%B8%B0/)
- **Trend pieces:** the 2025 trend article cites Pantone 2025 "Mocha Mousse" as the color of the year. It also names "Liquid Glass", described as an evolution of neumorphism and glassmorphism with dynamic highlights, and AI-generated templates as emerging styles. — [비즈폼 2025 올해의 트렌드 PPT](https://magazine.bizforms.co.kr/content/hotclick/view_20250307.asp) (a trend-template marketing article; low authority)

### Inferences
- Converting the type scale for Figma: a 16:9 PowerPoint slide is 960×540pt. If the Sightline Figma frames are 1920×1080px, then 1pt = 2px. On that basis:

  | Rule | Figma size |
  |---|---|
  | Title 32pt | 64px or more |
  | Subtitle 24–28pt | 48–56px |
  | Body 18–20pt | 36–40px |
  | 1.5 cm margin | about 85px |

  If the frames are 1280×720, multiply the pt values by 1.33 instead. Today's deck should be checked against these minimums. Small body text is the most common "amateur" signal in these guides.
- Sightline is an IT/AI topic and the deck is already navy/blue, so HADA's advice fits it directly. Keep navy (around #1A3A5C) as the main color and a lighter blue derived from it as the sub color. Add one contrasting accent (coral, or mint/lime for IT) used *only* on KPI numbers and key words. Today the #BDD1E1 borders and status chips likely add several competing tints.
- "The title is the message" means a headline sentence such as "음성 한 마디로 CCTV 제어 함수 호출까지 1.2초" ("one voice command to a CCTV control function call in 1.2 seconds"), not a label such as "시스템 구조" ("system structure"). This is the single most repeated rule across the Korean guides and the 제안서/IR examples.

### Gaps
- I found no Korean post that gives a numeric line-height or letter-spacing (자간/행간) standard for Pretendard or Paperlogy in PPT. Designers commonly tighten Korean 자간 by about −2% to −5%, but I found no citable source for this.
- Some search snippets said "10 slides or so" or "about 15 pages for a 5-minute IR". I could not confirm which page they came from, because brunch.co.kr refused curl and I did not WebFetch it, so I excluded them.
- I found no YouTube video descriptions with concrete rules. I did not search YouTube directly.
- Global trend pieces (for example DesignShack's 2025 list) appeared in search but I did not fetch them; they are outside the Korean focus.

## Q2. Which Korean fonts are recommended for PPT, and are they free for commercial and presentation use?

### Takeaway
All six fonts named in the brief are free for commercial use, including presentations, decks and PDFs. Pretendard, SUIT, Paperlogy and Gmarket Sans are under SIL OFL 1.1. 나눔스퀘어 네오 uses Naver's open license, which noonnu tags as OFL. Noto Sans KR is under OFL as well (general knowledge; no source was fetched for it). The only restriction is that the font files themselves may not be sold. The current Korean defaults are:
- **Pretendard**, the most-cited all-purpose choice.
- **Paperlogy (페이퍼로지)**, released in November 2024 and built specifically for PowerPoint. It is the rising title font, often paired with the 프리젠테이션 (Freesentation) body font.
- **SUIT**, designed for UI body text and readable at small sizes.

### Cited Findings
- **Pretendard:** SIL Open Font License 1.1, free for personal and commercial use. Modification and redistribution are allowed; selling the font alone and removing the license notice are not. The source recommends installing TTF rather than the default OTF, because OTF converts poorly to PDF. — [park3min Pretendard 설치·PPT 적용](https://park3min.com/1092); also [나무위키 Pretendard](https://namu.wiki/w/Pretendard)
- **Pretendard in practice:** its generous width and letter spacing suit slides with one or two lines of impact text, but it "consumes space quickly" in dense text. The recommended weights are ExtraBold for titles, Regular or Light for body, and Bold for emphasis. — [HADA Company PPT 폰트 추천 (2026-06-11)](https://hadacompany.com/insight/8)
- **Pretendard popularity:** a Korean PPT studio account on Threads says Pretendard is what they use, calling its readability the best for PPT. — [Threads @ppt_studiooo](https://www.threads.com/@ppt_studiooo/post/C_FMNQRJDE5/)
- **Paperlogy, license and weights:** SIL OFL, which allows commercial use, modification and redistribution but not standalone sale or a license change. It has 9 weights, Thin through Black (100–900). — [GitHub fonts-archive/Paperlogy](https://github.com/fonts-archive/Paperlogy); [brunch @august9](https://brunch.co.kr/@august9/363)
- **Paperlogy, release and features:** released 2024-11-15. It is built from Gmarket Sans (Korean) and Montserrat (Latin). Its PowerPoint-specific features:
  - It can be embedded as an editable font, not just read-only.
  - Text is vertically centered against shape height.
  - Glyph edges do not break up on Windows.
  - PowerPoint kerning is applied.
  - Letter spacing is pre-adjusted.
  - Numerals are fixed-width.
  - The file is 660KB, against 2.4MB for Gmarket Sans.

  — [brunch @august9 "프리젠테이션용 무료 폰트-페이퍼로지"](https://brunch.co.kr/@august9/363)
- **Paperlogy creator (sources conflict):** one site says it was made by 이주임 with the YouTube channel "Paperlogy" and that it adds M+ 2 for Japanese ([freekoreanfont.com](https://www.freekoreanfont.com/paperlogy-font-download/)). The brunch post credits Paperlogy / Freesentation ([brunch @august9](https://brunch.co.kr/@august9/363)). The official download is [freesentation.blog/paperlogyfont](https://freesentation.blog/paperlogyfont).
- **Paperlogy + 프리젠테이션 pairing:**
  - A PPT educator calls it "the formula" for beginners: Paperlogy for titles, because its wide letter spacing feels open, and 프리젠테이션 (Freesentation) for body, because its narrow spacing suits a lot of text. — [Threads @ppt_jini](https://www.threads.com/@ppt_jini/post/DGuG0BDT3xh/)
  - HADA lists the same pairing as its "most used" combination for proposals. Paperlogy is "designed to fill the square", so it carries strong visual weight. — [HADA Company](https://hadacompany.com/insight/8)
- **SUIT (수트):** made by SUNN YOUN (sun.fo) under OFL, so commercial use is allowed. The download is at sun.fo/suit. — [sun.fo/suit](https://sun.fo/suit/); [angryfire.kr](https://angryfire.kr/tag/SUIT%20Font)
  - The search-result summary said SUIT was designed for UI body text and stays clean at small sizes. That claim was not verified on the primary page.
- **Gmarket Sans:** SIL OFL; free for personal, corporate and commercial use. Embedding (web, app, e-book) and BI/CI use are allowed and no attribution is needed. Selling the file and changing the license are prohibited. The official source is gds.gmarket.co.kr. — [noonnu G Market Sans](https://noonnu.cc/en/font_page/366); [freefont100](https://freefont100.com/gmarket-sans/)
- **나눔스퀘어 네오 (Naver):** noonnu's license table allows print, website, packaging, video, embedding and BI/CI, and is tagged OFL. Modifying, copying and redistributing the file is allowed; selling it is not. It comes in 6 styles: 300, 400, 700, 800, 900 and variable. — [noonnu Nanum Square Neo](https://noonnu.cc/en/font_page/1053)
  - Naver retains the IP for all 나눔스퀘어 fonts, and the files may not be sold. — [portalnum](https://portalnum.com/150)
- **KoPub Dotum:** usable commercially, but few Korean PCs have it installed, so embed it or ship the font files. Avoid 굴림 and 돋움 in new documents because they look dated. Use serif only for accent quotes, and use at most 2 families per document. — [HADA Company](https://hadacompany.com/insight/8)

### Inferences
- **Recommended pairing for Sightline in Figma:**
  - **Option A (safest):** Pretendard throughout. Titles in ExtraBold or Bold, body in Regular or Medium, emphasis in SemiBold or Bold.
  - **Option B (more "designer" feel):** Paperlogy for titles and section numbers, Pretendard or 프리젠테이션 for body.

  Paperlogy's tabular numerals and Montserrat-based Latin also suit KPI figures such as "92.4%" and "1.2s".
- Noto Sans KR, the current font, is licensed fine, but the guides treat it as a neutral default rather than a "designer" signal. Moving to Pretendard is the lowest-risk visual upgrade.
- **Workflow risk:** if the deck is exported from Figma to PDF there is no font-embedding problem. If anyone opens it as PPTX on a school PC, fonts will fall back, so present from PDF.

### Gaps
- I did not fetch the official Pretendard GitHub (orioncactus) or Naver's 나눔 license page directly; the license claims rest on secondary pages that agree with each other.
- Who created Paperlogy is unresolved (see the conflict above).
- I did not find the license or official page for the 프리젠테이션 (Freesentation) body font. It is presumably the same publisher's OFL font, but that is unverified.

## Q3. What do real Korean IR, 제안서 and portfolio slides from these posts look like, and what separates the premium ones from the amateur ones?

### Takeaway
The best-looking decks share a strict, repeated header system: a thin brand rule, a small title at top-left, a section or breadcrumb indicator and a page number. They use one main color family with a single contrasting accent kept for KPIs and "before" states. KPI figures are huge, with tiny labels. Illustration comes from one consistent family: isometric 3D or photo cut-outs plus line icons. The weaker decks share a different set of traits: 4:3 format, darkened stock-photo backgrounds, saturated boxes with shadows, mixed icon styles, letter-spaced English titles on "network" banners, and generic stock people.

### Cited Findings
Per-reference observations (I viewed the images myself; hex values are sampled from the downloaded files):

1. **SEEDERS AI crop-design IR deck, by 이노그라운드.** English-language deck for overseas investors; images `innoground_1–4.jpg`. — [innoground.biz/5](https://www.innoground.biz/5)
   - **Cover and dividers:** the cover is a soft green-to-white gradient with all-caps tracked-out "AI CROP DESIGN PLATFORM" and a logo. An interstitial slide on solid deep green #005744 carries a two-line statement and three huge KPIs ("100M / 1,000+ / $8M Royalty"), each with a tiny label beneath, in pale yellow, lime and cyan.
   - **Header system:** a full-width 4–6px dark-green top rule, with the tiny brand wordmark right-aligned *on* the rule. A light gray #F3F3F3 header band holds a small bold dark-green slide title at top-left (about 14pt at this image scale). A tiny gray page number sits bottom-right.
   - **Before→after:** "10% → 80%" with a gradient arrow, red #B0172A for the before value and green for the after. A KPI row reads "8X Success rate ▲ / 1,800% Breeding speed ▲ / 1/20 Area ▼".
   - **Method comparison:** a three-cell rating strip at the bottom of the slide, "OUTPUT SLOW | ACCURACY LOW | SAFETY HIGH", repeated for each method so the cells can be compared across slides.
   - **Visuals:** isometric 3D trays and a 3D arrow-bar chart, real photo cut-outs (grapes), line icons (chip), dashed-outline group containers with about 8px radius, gray pill labels, a dotted Venn diagram, and a pill-node org chart.
   - **Palette:** deep green #005744 as main, mid green, mint tint #C7E3D6 and gray #F3F3F3, with red as the before-state accent.
   - **Density:** about 10–30 words per slide.

2. **파란컴퍼니 public proposal (제안서), "2025년 지역사회 역량강화 프로그램 운영".** Agency portfolio image `paran_portfolio_01.png`. — [parancompany.co.kr](https://parancompany.co.kr/blog/ppt-design-guide) (image `/design/PPT 디자인/01_ppt-community-capacity.webp`)
   - **Cover:** off-white with organic lime-green blobs and an isometric eco-city illustration. The section title "I. 제안 개요" sits large in green.
   - **Section numbering:** Roman numerals (I, II, IV) in a colored corner tab, plus a sub-breadcrumb such as "회사 소개 / 특장점".
   - **Headline bar:** a one-sentence headline on a green gradient bar, with the key phrase highlighted in lime or yellow, for example "…교육 시스템 고도화". This is the typical Korean 제안서 "헤드카피" (head-copy) pattern.
   - **Dense blocks:** numbered step tabs (1, 2, 3), a "Check Point" callout box, and a "KPI" black chip above before/after bar charts ('24 vs '25) with highlighted values. Line icons sit in outlined circles.
   - **Footer:** page numbers bottom-right; pages run to 46 or more.
   - **Palette:** lime #ABD381, green-teal gradient, light gray #F6F6F6, slate #576A65.

3. **Kmong portfolio #201390, "REWARDLY 리워드 기반 마케팅 플랫폼".** IR or business proposal, mid-2025; images `kmongpf201390_*.png/jpg`. — [kmong.com/portfolio/view/201390](https://kmong.com/portfolio/view/201390)
   - **Cover:** white, with vertical bright-blue #2A95FF bands, a dot-grid pattern, a navy rounded label holding the Korean tagline, a big blue English "BUSINESS PROPOSAL", and a photo inside an iMac mockup.
   - **Content slides:** English section titles (Problem Definition, Business Objectives, Service, Target Market, Competitive Advantage, Our Solution) in navy #093668 or blue. Items are numbered 01–04 in blue circles, with chevron arrows and large decorative circles.
   - **Weak points:**
     - Icon styles are mixed: navy line icons on one slide, colorful 3D/flat icons on another.
     - The title is letter-spaced on a dark "network" photo banner.
     - It uses generic, AI-looking stock people.
     - The "▶" bullets are dated.
   - **Palette:** #2A95FF, navy #093668, pale blue #D9EDFB, white.
   - **Assessment:** competent but generic. This is roughly what a mid-priced Kmong IR gig delivers.

4. **P Design (pptdesign.kr), "TERA PLATFORM Nasdaq Investor Relations", 2024.8.** Images `pptdesignkr_*.png`. — [pptdesign.kr portfolio](https://pptdesign.kr/portpolio/?bmode=view&idx=97169851)
   - **Cover:** white and left-aligned: a tracked overline "T E R A  P L A T F O R M", a bold navy title, then the date. On the right, a 3D liquid blue blob, circular photo masks (solar panel, globe), a cut-out city skyline and a fine line-wave graphic.
   - **Section divider:** a navy square holding "I", then "Executive Summary" large and bold in navy with a small gray subtitle, on a soft gradient with a blue wave and spheres.
   - **Content slides:**
     - The top-right has a chapter navigation bar (I Executive Summary | II 회사소개 | …) with the current chapter highlighted.
     - A numbered navy square chip ("1", "7") sits beside the title at top-left.
     - A dark banner carries a message sentence with the key phrase bold.
     - Tables have navy header bars, and category headers are color-coded blue, orange, green and purple.
     - A map slide has callouts.
     - The footer has the project name on the left, the page number in the center and the logo on the right.
   - **Closing slide:** a full-bleed darkened photo with the white logo centered.
   - **Palette:** navy #30519D, bright blue #1C8DE5, gray #788A93, light #CBD8DF.
   - **Density:** content slides run over 100 words, which is report-style.

5. **위너스피티 IR lecture slides.** Images `winnerspt_28/30/31.jpg`. — [winnerspt.kr](https://winnerspt.kr/ir/ir-%ED%94%BC%EC%B9%98%EB%8D%B1pitch-deck-%EA%B8%B0%EB%B3%B8-%EC%8A%A4%ED%86%A0%EB%A6%AC-%EA%B5%AC%EC%84%B1%ED%95%98%EA%B8%B0/)
   - **Design:** 4:3 format. A full-bleed, darkened stock photo (a hand holding a stopwatch) sits behind saturated red rounded boxes (#B00000-ish), with a yellow "Pitch Deck" accent and a bold Korean gothic face.
   - **Assessment:** this is the "old-school lecture" look, with every amateur marker except clutter.

Excluded or non-slide images:
- `paran_ppt-design-*.png` are AI-generated illustrations: a laptop mockup, fake slide thumbnails and a grid diagram. The grid image shows outer margin guides and a 2×2 content zone with header and footer bands, which is consistent with the 1.5 cm margin rule.
- The `kmong_article_*.png` images are stock photos. Neither set is useful as design evidence.

### Inferences
Tally across the 5 real decks:

| Feature | Count | Decks |
|---|---|---|
| **Cover:** gradient or white with a 3D or illustration element | 3 of 5 | SEEDERS, 파란, TERA |
| **Cover:** white with color bands plus a photo mockup | 1 of 5 | REWARDLY |
| **Cover:** dark photo | 1 of 5 | winnerspt, plus TERA's closing slide |
| **Header system:** persistent header with page numbers | 4 of 5 | SEEDERS, 파란, TERA, REWARDLY (partial) |
| **Header system:** chapter breadcrumb or nav bar | 2 of 5 | TERA, 파란 |
| **Header system:** thin brand rule at top | 1 of 5 | SEEDERS |
| **Section numbering:** Roman numerals | 2 of 5 | TERA, 파란 |
| **Section numbering:** "01–04" circles | 1 of 5 | REWARDLY |
| **Headline:** key-message sentence (vs. label title) | 2 of 5 | 파란, TERA (both 제안서/report-type) |
| **Headline:** label-only titles | 3 of 5 | the English IR decks |
| **KPIs as huge numerals with small labels** | 2 of 5 | SEEDERS, 파란 (KPI chip plus bars) |
| **Before→after visual** | 2 of 5 | SEEDERS (10%→80%, rating strip), 파란 ('24→'25 bars) |
| **Illustration:** isometric 3D | 2 of 5 | SEEDERS, 파란 |
| **Illustration:** 3D liquid blobs | 1 of 5 | TERA |
| **Illustration:** line icons | 3 of 5 | |
| **Illustration:** mixed icon styles | 1 of 5 | REWARDLY (amateur) |
| **Main color:** blue/navy family | 3 of 5 | |
| **Main color:** green family | 2 of 5 | |
| **Main color:** one hue family plus a contrasting accent | 4 of 5 | all except winnerspt |
| **Background:** white or very light gray | 4 of 5 | |
| **Background:** dark photo | 1 of 5 | |
| **Background:** solid deep-color interstitials for impact slides | 1 of 5 | SEEDERS |

**Premium markers:**
- A strict, repeated header and footer grid.
- One hue family plus one accent kept for numbers and problem states.
- Oversized KPI numerals.
- Illustration from one family (isometric 3D *or* line icons, never both mixed carelessly).
- Dashed or soft containers rather than heavy boxes.
- Generous whitespace in IR decks.
- Section dividers with large numerals.
- Photo cut-outs and circular masks instead of rectangular stock photos.

**Amateur markers:**
- 4:3 ratio.
- Darkened stock-photo backgrounds behind text.
- Saturated red or blue rounded boxes with drop shadows.
- Mixed icon styles.
- Letter-spaced English headings on "tech network" photos.
- Generic stock people.
- "▶" bullets.
- Pure-black text; 굴림 or 돋움 fonts.
- More than 3 colors.

**Applying this to Sightline**, with the audience being a professor and an AI-company mentor, so closer to IR and technical review than to a public 제안서:
- Keep white or #F5F7FA backgrounds and a navy main color.
- Add a thin navy top rule with a small "Sightline" wordmark, a small chapter breadcrumb top-right (01 문제 · 02 해결 · 03 모델 · 04 결과 · 05 계획), and page numbers bottom-right.
- Use big-numeral KPI slides for fine-tuning results (accuracy, latency).
- Show "manual CCTV monitoring → voice function call" as a before→after rating strip in the style of the SEEDERS reference.
- Use a solid deep-navy interstitial for the one-line problem statement.
- Use dashed containers for the pipeline diagram: STT → small LLM → function-call JSON → app.
- Use one line-icon family throughout.

### Gaps
- I did not scrape top-rated Kmong or Soomgo gig listings, review counts or best-seller rankings. Those are other researchers' scope. The one Kmong portfolio here (#201390) was reached via search, so its rating and sales rank are unknown and I cannot correlate design traits with ratings.
- Brunch pages refused curl, so brunch IR-deck example images (for example @jaeywriter/114) were not viewed.
- Behance and Notefolio Korean 사업계획서 PPT results appeared in search but were not downloaded. Notefolio returned only one small cover thumbnail.
- I counted words per slide by eye from images at mockup scale, so the counts are approximate.
- The fonts in the images could not be identified with certainty from raster images. TERA and SEEDERS appear to use a geometric Latin sans (Montserrat or Gmarket Sans-like); 파란 and REWARDLY use a Korean gothic of the Pretendard or Noto Sans KR type.
