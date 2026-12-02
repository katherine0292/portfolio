# Next Step · 作品集视觉 Demo

打开 [`demo/index.html`](index.html)（直接用浏览器打开，或在仓库根目录运行 `python3 -m http.server` 后访问 `/demo/`）。

这是一个 **流程 + 风格** 的样板，不是成品：8 个项目只放了关键事实，用来检验每种视觉世界承载真实内容时的样子。

## 核心概念

你的所有项目都在回答同一个问题：**当信息不确定、界面挡路、或日常流程被打断时，人如何走出下一步？**
所以作品集本身也被设计成“会解释自己、会被打断再恢复”的界面：

| 机制 | 来源 | 作用 |
| --- | --- | --- |
| **中断式开场** | Remembering in Motion | 加载到 62% 时故意“中断”，然后显示 “where was I?” 并恢复。三秒内讲清你的主题。 |
| **WHY 面板** | Wildling 的 MIND 面板 | 左下角常驻，实时说明当前页面考虑过哪些布局、最后选了哪个、为什么。 |
| **旅程轨道** | Transfer Coach 的行程进度 | 右侧显示 Boot → Hero → Work → Case → Process → Contact，可点击跳转。 |
| **“尚未证明”章节** | 各仓库的 honest scope 习惯 | 每个案例最后一章写清楚哪些结论还没验证。 |

## Demo 流程

`00 Boot` 中断与恢复 → `01 Hero` → `02 Work` 项目索引 → `03 Case` 案例（从点击位置圆形展开，←/→ 切换，Esc 关闭）→ `04 Process` 四步方法 → `05 Contact` 磁吸按钮。

## 四个视觉世界（底部切换，或按 1–4）

| 世界 | 融合的参考 | 关键体验 |
| --- | --- | --- |
| **1 Departure** | Dennis Snellenberg · Daniel Spatzek | 撑满屏幕的宽体名字（字母悬停时变窄）、技能跑马灯、**翻牌式出发看板**列出项目，悬停时项目图跟随光标、状态重新翻牌。 |
| **2 Mind OS** | Jason Yuan | 极光暗色玻璃质感。**命令栏**可输入关键词或选择三种审阅视角来筛选项目；每个项目是一个窗口，附带 MIND 读数（用户需要 / 设计选择）。⌘K 随时唤起。 |
| **3 Clay Island** | David Heckhoff · Luca | 可拖拽旋转的 **3D 黏土小岛**，每个项目是一个来自它自身世界的物件：水獭、小猫、黑胶、巴士、冰箱、声波、包和钥匙、图表。下方有不依赖 3D 的卡片列表作为备用。 |
| **4 Field Notes** | Queenie · Luca | 方格纸研究墙，三张便利贴写着你关注的三种情境；项目是**可拖拽的证据卡片**，手写批注写着每个项目的关键结论。 |

## v2 · Motion Studies（[`demo/v2/index.html`](v2/index.html)）

方向：保留 David Heckhoff 的空间感和镜头运动，以及 Jason Yuan 的编辑式项目排版，但改用明亮、克制的材质。配色保持安静，把冲击力集中在动效上。需要用本地服务器打开（`python3 -m http.server`，然后访问 `/demo/v2/`），粒子取色需要同源图片。

| 方案 | 参考 | 关键体验 |
| --- | --- | --- |
| **A Gallery** | Heckhoff · 空间 | 滚动驱动镜头穿过一条白色画廊长廊，作品挂在左右交错的展板上，镜头随之蛇形移动并有远景雾化。点击展板，图片从 3D 空间飞出，变成案例封面。 |
| **B Studio** | Heckhoff · 物件 | 实时 3D 转台上放着 8 个抽象雕塑，每个对应一个项目：圆环、卵石、黑胶、路线丝带、声波柱、罐子、断开的环加一颗蓝球、柱状图。可拖拽旋转；点开后物件转到左侧继续展示，案例从右侧滑入。 |
| **C Canvas** | Jason Yuan · 排版 | 所有项目、决策和证据都排在一张无限画布上。开场从名字拉远看到全图；点击项目时镜头先拉远、再平移、再推近。带缩略地图。 |
| **D Particles** | Jason Yuan · 编辑式索引 | 左侧是大字号项目索引；名字由几千个粒子组成，会避开光标。悬停某个项目时，粒子重组成该项目的图像；点击后粒子炸开，真实图片飞入成为封面。 |

