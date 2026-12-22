# Winter Camp · Day 2 Blog Workshop — 建构计划

把这个文件放进项目根目录，交给 Claude Code 当 spec。

---

## 0. 背景（给 Claude Code 读）

- **活动**：Winter Camp（12/21–12/24）第二天，4 小时线下 workshop
- **主题**：做一个自己的网站/博客，重点在 **customization**：外观 + 文字的样子
- **参考**：2010 年代的个人博客，以及 Neocities 上装饰型个人站（Cloverbell、inkcaps、velvetblue、decayedg1rl 那一类）
- **平台**：**Neocities**（不是 Blogger，已换）
  - 免费版：网页端编辑器，改文件点保存就上线；不绑自定义域名（绑域名要 $5/月）
  - 新站默认带 `index.html` / `style.css` / `not_found.html`
  - 没有"发帖"功能 → 用文件 + 模板解决，长期方案是 Zonelets（zonelets.net）
- **人数**：6–12 人，每人自带笔记本，有投影
- **学员水平**：默认零基础，不会写代码
- **语言**：讲义和幻灯片要**中英双语**（并排或分两份，见下）

### 教学原则（重要，决定所有文件的形态）
1. **不从空白页开始**。给一个 starter 文件夹，学员上传后在上面改。
2. **分三层**：① 改变量（不碰结构）② 改 CSS ③ 改 HTML 结构。
3. **每一层都有"答案版"**，跟不上的人整个替换文件，立刻追上进度。
4. **每一步都要立刻看到效果**，Neocities 保存即上线，这是最大优势。
5. 代码片段全部**可复制粘贴**，带中文注释。

---

## 1. 交付物与优先级

今晚时间有限，严格按 P0 → P1 → P2 做。P0 做完 workshop 就能开。

| 优先级 | 交付物 | 说明 |
|---|---|---|
| **P0** | `starter/` 起步文件夹 | 没有它整场没法上 |
| **P0** | `slides/index.html` 幻灯片 | 投影用 |
| **P0** | `handout/handout.html` 学员讲义 | 学员照着做 |
| **P0** | `answers/` 三层答案版 | 救落后的人 |
| **P1** | `snippets/toybox.html` 玩具箱 | 带预览的效果库 |
| **P1** | `snippets/voices.css` 语气系统 | workshop 的核心环节 |
| **P1** | `facilitator/run-sheet.md` 流程表 | 给你和助理 |
| **P2** | `snippets/room.html` 房间首页模板 | 回家作业 |
| **P2** | `snippets/hidden.html` 藏起来的文字 | 可并进 toybox |
| **P2** | `docs/zonelets.md` 持续发帖方案 | 回家作业 |

---

## 2. 文件树

```
winter-camp-blog/
├── PLAN.md
├── slides/
│   └── index.html              # 自包含幻灯片，离线可用
├── starter/                    # 学员上传到 Neocities 的内容
│   ├── index.html
│   ├── style.css
│   ├── about.html
│   ├── posts/
│   │   └── hello.html
│   └── images/
│       └── README.txt          # 告诉学员把图放这里
├── answers/
│   ├── 01-variables/style.css          # 第一层做完
│   ├── 02-css/style.css                # 第二层做完
│   └── 03-structure/{index.html,style.css}  # 第三层做完
├── snippets/
│   ├── toybox.html             # 效果库，带实时预览
│   ├── voices.css              # 语气系统
│   ├── hidden.html             # 脚注/涂黑/折叠/双语/竖排
│   └── room.html               # 房间式首页模板
├── handout/
│   ├── handout.html            # 学员讲义（中英双语）
│   └── faq.html                # open studio 常见问题
├── facilitator/
│   └── run-sheet.md            # 流程表 + 常见故障
└── docs/
    └── zonelets.md             # 怎么继续发帖
```

---

## 3. 各文件详细 spec

### 3.1 `starter/style.css`

**最上面是一排 CSS 变量，这是第一层教学的全部内容。**

```css
:root{
  /* ——— 颜色 ——— */
  --bg: #f4f1ea;          /* 背景 */
  --ink: #1a1a1a;         /* 文字 */
  --accent: #d4145a;      /* 强调色：链接、下划线 */
  --paper: #ffffff;       /* 内容块底色 */

  /* ——— 字体 ——— */
  --font-body: Georgia, "Songti SC", serif;
  --font-title: "Courier New", monospace;
  --scale: 1;             /* 整体字号倍数 0.8–1.4 */

  /* ——— 形状 ——— */
  --radius: 6px;
  --gap: 20px;
  --border: 2px solid var(--ink);

  /* ——— 气氛 ——— */
  --tilt: 0deg;           /* 元素歪多少 */
  --grain: 0;             /* 噪点浓度 0–1 */
  --blur: 0px;
}
```

