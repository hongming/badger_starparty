# 飞獾座 · Badger

> 在麒麟座的一片“空白天区”里，用八颗真实恒星，拼出一只低头拱土的小獾。

<p align="center">
  <a href="badger_constellation/badger_cover.png"><img src="badger_constellation/badger_cover.png" width="760" alt="飞獾座寻星图：八颗真实恒星连成一只低头拱土的小獾"></a>
</p>

**飞獾座（Badger）** 是夜语星趴为冬季 Star Party 设计的一组**双筒星象（asterism）**：八颗真实恒星连成一只低头拱土的小獾，整体跨度约 **3.6°**，完整落在 **5° 双筒视场**内；从鼻尖向东北约 3.25° 的 S Mon，是 1° 望远镜里的圣诞树星团（NGC 2264）树基。它不是国际天文学联合会（IAU）划定的 88 个星座，而是麒麟座里一组有名字、有故事、可以亲手找到的星象。

| 一眼看懂 | |
|---|---|
| **在哪里** | 麒麟座 Monoceros，猎户座与双子座之间 |
| **长什么样** | 低头拱土的小獾：13 Mon 鼻尖、14 Mon 眼、16 Mon 臀、17 Mon 尾尖 |
| **多大** | 八颗星，跨度约 3.6°，5° 双筒可完整装下 |
| **什么时候看** | 冬季 1–2 月 20:00–23:00；上海 2026-12-13 01:14 模拟 |
| **用什么看** | 5° 双筒看全身；1° 望远镜看 S Mon + NGC 2264 |
| **性质** | 新提出的双筒星象，非 IAU 官方星座 |

## 故事

> 每年冬天，当猎户升起，一只小獾便会从银河深处飞来。
>
> 它越过麒麟的背脊，在一棵由星星组成的圣诞树下，寻找自己的家。
>
> 如果你有一副双筒望远镜，或许就能找到它。
>
> 它叫飞獾。

## 三步找到飞獾

1. **找树。** 先认猎户腰带三星，再看肩头泛红的参宿四。从参宿四向东约 11°、稍偏北，找到伴着一小群星的亮星 **S Mon**——圣诞树星团的树基。用星图软件搜 **NGC 2264** 也能定位。
2. **找鼻尖。** 从 S Mon 向西南（PA 218°）扫约 **3.25°**，落到亮星 **13 Mon**（4.47 等）。它左上方约半度的暗星 **14 Mon**（6.44 等）是眼睛。
3. **补齐八星。** 从鼻尖向东略偏北，依次连到 **14 Mon 眼 → HIP 31996 背 → 16 Mon 臀 → 17 Mon 尾尖**；再用 HIP 31724 / 31787 补前腿，HIP 32094 补后脚尖。整只獾横跨约 3.6°。

<p align="center">
  <a href="badger_constellation/finder_card_print.png"><img src="badger_constellation/finder_card_print.png" width="900" alt="A5 寻星卡：左侧为飞獾八星图，右侧为三步说明"></a>
</p>

> 上图是 A5 寻星卡。左图黑圈 1 / 2 / 3 对应上面三步；虚线箭头从 S Mon 指向鼻尖 13 Mon。

星图北向上、东在左；观测时转动星图，让 13 Mon 与 17 Mon 的方向和眼前一致。

## 它在天上的哪里

<p align="center">
  <a href="badger_constellation/stellarium_preview_located.jpg"><img src="badger_constellation/stellarium_preview_located.jpg" width="900" alt="Stellarium 广角星空：猎户座、双子座与飞獾座的位置"></a>
</p>

上海 · 2026 年 12 月 13 日 01:14（北京时间，UTC+08:00）· Stellarium 25.3 · 视场 75°。猎户座在右下，双子座在上方，金圈内就是飞獾座。

## 只看飞獾

<p align="center">
  <a href="starplot-art/badger_only.png"><img src="starplot-art/badger_only.png" width="720" alt="starplot-art 渲染的飞獾座特写：八星连线与 5° 双筒视场"></a>