## v3 · Exhibition（[`demo/v3/index.html`](v3/index.html)）

基于 v2 的 Gallery 继续深化：沉浸式的暖调深灰展厅，像 T 台一样用聚光灯打亮作品，但整体不走暗黑风。案例页仍然使用统一的浅色简约模板。

1. **入口**：名字被一束灯光照亮，左下角是“展览导览”，列出三个展厅、各自的作品数和重点作品。
2. **三个展厅 = 三个分类**：I AI 产品与信任 · II 体验、无障碍与恢复 · III 研究与证据。每个展厅有一道门，门框上写着展厅名，并用不同色温的灯光区分；穿过门时会有一次灯光闪变，表示进入了新的空间。
3. **每次滚动停在一件作品前，像翻页一样**。镜头停下时，侧边卡片会写明分类、项目类型、背景（公司或客户）、我的职责、所处阶段，并提供案例入口。每个展厅的重点作品展板更大，并带有 Featured 标记。
4. **最后一个展厅**：所有展板从身后飞回，按分类钉到一面墙上，所有作品一目了然。
5. **总览板**：三列分类卡片，每张写明类型、背景、职责和阶段，可按分类筛选；下面是“能力 → 对应项目”的对照表，方便招聘方快速了解。
6. 之后是工作方法和联系方式。

## v4 · Gallery Walk（[`demo/v4/index.html`](v4/index.html)）推荐

在 v3 的基础上回到初版 Gallery 的空间布局：去掉展厅门，展板左右交错，整体是暖调深灰加聚光灯。

1. **画廊**：每次滚动（或 ↑↓、轻扫）翻一页，镜头平稳移到下一件作品。停下时侧边卡片说明分类、类型、背景、我的职责和阶段。三个展厅只用悬浮的章节标题区分。
2. **展板**：走完最后一件作品后进入 Canvas 板式。先显示 Canvas 的开场标题；再往下滑，镜头拉远，露出整块按分类排好的展板。之后可以自由拖动、缩放，点击作品放大，再点一次进入案例。展板背景沿用展览的色调。
3. **底线翻页**：展板底部有一条底线。滑到底线后继续往下滑，会出现进度条；滑满即翻页到尾页（工作方法、能力对照、联系方式），不会再出现一次回顾。在尾页顶部往上滑，可以翻回展板。

**性能**：走廊的地面、墙和天花板改用 2D canvas 绘制（与 3D 展板使用同一套透视计算），不再用超大的 3D 图层；光束去掉了模糊滤镜；滚动改为按手势翻页，不再和原生滚动互相拉扯。在没有 GPU 的测试浏览器里，帧率从 v3 的约 3 fps 提升到约 31 fps。

## v5 · 景深与配色（[`demo/v5/index.html`](v5/index.html)）

在 v4 的基础上增加两项：

- **景深虚化**：镜头停在展厅章节时，整个展厅虚化，章节标题、一句说明和作品按钮居中显示；停在某件作品时，只有这件作品清晰，走廊和其他展板都虚化；入口处标题清晰，远处的展板虚化；在展板里点开某件作品时，其他内容同样虚化。镜头一移动，虚化就褪去。
- **四种配色**（右上角切换，也可以在链接后面加 `#dark` / `#light` / `#vivid` / `#aura`）：
  - **Dark**：暖调深灰加聚光灯（v4 的配色）
  - **Light**：日光展厅，暖白墙面，柔和的投光
  - **Vivid**：每个展厅涂一种饱和色（朱红 / 钴蓝 / 明黄），展板背景是钴蓝
  - **Aura**：浅灰底色，每件作品背后有一团珊瑚、橙、黄的柔光渐变，展板和尾页的背景也有缓慢漂移的光晕