要求：
- 每个变量**上面一行中文注释**，说明改它会发生什么
- 页面所有样式都只通过变量取值，改一个变量整站跟着变
- 文件末尾留一块 `/* ====== 在这里加你自己的 CSS ====== */`
- 自带 `@media (max-width: 700px)` 手机适配

### 3.2 `starter/index.html`

结构简单、语义清楚、注释写明每一块是什么：

- `<header>`：站名、一句简介、导航（home / about / posts）
- `<main>`：最近的帖子列表（手写 `<li><a>`，3 条示例）
- `<aside>`：侧栏小工具区 —— **about me**、**currently**（listening / reading / feeling）、**links**（blogroll）
- `<footer>`：版权、一句话
- 每块前后有 `<!-- ===== 侧栏：想删就整块删掉 ===== -->` 这种注释
- 不用任何框架、不引外部 JS

### 3.3 `starter/posts/hello.html`

一篇示范帖子，同时是**帖子模板**。顶部注释写清楚：
```html
<!-- 写新帖子：复制这个文件，改名字（比如 2026-12-25-xxx.html），
     改标题和正文，然后回 index.html 加一条链接 -->
```
正文里要用到语气系统的 class，当现场示范。

### 3.4 `snippets/toybox.html`

一个页面，分组列出效果。**每个效果左边是实时预览，右边是可复制的代码块**，带复制按钮。

分组和条目：

- **鼠标**：自定义鼠标图 / 闪光拖尾 / 手电筒（页面全黑，只有鼠标周围亮）
- **文字**：打字机 / 故障错位 / 霓虹闪烁 / hover 时字母散开 / 彩虹渐变流动
- **质感**：胶片颗粒 / CRT 扫描线 / 纸张纹理 / 元素轻微漂浮
- **互动**：点击盖贴纸 / 可拖动的窗口 / 滚动时背景变色 / 视差
- **声音**：hover 发出一声 / 迷你播放器
- **彩蛋**：藏起来的链接 / Konami code / 晚上自动变暗

要求：纯 CSS 的尽量纯 CSS；要 JS 的，JS 不超过 10 行，写在同一个代码块里。

### 3.5 `snippets/voices.css` —— 语气系统（核心环节）

每个"语气"是一个 class，写帖子时随时套用。全部要有中文注释说明用在什么场合。

| class | 效果 |
|---|---|
| `.whisper` | 很小、很淡、行距很紧 |
| `.shout` | 超大、粗、略歪 |
| `.aside` | 挂在页边，像批注（桌面 absolute，手机变成缩进） |
| `.crossed` | 划掉但还看得见 |
| `.redacted` | 涂黑，hover 才显示 |
| `.spoiler` | 点一下才展开（用 `<details>`） |
| `.hand` | 手写字体 |
| `.glitch` | 抖动错位 |
| `.voice-other` | 换一个颜色，代表另一个人在说话 |

配一个 `voices-demo.html`：同一段文字套上不同语气各演示一遍。

### 3.6 `snippets/hidden.html` —— 藏起来的一层

可直接复制的片段：脚注（点开/hover）、单词 hover 提示、涂黑、`<details>` 折叠、双语并排、双语 hover 切换、中文竖排（`writing-mode: vertical-rl`）。

### 3.7 `snippets/room.html` —— 房间式首页（回家作业）

一张图当背景，上面若干可点区域（用 `<map>` 或绝对定位的透明 `<a>`），hover 发光。注释里给出替换自己照片的步骤。

### 3.8 `slides/index.html`

**自包含单文件 HTML 幻灯片**，不引 CDN（现场可能没网）：

- 左右方向键 / 空格翻页，`F` 全屏，右下角页码
- 16:9，字号要大（正文 ≥ 28px，代码 ≥ 24px）
- 深色底浅色字（投影更清楚）
- 代码块用等宽字体 + 语法高亮可以不要，但要**行号和高亮当前讲到的行**（简单实现：某行加 `.hl` class）
- **每页中英双语**：中文为主，英文一行小字在下面
- 每页右上角标时间段（如 `70–85`），方便对流程表

**幻灯片大纲（按流程）**