</p>

这是 `starplot-art` 渲染的单星座版本：只保留飞獾的八星连线、插画和 5° 双筒视场。想看它与猎户座、双子座同框的浅色广角版，见 [`starplot-art/badger_field.png`](starplot-art/badger_field.png)。

更多图与数据：[`badger_constellation/`](badger_constellation/)（5° 图、1° 獾窝、寻星卡、盲测版、JSON）· [`index.html`](index.html)（新手图文导览）· [`starplot-art/`](starplot-art/)（StarPlot 渲染套件）。

想研究背后的做法？跳到 [方法：从零找到下一个星座](#方法从零找到下一个星座) 和 [AI 提示词](#ai-提示词)；想换一只动物再做一遍，从 [新星座检查清单](#新星座检查清单) 开始。

这个仓库既是一只獾的完整样例，也是一套可复用的方法：换一只动物、换一片天区、换一个季节，照着同样的流程再做一遍。

---

## 30 秒开始

1. 打开 **`index.html`**：面向业余新手的图文导览，含先看天的 Stellarium 广角图、故事、星点、5°/1° 图、starplot-art 天区与寻星卡。
2. 看 **`badger_constellation/`**：飞獾的星表、连线、插画、5° 图、寻星卡、JSON。
3. 想看另一种星图风格：看 **`starplot-art/`**，用 StarPlot 的浅色星图背景渲染包含飞獾、猎户座和双子座的天区。
4. 想在天上真的找到它：看 **`stellarium/`**，把 `badger` 或 `badger_modern` 复制到 Stellarium 用户目录，F4 → Sky Culture 选中即可。
5. 想复现或改参数：看 **`scripts/`**，从 `composite_art_5deg.py` 开始。

---

## 目录

```text
badger_starparty/
├── index.html                     # 新手导览页
├── index.pdf                      # 导览页 PDF
├── README.md                      # 本文件：方法、算法、提示词、清单
├── scripts/                       # 可复现的 Python 脚本
│   ├── README.md                  # 脚本说明、数据、运行方式
│   ├── requirements.txt
│   ├── data/hyg_monoceros.csv     # 飞獾天区的 HYG 子集
│   ├── assets/badger.svg.png      # DBCLS 獾图源文件
│   ├── make_badger_art_norim.py   # 生成无白边插画
│   ├── v20_tps.py                 # 8 点 TPS 变形
│   ├── composite_art_5deg.py      # 三锚点仿射 + 5° 合成
│   ├── finder_card_print_art.py   # 白底 A5 寻星卡
│   └── ...
├── docs/badger_asterism_brief.md  # 最初的可行性简报：可整段喂给 AI 复核
├── archive/                       # 旧脚本、旧版 Stellarium 包、中间图（备查）
├── starplot-art/                  # StarPlot / starplot-art 数据包 + 天区图
│   ├── data/                      # 三件套：badger.json / badger-stars.json / badger.png
│   ├── catalog-entry.json         # 合并到 catalog.json 的一行
│   ├── render_badger_field.py     # 自动接入并渲染
│   ├── badger_field.png/.svg      # 浅色广角天区（含完整猎户/双子）
│   ├── badger_only.png/.svg       # 只含飞獾与 5° 视场的特写
│   └── README.md                  # 接入说明
├── badger_constellation/          # 飞獾“星座包”：数据 + 图 + 卡
│   ├── README.md                  # 飞獾的详细说明
│   ├── badger.json                # starplot-art 格式（连线 + 3 锚点）
│   ├── badger-stars.json          # 八星坐标/星等
│   ├── badger.png                 # 640×464 RGBA 插画（无实线轮廓）
│   ├── badger_cover.png           # README 首图：方形八星寻星图
│   ├── badger_5deg_art.png        # 5° 双筒图
│   ├── badger_1deg.png            # 1° 獾窝图
│   ├── finder_card_print.png/.pdf # 白底 A5 寻星卡
│   ├── finder_card_dark_art.png   # 深色寻星卡
│   ├── badger_skeleton_blind.png  # 盲测版（只有星和线）
│   ├── stellarium_preview.jpg     # 2026-12-13 01:14 广角截图
│   └── stellarium_preview_located.jpg # 带“飞獾座”标注的广角图
└── stellarium/                    # 可直接安装的 Stellarium 星空文化
    ├── badger/                    # 纯飞獾（只有这一只）
    └── badger_modern/             # 飞獾 + 87 个现代星座（无麒麟座）
```

---

## 飞獾的详细设定

这不是古文明留下的星座，而是我们在麒麟座的一片“空白天区”里，为一次冬季 Star Party 编出来的现代星象（asterism）。天文学上它不是 IAU 星座；但在故事的尺度上，它和猎户、大熊一样，都是人把星星连成动物的尝试。

### 八颗星

| 部位 | 星名 | HIP | RA (°) | Dec (°) | V | 角色 |
|---|---|---:|---:|---:|---:|---|
| 鼻尖 | 13 Mon | 31216 | 98.225940 | +7.332965 | 4.47 | 主锚点，肉眼 |
| 眼 | 14 Mon | 31385 | 98.692995 | +7.572482 | 6.44 | 主锚点，双筒 |
| 背 | — | 31996 | 100.289235 | +8.984724 | 6.53 | 次级骨架 |
| 臀 / 尾根 | 16 Mon | 32463 | 101.635065 | +8.587153 | 5.92 | 主锚点 |
| 尾尖 | 17 Mon | 32533 | 101.832630 | +8.037254 | 4.77 | 主锚点，肉眼 |
| 右前腿（上） | — | 31724 | 99.549375 | +7.148230 | 7.43 | 次级骨架 |
| 右前腿（下） | — | 31787 | 99.699690 | +6.901884 | 6.94 | 次级骨架 |
| 右后脚尖 | — | 32094 | 100.571415 | +7.397825 | 6.86 | 主锚点 |

**连线（HIP 折线）**

```text
31216 — 31385 — 31996 — 32463 — 32533     头 / 背 / 臀 / 尾
31216 — 31724 — 31787                       胸 / 右前腿
31385 — 31724                               肩线
32463 — 32094                               右后腿
```

**几何**

- 13–14 0.52°，13–16 3.60°，13–17 3.64°，16–17 0.58°；整只獾横跨约 **3.6°**。
- 5° 双筒视场：设计中心 06h40m00s / +08°48′；实际寻星建议 +08°18′，鼻尖离边缘更远。
- 1° 望远镜视场：S Mon（15 Mon，HIP 31978，4.66）+ NGC 2264 圣诞树星团。S Mon 是**树基（树干）**，树尖朝南，锥状星云在树尖；北向上看是一棵倒挂的圣诞树。
- 13/17 肉眼可见（4.47/4.77）；16 和四颗 HIP 星（6.5–7.4 等）建议用双筒；14（6.44）是眼睛，也是头部最暗的锚点。

---

## 方法：从零找到下一个星座

下面这套流程是**可复用**的。飞獾只是其中一个解。

### 0. 先定约束

在选星之前，先把问题写清楚：

- **季节/时间**：Star Party 在秋冬，目标必须在 20:00–23:00 中天附近。
- **视场**：小双筒 5–6°，天文望远镜 1° 左右。一个星象最好在 5° 内完整，1° 内有一个“彩蛋”深空天体。
- **宿主天区**：避开猎户、大熊、天蝎等过于著名的星座；选一片有足够亮星、但还没有强文化符号的天区。
- **动物**：轮廓要能用 8–12 个点讲清楚；姿态（低头、奔跑、蜷缩、展翅）决定了锚点分布。
- **星等**：至少 2–4 颗 ≤ 6.0 的主锚点，否则新手找不到；骨架星可以到 8.0。

### 1. 选天区

- 用星图/Stellarium 找“有亮星、但没有著名星座”的空隙。
- 检查季节高度：秋冬 20:00–23:00 是否在地平线以上 30°。
- 检查 Milky Way、亮星团、亮星云是否会给背景添乱，或者反过来成为“彩蛋”。
- 飞獾的选择：麒麟座，冬季银河较淡的一段，周围有猎户、大犬、小犬，但本身没有强视觉符号。

### 2. 选星

数据用 **HYG v4.1**（J2000）或 **Gaia DR3**。步骤：

1. 以天区中心 `(α0, δ0)` 建立切平面基：
   ```text
   E = (-sin α0, cos α0, 0)
   N = (-sin δ0 cos α0, -sin δ0 sin α0, cos δ0)
   x = v · E      y = v · N      （单位：度）
   ```
2. 选 `mag < 8.0`、角距离 < 3° 的星。
3. 先找 4 颗“主锚点”（鼻、眼、臀、尾），再补腿、背、胸。
4. 检查锚点是否共线；三锚点仿射要求非退化三角形。
5. 记录每颗星的 **HIP、RA、Dec、V、解剖部位**。

### 3. 定姿态

把动物拆成解剖点，而不是“随便连几颗星”：

- 头：鼻尖、眼、耳（可选）
- 躯干：背、胸、臀
- 尾：尾根、尾尖
- 腿：前腿上/下、后腿上/下/脚尖

飞獾用了 8 个点：鼻、眼、背、臀/尾根、尾尖、前腿×2、后脚尖。8 个点足够让轮廓可读，又不至于在 5° 里挤成一团。

### 4. 拟合：TPS + 三锚点仿射

这里有两套互补的方法。

#### 4.1 TPS 非刚性变形（让插画“贴合”星点）

 thin-plate spline 把源图的控制点 `p_i` 映射到目标点 `q_i`，同时让整幅图尽量平滑：

```text
U(r) = r² log r²
f(p) = a0 + a1 x + a2 y + Σ w_i U(|p - p_i|)
```

解一个 `(n+3)×(n+3)` 的线性系统，得到 `w_i, a0, a1, a2`；对每个输出像素反查源图坐标，再做双线性采样。

- 飞獾用了 8 个控制点（鼻、眼、尾、臀、后脚尖、前腿上/下、背）。
- TPS 适合“身体可以扭一扭”的插画；缺点是控制点多了会过拟合，边缘可能拉裂。
- 代码：`scripts/v20_tps.py`。

#### 4.2 三锚点仿射（让程序/Stellarium 能复现）

Stellarium 和 starplot-art 的插画格式只接受**恰好 3 个锚点**。三个锚点定义一个 3×3 仿射：

```text
[u, v, 1] · M = [x, y, z]      （像素 → 单位球方向）
```

- 选三个不共线的、容易在图上定位的星：飞獾用 13（鼻）、16（臀/尾根）、32094（后脚尖）。
- 解出 `M` 后，整幅图就能贴回天空；其余五个特征点会自动落位。
- 飞獾的验证：三锚点仿射对八颗星的最大误差 **0.0072°**（约 26″），远小于 5° 视场。
- 代码：`scripts/composite_art_5deg.py`。

**为什么两套都要？** TPS 用来做“好看的插画贴合”；三锚点仿射用来做“可移植的数据格式”（Stellarium、starplot-art、网页）。最终发布用三锚点，TPS 只作为设计阶段的工具。

### 5. 渲染

- **星图**：Pillow（本环境 matplotlib 会挂）。深色背景、星点大小按星等、圈注主锚点。
- **插画着色**：按 starplot-art 的 `brightness → alpha`：
  ```text
  α = max(R,G,B) × src_alpha × opacity
  RGB_out = α × tint + (1-α) × background
  ```
  插画垫在最底层，星点、连线、标签画在上面；这样恒星永远不会被插画盖住。
- **寻星卡**：A5 横版，左侧 5° 星图 + 八星骨架，右侧 3 步说明 + 猎户座定位小图。
- **Stellarium**：1024×1024、灰度 L、纯黑背景、2 的幂；`index.json` 的 `image.size` 和三个 `anchors` 必须匹配。

### 6. 验证

- **几何**：三锚点仿射对全部特征点的误差 < 0.01°。
- **盲测**：把标签去掉，只留星和线，让 3–5 个人看“像什么动物”。
- **打印**：A5 黑白打印，检查虚线腿、浅灰水印、标签是否可读。
- **Stellarium**：日志出现 `Loaded N / N constellation records successfully`；Monoceros 不显示（混合文化里）。
- **可访问性**：新手能否在 5° 双筒里先找到 13/17，再找到 14/16。

---

## AI 提示词

这一节是给“下一个星座”用的。可以直接复制、改方括号。

### 原始提示词（飞獾的起点）

```text
我们计划做一个探索，在 1–5 度视角 FOV 内，找到一些亮星和深空天体，
用它们的位置去想象一种对应的动物，就像大熊座、猎户座、天琴座等星座一样，
通过一个关键亮星勾勒出一个形状。

我们的 Star Party 是在秋冬天，因为主要从秋冬星座选择。
可以是望远镜星，因为我们希望通过望远镜观看天空时找到这个目标，
然后，wow，这就是我们活动的主题星象（asterisms）。
1 度值得保留，大部分情况下天文望远镜的视场在 1 度左右，小双筒在 3–6 度。
动物，希望是一只獾，英文是 Badger。

请避开猎户座这些太出名的星座。先给我一个 5° 和 1° 的方案。
```

### 可复用的设计提示词（复制即用）

```text
你是一位天文星图设计师 + 科普作者。请为 [秋冬] 的 [地区] Star Party
设计一个 1–5° 视场的 [动物] 星象（asterism）。

硬约束：
1. 宿主天区：[星座名/赤经范围]，避开猎户、大熊、天蝎等过于著名的星座。
2. 星等：至少 2 颗主锚点 ≤ 6.0；骨架星 ≤ 8.0；给出每颗星的 V。
3. 视场：5° 双筒能装下整体；1° 望远镜里有一个深空天体或特色星（如有）。
4. 动物姿态：[低头拱土/奔跑/蜷缩/展翅]，给出 8–12 个解剖点
   （鼻、眼、背、臀、尾根、尾尖、前腿、后腿、脚尖……）。
5. 坐标：J2000；优先 HYG v4.1 / Gaia DR3；输出 HIP、RA、Dec、V。
6. 不要编造 HIP 或坐标；不确定的标注“需查证”。

输出格式：
A. 解剖点表：部位 | 星名 | HIP | RA | Dec | V | 主/次锚点
B. 连线：HIP 折线数组
C. 5° 视场说明：中心 RA/Dec、整体跨度、寻星步骤
D. 1° 视场说明：目标、星团/星云、目镜下的样子
E. 3 步寻星卡文案（先找什么、再怎么扫、最后怎么确认）
F. 风险：星等、光害、季节高度、与已知星座/已发表 asterism 的冲突
G. 备选 2 个天区（如果主方案不够好）
```

### 插画提示词

```text
画一只 [动物] 的侧面剪影，姿态 [低头拱土/奔跑/蜷缩]，朝向 [右/左]，
灰度或单色，无实线轮廓，透明背景；
保留鼻尖、眼、背、臀/尾根、尾尖、前腿、后腿/脚尖的清晰特征；
不要文字、不要边框、不要地面；留出少量透明边距。
```

### 审稿/验证提示词

```text
请以天文审稿人的身份检查下面的星象方案：
[粘贴解剖点表 + 连线 + 5°/1° 说明]

重点检查：
1. HIP/RA/Dec 是否一致，星等是否支持“双筒可见”。
2. 5° 视场是否真的装得下；三锚点是否共线。
3. 季节/时间/地点是否可见（给出高度角）。
4. 是否与 IAU 星座、已发表 asterism、文化敏感符号冲突。
5. 盲测：去掉标签后，形状是否还能被认成目标动物。
给出 0–5 分、必须修改项、可选优化项。
```

---

## 新星座检查清单

- [ ] 4 颗以上主锚点，至少 2 颗肉眼/双筒容易看到。
- [ ] 整体在 5° 内；1° 内有一个可看的深空天体或特色星。
- [ ] 动物轮廓在盲测中能被认出来。
- [ ] 三锚点不共线；仿射误差 < 0.01°。
- [ ] 坐标/HIP 用 HYG/Gaia 核对过。
- [ ] 避开著名星座；不盗用现有文化符号。
- [ ] 5° 图、1° 图、寻星卡、盲测版都生成了。
- [ ] Stellarium 能加载（日志 N/N）；插画是纯黑背景、2 的幂。
- [ ] A5 黑白打印可读。
- [ ] 署名/许可写清楚（星表、插画、文字）。

---

## 文件与工具

### 飞獾数据

- `badger_constellation/badger.json`：starplot-art 格式，`lines` + `image.anchors`（恰好 3 个）。
- `badger_constellation/badger-stars.json`：八星的 HIP/RA/Dec/V。
- `badger_constellation/README.md`：飞獾的完整说明（组成、几何、伪历史、Stellarium 对接）。

### Stellarium

- `stellarium/badger/`：纯飞獾文化，只有 `CON badger Bad`。
- `stellarium/badger_modern/`：飞獾 + 87 个现代星座（去掉麒麟座），共 88 个星座。
- `badger_constellation/stellarium_preview.jpg`：上海、2026-12-13 01:14（UTC+08:00）、视场 75° 的广角截图，完整猎户座与双子座同框。
- 安装：把文件夹复制到 `~/Library/Application Support/Stellarium/skycultures/`，重启，F4 → Sky Culture。

### starplot-art

- `starplot-art/data/`：三个专用文件——`badger.json`（连线 + 3 锚点）、`badger-stars.json`（八星 J2000）、`badger.png`（640×464 RGBA 插画）。
- `starplot-art/catalog-entry.json`：把 `"Bad": "badger"` 合并进 starplot-art 的 `catalog.json`。
- `starplot-art/badger_field.png`：3376×2304 的浅色广角天区，含完整猎户座、双子座与飞獾；同版 SVG 见 `badger_field.svg`。
- `starplot-art/badger_only.png`：2532×2294 的单星座特写，只保留飞獾、金色八星连线与 5° 双筒视场；同版 SVG 见 `badger_only.svg`。
- `starplot-art/render_badger_field.py`：自动复制三件套、临时写入 catalog、渲染后恢复；参数为 Miller 投影、RA 54°–117°、Dec −15.2°–+26°、3200 px。
- 依赖：`pip install -r starplot-art/requirements.txt`。
- 复现：
  ```bash
  DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib \
    python3 starplot-art/render_badger_field.py
  ```
- 完整说明见 `starplot-art/README.md`。

### 脚本

- `scripts/README.md`：每个脚本的输入/输出、数据、运行方式。
- 先跑 `python3 scripts/composite_art_5deg.py`，再跑寻星卡脚本。

---

## 数据与许可

- **星表**：HYG Database v4.1（CC BY-SA 4.0）与 Gaia DR3（ESA）。坐标为 J2000。
- **飞獾插画**：改编自 DBCLS「202309 Japanese badger.svg」（CC BY 4.0）；镜像、灰度化、TPS/三锚点变形、无实线轮廓处理由 Night Whisper Star Party 完成。
- **现代星座数据/插画**：Stellarium Modern sky culture（CC BY-SA 4.0）。
- **文本、连线、寻星卡、代码**：Night Whisper Star Party，建议 CC BY 4.0。
- 对外建议写 **“a newly proposed binocular asterism”**，不要写“全球首次发现”。

---

## 致谢

- 星表：HYG / Gaia DR3。
- 插画源：DBCLS。
- Stellarium 的 sky culture 格式与 Modern 文化。
- 所有在盲测里说“这像一只獾”的人。

*它叫飞獾。下一个，叫什么？*