## v6 · Aura（[`demo/v6/index.html`](v6/index.html)）当前推荐

- 只保留 Aura 配色。
- 画廊中去掉了展厅分类标题这一站，一次滚动直接从一件作品走到下一件。分类信息只保留在作品卡片的小标签、顶部的位置提示和入口导览里。
- 光晕改为屏幕平面上的一层柔光，位于作品下方，不会挡住作品或文字。镜头停下时，光晕落在当前作品背后，并偏向远离介绍卡的一侧；三团光会随鼠标轻微偏移，颜色随所在分类变化。展板页和尾页也有同样会跟随鼠标的光晕。
- 远景雾化改在走廊的 2D canvas 里绘制，位于作品下方，不再让标题变灰。
- 手机端：名字分两行；作品停留时镜头上移，介绍卡变为不透明的底部卡片，只显示背景和职责；展板改为单列、加大字号；案例页顶栏精简。

## v7 · Aura 中英双语（[`demo/v7/index.html`](v7/index.html)）当前推荐

- 右上角可切换 EN / 中文，所有文案、分组名称、作品介绍、展板和尾页都会切换；语言选择会被记住，也可以在链接后加 `#zh` 直接打开中文版。
- 作品展板、介绍卡、展板里的作品、尾页的能力标签，点击后都直接在新标签页打开该项目在 GitHub Pages 上的作品集。
- 手机端：
  - 入口名字缩小，导览卡左右对齐。
  - 展板向下拖动带惯性。
  - 翻页阈值调低，在底线处松手即翻页；展板末尾的“翻到下一页”也可以直接点击。

## v8（[`demo/v8/index.html`](v8/index.html)）当前推荐

- 作品链接跟随语言：点击时把所选语言写入对应项目网站的语言设置（各站点使用各自的 localStorage 键，例如 `wl-lang`、`tc-lang`、`poa-lang`），并在链接后附加 `?lang=`。只有当本作品集也部署在 `katherine0292.github.io` 下时才会生效，因为这些站点读不到 URL 参数，只能共享同一个域名下的浏览器存储。
- Wildling 有两个按钮：“查看作品集”（`/wildling/portfolio/`）和“在线试玩”（`/wildling/`）；封面换成作品集首屏海报（`assets/previews/wildling-portfolio.webp`）。
- The Price of Arrival 链接改为 `/Data-Visualisation/portfolio/`。

## v9（[`demo/v9/index.html`](v9/index.html)）当前推荐

- **定位**：产品经理，侧重 AI 产品与体验，兼顾 PM 求职。
- **分类改为三类**：AI 产品（CircleU、Wildling、FoodSense）· 产品与体验 · 合作项目（Transfer Coach、MusicTag）· 研究与数据（Remembering in Motion、Who Said What When、The Price of Arrival）。
- **项目性质标签**：每个项目名下方直接写出项目类型，例如“HCI 研究论文 · 田野研究”“论文 Benchmark · 音频 AI”“数据驱动可视化叙事 · Tableau”。
- **措辞**：全部文案改为简洁、专业的表达，内容依据简历与各仓库。
- **尾页**：改为“关于我”，内容取自简历（PM 版），包括简历照片的抠图、个人简介、关键数据、经历、教育背景与技能，不再重复项目回顾。

## v10（[`demo/v10/index.html`](v10/index.html)）当前推荐

在 v9 基础上加入背景音乐：用 Web Audio 实时生成（柔和铺底、钟琴旋律、低音），不需要音频文件。不同区域使用不同调性和速度，切换时交叉淡入淡出：入口 C · AI 产品 D · 产品与体验 F · 研究与数据 A 小调 · 全部项目 G · 关于我 E♭。右上角可随时开关，选择会被记住。打开页面时会尝试自动播放；浏览器拦截时，在第一次点击、触摸或按键时开始播放。

## v11（[`demo/v11/index.html`](v11/index.html)）当前推荐