1. 封面：Winter Camp / Meet me in Utopia / Day 2
2. 今天结束时你会有什么（一张截图：做好的站）
3. 2010s 博客考古：6–8 张参考站截图（Scarfolk / Cloverbell / inkcaps / Style Rookie / MONSTER BRAINS…）
4. 网站是什么：一个文件夹，里面是文件。HTML = 结构，CSS = 样子
5. Neocities 是什么：你的文件夹放在别人的服务器上，改完保存就上线
6. 注册 + 上传 starter（分步截图）
7. 第一层：变量（截图 + 改一个颜色的前后对比）
8. 第一层练习：把页面调成一首歌的样子
9. 第二层：CSS 是什么（选择器 → 属性 → 值，一张图）
10. 第二层：字体 / 间距 / hover / 滚动条 / 手机版
11. 玩具箱：挑 3 个（强调只能挑 3 个）
12. 第三层：HTML 结构，标签要成对，改顺序 = 改信息优先级
13. 语气系统：同一段话的几种说法（现场演示）
14. 写第一篇帖子
15. 藏起来的一层
16. 侧栏：about / currently / blogroll
17. 展示环节规则（每人 30 秒）
18. 回家作业：房间首页 / Zonelets / 继续发帖
19. Open studio：能帮什么忙
20. 收尾：链接表 + 大家的站

### 3.9 `handout/handout.html`

学员讲义，单文件，中英双语。内容：
- 开始前准备（笔记本、充电器、邮箱、3–5 张图、一段 150 字以内的文字）
- 注册 Neocities 的步骤
- 上传 starter 的步骤
- 三层分别改什么，每层列出可以试的东西
- **出问题怎么办**（见下表）
- 继续学的资源

**故障对照表（讲义和 run-sheet 都要有）**

| 症状 | 多半是因为 |
|---|---|
| 页面空白 / 只显示一半 | 有标签没关，或 CSS 少了一个 `}` |
| 改了没变化 | 没点保存；或在看本地文件不是网站地址 |
| 图不显示 | 文件名大小写错了，或没放进 `images/` |
| 样式全丢了 | `<link>` 里的 `style.css` 路径错了 |
| 手机上要横着滑 | 缺 viewport meta，或图太宽 |
| 彻底改乱了 | 重新上传 starter 对应的答案版 |

### 3.10 `facilitator/run-sheet.md`

把之前 4 小时的流程表改成 Neocities 版，四段 + 两次休息 + open studio。要包含：
- 每段的时间、你做什么、助理做什么
- **检查点**：每段结束时全体在共享链接表里贴自己的网址
- 常见故障表（同上）
- 节奏控制：第二段最容易超时，110 分钟还没开始玩具箱就直接贴答案版
- 场地清单：投影、插线板、wifi、音箱、共享链接表（二维码）、备用笔记本

### 3.11 `docs/zonelets.md`

说明为什么需要它（Neocities 没有发帖功能），怎么接，以及"不想用 JS 的话就手动复制模板"的替代方案。

---

## 4. 今晚的执行顺序

1. **先跑通一遍真的流程**：注册一个测试 Neocities 账号，手动上传 starter，确认编辑器、保存、上线都正常。**所有截图从这里来。**
2. `starter/`（P0，最重要）
3. `answers/` 三层（直接从 starter 派生，不要手写）
4. `handout/handout.html`
5. `slides/index.html`（截图用第 1 步拿到的）
6. `snippets/toybox.html` + `voices.css`
7. `facilitator/run-sheet.md`
8. 剩下的 P2

**每做完一个文件就在浏览器里打开确认**，不要攒到最后。

---

## 5. 验收清单

- [ ] starter 上传到一个全新的 Neocities 账号后，首页正常显示
- [ ] 只改 `:root` 里的变量，整站外观明显改变
- [ ] 三层答案版都能整个替换掉 starter 的对应文件，页面不坏
- [ ] 玩具箱里每个效果都能复制粘贴后直接生效
- [ ] 幻灯片离线打开正常，键盘翻页正常，投影距离下字够大
- [ ] 讲义中英文都通顺，步骤和现在的 Neocities 界面一致
- [ ] 手机上打开 starter 不会横向滚动

---

## 6. 时间不够时砍什么

按这个顺序砍：房间首页 → Zonelets 文档 → 藏起来的一层（并进玩具箱）→ 玩具箱减到 8 个效果 → 幻灯片的考古部分改成直接开浏览器看。

**绝对不能砍**：starter、答案版、故障对照表。