- 定位措辞统一为“AI 产品与体验”，去掉“产品经理”和求职方向。
- 走完展厅直接进入项目展板，不再出现中间的标题页。
- FoodSense 归入“产品与体验 · 合作项目”。
- 关于我：一段简短介绍、缩小的人像、经历与教育各一行列表，以及简历按钮。简历链接填在 `RESUME_URL` 常量中。不放 GitHub 链接。

## v12（[`demo/v12/index.html`](v12/index.html)）当前推荐

- 首屏改为一句定位：“我将用户研究转化为可运行的 AI 产品体验，关注不确定性、纠错与用户掌控。”并加入显眼的“查看全部项目”按钮，桌面和手机都有。
- 分组改为 AI 产品 / 体验设计 / 研究与数据；项目来源（客户委托、委托项目）写进项目类型标签。
- 每个项目增加一个简短状态标签，标明完成度（原型、模拟、试点、待测、TestFlight 版本）。
- 数据与完整案例同步：Wildling 五项需求、123 个测试、三层原因模型；Transfer Coach 独立完成；MusicTag 的旧版委托表述已在 v14 按作者核实改为 Spotify 校企合作，可用性测试待开展；WSW 为 178 个对话轮次、试点待独立听审；CircleU 的 TestFlight 数据来自 1.0 首个版本。
- 手机端隐藏展板底部的标题栏，只保留介绍卡中的标题。

## v13（[`demo/v13/index.html`](v13/index.html)）当前推荐

- “查看全部项目”按钮下方增加说明：“或向下滑动，逐件浏览展览 ↓”。
- 从展板翻到“关于我”：展板在底线处停稳后，再滑一下就会立即开始翻页，不再等待滚动停止；滚动惯性带到底线时不会误触发翻页。

## 下一步建议

1. 先选主世界：Departure 最适合招聘方快速浏览；Clay Island 记忆点最强。
2. 混合使用：比如 Clay Island 做首页，Departure 看板做 `/work`，Field Notes 做研究类案例页。
3. 把案例页的 `05 Media slots` 换成真实视频、前后对比和原型链接。


## v14 · Freelance 实践（[预览](v14/index.html)）

- 关于我新增四项独立委托：Wildling、FoodSense、Transfer Coach 与 The Price of Arrival，简要说明项目类型、个人工作与委托方。
- 同步中英文项目卡片与案例背景；MusicTag 按作者核实归为与 Spotify 合作的校企项目，单独列入项目经历。
- 无公开委托方名称的项目标明未具名；研究项目与独立委托分开表达，保留原型、模拟及待测状态。


## v15 · 论文经历与照片位置（[预览](v15/index.html)）

- 桌面端将个人照片向左微调，手机端保持原有布局。
- 在经历部分增加 HCI 论文研究与音频 AI Benchmark 论文经历；后者据本人说明标注通讯作者及论文即将发表。
- 将论文发表状态与 benchmark 试点的验证状态分别标注。


## v16 · 研究项目命名（[预览](v16/index.html)）

- 根据作品集浏览场景，将研究与数据项目的展示名称改为 HCI Research、Data Benchmark 和 Data Visualisation，项目链接及内容保持对应。


## v17 · 关于我布局（[预览](v17/index.html)）

- 独立委托项目改为左侧项目、右侧类型和委托方的横向排版。
- 论文与研究经历移动至教育背景下方，桌面端个人照片再向左调整；保留手机布局与项目链接。


## v18 · 项目海报（[预览](v18/index.html)）

- 展厅与项目面板统一使用提供的八张 16:10 项目海报；新素材以高质量 WebP 发布，保留原始像素尺寸。
- 沿用每个项目的链接、背景与当前布局；保留旧版本素材及历史演示。


## v19 · 关于我简介（[预览](v19/index.html)）

- 将中英文简介调整为直接自述口吻。


## v20 · Cider 经历（[预览](v20/index.html)）

- 更正 Cider 职责为产品国际运营，并同步英文表述。


## v21 · 经历与原型技能（[预览](v21/index.html)）

- 原型技能改为 SwiftUI 和 JavaScript。
- 将项目经历与实习经历分开。


## v22 · 英文首页提示（未单独发布）

- 简化英文浏览提示并限制宽度，保持按钮下方居中、适应手机和桌面布局。


## v23 · 项目分类网格（[预览](v23/index.html)）

- 展厅之后改为按既有三类分组的固定项目卡片，用原生滚动浏览；每张卡片展示海报、项目名称、类型和职责。
- 移除该区域的画布拖拽、缩放与小地图；手机端保持两列卡片。首页滑动提示改为向上滑动。


## v24 · 项目板块视觉与交互调整（[预览](v24/index.html)）

- 恢复点阵背景、随鼠标移动的 Aura 光晕和较紧凑的项目尺寸；图片固定框内点击轻微放大并跳转。
- 保留双列及分类导航，移除项目标题下划线，并恢复面板末尾滑动进入关于我。

## v25 · Wildling 封面更新（[预览](v25/index.html)）

更新 Wildling 项目的画廊及项目面板封面。

## v26 · FoodSense 委托团队（[预览](v26/index.html)）

补充 FoodSense 项目的委托团队 pantrypal。

## v27 · 展厅快速穿行（[预览](v27/index.html)）

点击“查看全部项目”后先快速穿过展厅，再进入项目列表；手动浏览保持可用。

## v28 · 查看全部项目的快速穿行与项目文字（[预览](v28/index.html)）

基于 v27 的视觉，改了三处。

- **快速穿行**：点击“查看全部项目”后，镜头沿展厅快速走到最后一件作品，用的是点击右侧导航“入口”时快速退回展厅的那套运动（同样的时长算法和缓入缓出），方向相反。到达前，项目列表在最后的减速阶段淡入，与退回时展厅淡入的做法对应。穿行时滚动、滑动或按键会停下，并停在最近的作品上。
- **项目列表文字**：每张卡片恢复项目类型、状态标签、简介、背景、职责、三条要点与三个数据；手机端改为单列。
- **表述对齐简历**：要点和数据按简历（AI 产品体验设计版）调整，例如 CircleU 为“20 份问卷＋3 场深度访谈”“339 项自动化测试”，TripView 为“6 条洞察、7 位通勤者覆盖 3 类场景”，FoodSense 的委托方写作 PantryPal，HCI 研究的角色写作“研究者”。
- **快速穿行改为由慢到快**：开头几乎静止，和退回入口一样有一小段停顿感，然后持续加速，不再在末尾减速；项目列表在镜头仍在加速冲刺时淡入。中途打断时，镜头会顺势滑到下一件作品并平稳刹停。
- **简历按钮**：“关于我”里的“简历 ↗”现在打开 `assets/Katherine-Lin-Resume.pdf`，在新标签页中显示。

## v29
v28 + the resume button follows the language: English visitors open `assets/Katherine-Lin-Resume-EN.pdf`, Chinese visitors `assets/Katherine-Lin-Resume.pdf`.

## v30
v29 + "View all projects" jumps straight to the board (the camera run is gone); board cards show only image, title and type, with larger images on desktop and a capped width on phones; project names, roles and About copy match the resume; case pages lead with key numbers and fold the details; music is off until switched on; resume PDFs updated.

## v31
v30 + case pages rebuilt for a quick read: header (type, role, context), "What I did" in three lines, key numbers and status, then the project link. The folded details and placeholder slots are gone; English and Chinese both.

## v32
v31 + project links open inside the portfolio: a full-screen frame with a "Back to portfolio" button (also Esc, and the browser back button). Ctrl / Cmd-click still opens a new tab, and the bar keeps an "Open in new tab" link.

## v33
v32 + case pages for the five main projects (CircleU, Wildling, TripView, FoodSense, MusicTag) rewritten for a quick read from two angles: AI product view (problem, insight or requirements, decisions, result) for CircleU and Wildling, UX design view (hi-fi screens first, then problem, research, design, result) for the other three. Hi-fi screens sit in a swipeable strip with a tap-to-enlarge viewer, so the UI can be seen without leaving the portfolio. The full project page opens inside the portfolio.

## v34
v33 + gallery panel and board cards use the resume's titles (organisation as the type line, position as the role) and drop the "view project" button; board cards open the concise case page; the embedded project frame has no top bar, only a small translucent back button at the bottom left that folds to a circle after a moment.

## v35
v34 with the in-page project frame removed: project links go straight to each project's Pages site again (same tab), the fuller one-paragraph descriptions are back in the gallery panel, and the resume titles stay.

## v36
v35 with the About lists rewritten to mirror the resume: core experience, work experience (Freelance, Sydney), internships, education and other projects, with the resume's organisation names and positions. Each project row still links to its Pages site.

## v37
v36 with the opening line restored to the original wording ("I turn user research into working AI product experiences…") and "Sydney" removed from the eyebrow lines above the title and the board.

## v38
v37 with the project titles replaced by the company or client names (Apple, Stamp Gallery, TripView, PantryPal, UTS × Spotify, UTS, Data Annotation, Harbourline Education Consulting). The project name moves to the line under the title. Gallery panel, board cards, case pages and the entrance guide all follow, in both languages.

## v39
v38 with the "Experience design" category renamed to "UI&UX" in the rail, the board headings, the chips and the gallery chapter title, in both languages.

## v40
v39 with new covers for CircleU, Wildling, TripView, FoodSense and MusicTag (assets/previews/cover-*.webp), used in the gallery, the board and the case pages. The other three projects keep their previous covers for now.

## v41
v40 plus new covers for HCI Research and Data Annotation (cover-*.webp), and the hover glow on the board is capped at its original size so the larger cards no longer flood the section with colour.

## v42
v41 with the newest covers for Stamp Gallery, UTS × Spotify and Data Annotation (assets/previews/cover2-*.webp).

## v43
v42 with new covers for CircleU (Apple Foundation), TripView (train icon) and Harbourline (assets/previews/cover3-*.webp).

## v44
v43 with the gallery frames reduced to the photo only (no title, type or key-project label under the picture) and a thinner frame.

## v45
Board redesigned as an even contact-sheet grid (2 / 3 / 3 columns, tight gaps, rounded corners, a gentle reveal on scroll), About now continues the board in one scroll instead of a separate page-turn, one type system across the site (serif for display, sans for reading, mono only for small labels), and the new Apple Foundation cover.

## v46
v45 with the gallery info card centred on the picture frame (it was sitting higher than the frame) and made a little more compact.
The Data Annotation cover uses the version without text (cover-who-said-what-when.webp).

## v47
v46 with the three category titles renamed: AI product & experience (AI 产品与体验), UI&UX, User research & data (用户研究与数据), in the rail, board headings, chips, gallery chapter titles and the board intro line, in both languages.

## v48
v47 with new covers for TripView and Harbourline (assets/previews/cover5-*.webp).

## v49
v48 with the data annotation line rewritten ("AI audio data annotation · corresponding author, paper expected Jan 2027") and Harbourline Education Consulting renamed to Harbour Education Consultancy everywhere on the site, both languages.

## v50 · One-page story（[`demo/v50/index.html`](v50/index.html)）

只有一条连续的上下滚动，没有翻页或模式切换：首屏（你的真人照片，会随光标微倾，底部柔和淡出）→ 三幕个人特质（AI 融入产品 / 懂技术 / 用证据判断，背景与道具随滚动变化）→ 她随页面滚走 → 三类工作的分类卡片（UI/UX 与 AI 产品、交互装置与硬件、用户研究与数据）→ 背景经历 → 联系。

- 字体与简历 PDF 一致：英文 Carlito，中文 Noto Sans SC。
- 项目卡片只保留：背景、项目名、类型、我的角色；点击打开各自的案例页。
- 依赖放在 `assets/vendor/`（three.js、GSAP、Lenis），需要用本地服务器打开（`python3 -m http.server`）。
- 页面在 WebGL 或库加载失败时退回为静态版本。

## v51 · Fixed-size one-pager（[`demo/v51/index.html`](v51/index.html)）

v50 的简化版：去掉 3D 与滚动换姿势的介绍，三句“设计师”介绍直接放在首屏，和照片、简历按钮一次看完。

- **首屏即全部介绍**：名字、定位语、三句“XX 的设计师”（悬停位移、点击跳到对应的项目分类）、简历（随语言切换）、照片（光标轻微视差）。
- **固定尺寸**：所有字号与间距都是固定 px，只有一个 ≤760px 的手机档位，窗口缩放不会改变版式。
- **三类工作**：UI/UX 与 AI 产品、交互装置与硬件、用户研究与数据；统一尺寸的卡片，只保留背景、项目名、类型与我的角色。
- **联系带**：页面末尾一条紧凑的深色带，“联系我”直接打开邮件。
- 字体：英文 Carlito，中文 PingFang SC / Noto Sans SC（常规字重），与简历 PDF 一致。
- 只依赖 GSAP、ScrollTrigger、Lenis（`assets/vendor/`）；three.js 仅 v50 使用。
- **动效（v51 升级）**：三句介绍悬停时，一组项目封面扇形跟随光标并解码文字；标题遮罩升起，卡片擦除式揭开并随光标 3D 倾斜、带高光，按钮磁吸；整页叠一层纸张颗粒。WebGL 不可用或“减少动态效果”时自动退回静态照片。
- 英文字体统一：中文页中的英文/数字用与英文版相同的字重与字距。
- **修订**：去掉了照片的半色调显影；顶部只保留名字；恢复 v49 的实时合成音乐（右上角 Sound 开关，每个区域一种调式并渐变切换，默认关闭、记住选择）。
- **首屏头像（v51）**：照片换成黏土风格的插画头像。底图是抹掉眼睛的版本，眼睛用 SVG 叠加：鼠标在首屏范围内时瞳孔跟随鼠标方向转动，鼠标离开（或触屏）时随机轻微环顾，并每隔几秒眨眼（偶尔连眨两次）；“减少动态效果”时保持静止。
- **鼠标动效（v51 更新）**：光标改为一条暖陶土→鼠尾草绿的“丝带”拖尾（弹簧链实现，非逐点叠加，所以是连续的一条）；悬停项目卡片时光标变成陶土色圆形 “View”。首屏文字区加入“球面放大”：鼠标靠近时，光标所在那一行的字逐字符放大（最大约 1.24 倍，以光标为中心向两侧平滑回落）；触屏与“减少动态效果”下关闭。
- **眨眼**：改为上眼睑自上而下合拢（约 70ms）、停一拍、再较慢睁开（约 180ms），两只眼错开几毫秒，偶尔连眨两次，视线跳动时有概率带一次眨眼。
- **小人周围的 3D（v51 恢复）**：头像周围的 three.js 场景——两条倾斜旋转的光圈（带绕行小球）、一圈点状光环、浮动的笔记本电脑与手机（屏幕是 CircleU 截图）、绕转的方块与星星，随鼠标/手指轻微视差。用一块不可见的“头像轮廓遮挡板”写入深度，所以光圈的后半圈真的在她身后、前半圈在她身前。WebGL 不可用或“减少动态效果”时只显示头像。
- **触屏**：手指拖动时，文字球面放大、丝带拖尾、眼睛跟随都生效，松手淡出。
- **简化（v51）**：头像周围只保留一台悬浮的 3D 笔记本（右侧，轻微漂浮与视差），删除了手机、光圈、方块、星星与点状光环；画布限制在头像右侧，不进入左边文字区、不遮挡脸。
- **头像 3D（再调整）**：电脑完整地放在头像右前方；方块与星星回归，但只在身体下半部分绕转（不碰脸、不进入左侧文字区、不穿过电脑）。3D 画布的位置与比例由头像的实际尺寸换算，桌面与手机一致。
