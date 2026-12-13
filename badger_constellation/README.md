# 飞獾 · Badger
**A proposed binocular asterism in Monoceros / 麒麟座里的八星獾**

> 每年冬天，当猎户升起，一只小獾便会从银河深处飞来。
>
> 它越过麒麟的背脊，在一棵由星星组成的圣诞树下，寻找自己的家。
>
> 如果你有一副双筒望远镜，或许就能找到它。
>
> 它叫飞獾。

*Every winter, when Orion rises, a small badger flies out of the deep Milky Way. It crosses the back of the Unicorn and, beneath a Christmas tree made of stars, looks for its home. If you have a pair of binoculars, you may find it. Its name is the Flying Badger.*

---

## 1. 它由哪些星组成

八颗星，一只低头拱土的小獾。位置均为 J2000，RA/Dec 用十进制度，方便直接写入 JSON。

| 部位 | 星名 | HIP | HD | RA (°) | Dec (°) | V |
|---|---|---|---:|---:|---:|---:|
| 鼻尖 | 13 Mon | 31216 | HD 46300 | 98.225940 | +7.332965 | 4.47 |
| 眼 | 14 Mon | 31385 | HD 46642 | 98.692995 | +7.572482 | 6.44 |
| 背 | — | 31996 | HD 47888 | 100.289235 | +8.984724 | 6.53 |
| 臀 / 尾根 | 16 Mon | 32463 | HD 48977 | 101.635065 | +8.587153 | 5.92 |
| 尾尖 | 17 Mon | 32533 | HD 49161 | 101.832630 | +8.037254 | 4.77 |
| 右前腿（上） | — | 31724 | HD 47292 | 99.549375 | +7.148230 | 7.43 |
| 右前腿（下） | — | 31787 | HD 47417 | 99.699690 | +6.901884 | 6.94 |
| 右后脚尖 | — | 32094 | HD 48144 | 100.571415 | +7.397825 | 6.86 |

**连法（HIP 编号）**

```text
31216 — 31385 — 31996 — 32463 — 32533     头 / 背 / 臀 / 尾
31216 — 31724 — 31787                       胸 / 右前腿
31385 — 31724                               肩线
32463 — 32094                               右后腿
```

**几何**

- 13–14 0.52°，13–16 3.60°，13–17 3.64°，16–17 0.58°；整只獾横跨约 3.6°。
- 5° 双筒视场：设计中心 06h40m00s / +08°48′；实际寻星建议 +08°18′，鼻尖离边缘更远。
- 1° 獾窝：S Mon（15 Mon，HIP 31978，4.66）+ NGC 2264 圣诞树星团。S Mon 是**树基（树干）**，树尖朝南，锥状星云在树尖；北向上看是一棵倒挂的圣诞树。
- 13/17 肉眼可见（4.47/4.77）；16 和四颗 HIP 星（6.5–7.4 等）建议用双筒；14（6.44）是眼睛，也是头部最暗的锚点。

---

## 2. 伪历史

> 每年冬天，当猎户升起，一只小獾便会从银河深处飞来。
>
> 它越过麒麟的背脊，在一棵由星星组成的圣诞树下，寻找自己的家。
>
> 如果你有一副双筒望远镜，或许就能找到它。
>
> 它叫飞獾。

这不是任何一个古文明留下的星座。它是我们在麒麟座的一片空白天区里，用八颗真实存在的星，为一次冬季 Star Party 编出来的“飞獾”。天文学上，它是一个 **asterism（星象）**，不是 IAU 星座；但在故事的尺度上，它和猎户、大熊一样，都是人把星星连成动物的尝试。

---

## 3. 怎么找

1. **先找树**：S Mon（4.66），圣诞树星团的树基。它在参宿四以东约 11°、南河三西北约 15°。
2. **向西南 3.25°**（PA 218°）：从 S Mon 扫到 13 Mon（4.47），视场里最亮的星之一，这是獾的鼻尖。
3. **沿骨架向东 3.6°**：14（眼）→ HIP 31996（背）→ 16（臀）→ 17（尾尖）；前腿 HIP 31724/31787，后脚尖 HIP 32094。

冬季 1–2 月 20:00–23:00，麒麟座在中天附近；中国大部分地区高度约 55–70°。先用双筒看整只獾，再把望远镜指向 S Mon，进入 1° 的“獾窝”。

---

## 4. 文件

| 文件 | 说明 |
|---|---|
| `badger.png` | 獾的星座插画，640×464，RGBA，透明背景，灰度，无实线轮廓；三个锚点见下 |
| `badger.json` | starplot-art 格式的星象元数据：`id`、`lines`、`image`、`common_name` |
| `badger-stars.json` | 八颗星的 HIP、RA、Dec、V、epoch |
| `finder_card_print.pdf` | 白底 A5 横版寻星卡，新插画浅灰水印版（22% 不透明度，星点/连线在插画之上），可直接打印（210×148 mm） |
| `finder_card_print.png` | 同上，PNG 版 |
| `finder_card_dark_art.png` | 深色寻星卡，新插画 42% 不透明度 |
| `badger_5deg_v6.png` | 5° 设计图（TPS 贴合的插画幽灵版） |
| `badger_5deg_art.png` | **新插画合成到 5° 图**：三锚点仿射 + starplot-art 亮度→透明度着色（自然灰，opacity 0.55） |
| `badger_5deg_art_strong.png` | 旧合成，opacity 0.92，留作对比 |
| `badger_5deg_art_warm.png` | 同上，暖色版（`#e4bd7b`，opacity 0.55） |
| `compare_v6_art.png` | v6 / 55% / 92% 三版并排对比 |
| `badger_art_preview.png` | 新插画在深色星空上的预览 |
| `badger_1deg.png` | 1° 望远镜视场图：S Mon + NGC 2264 圣诞树星团/锥状星云，标题「NGC 2264 圣诞树下的獾窝」 |
| `badger_skeleton_blind.png` | 盲测版：只保留八颗星与四段连线，无标签，用来先看轮廓再揭晓 |
| `badger_cover.png` | 方形八星寻星图（1496×1492），README 首图；带 1 / 2 / 3 三步黑圈 |
| `stellarium_preview.jpg` | Stellarium 25.3 广角截图：上海，2026-12-13 01:14（UTC+08:00），视场 75°，完整猎户座与双子座，中央为飞獾（裁自 3420×1980 全屏） |
| `stellarium_preview_located.jpg` | 同上，加金色圆圈与「飞獾座」标注，便于第一眼定位 |

**插画锚点（`badger.json` 里的三个 `pos`，单位：像素）**

| HIP | 部位 | pos |
|---|---|---:|
| 31216 | 鼻尖 | [575.9, 342.6] |
| 32463 | 臀 / 尾根 | [84.8, 160.8] |
| 32094 | 右后脚尖 | [237.5, 333.8] |

插画本身已经按“东左、北向上”的星空坐标布局，所以这三个锚点定义的仿射变换会把整幅画放回天空；其余五个特征点会自动落在对应星上（验证误差 < 0.01°）。

---

## 5. 与 starplot-art 的对接

两个 JSON 文件遵循 [starplot-art](https://github.com/hongming/starplot-art) 的数据格式：

- `badger.json` 对应 `data/<name>.json`：`id`、`lines`（HIP 序列）、`image.file`、`image.size`、`image.anchors`、`common_name`、`iau`。
- `badger-stars.json` 对应 `data/<name>-stars.json`：`stars` 数组，每项含 `hip`、`ra`（度）、`dec`（度）、`magnitude`、`epoch_year`。
- 加载器要求**恰好 3 个锚点**（它解一个 3×3 仿射）；多一个会报错。

若要直接接入：

1. 把 `badger.png`、`badger.json`、`badger-stars.json` 复制到 `starplot-art/src/starplot_art/data/`。
2. 在同目录 `catalog.json` 里加一行 `"Bad": "badger"`。
3. 绘图时用 `ArtConfig(constellations=("Bad",), color="#7a4a1e", opacity=0.86)`。

`badger.json` 已包含 `source_repository`、`source_path` 和 `credit` 字段；starplot-art 会把这些信息写进 SVG/PNG 的署名元数据。

本目录的 `badger_5deg_art.png` 就是按这套着色器做的预览：把 `badger.png` 经三个锚点的仿射映射回天空，按 `brightness → alpha` 转换后以 0.55 的不透明度叠在 5° 星图上；`badger_5deg_art_strong.png` 保留 0.92 的旧合成作对比；`badger_5deg_art_warm.png` 是 `color="#e4bd7b", opacity=0.55` 的暖色版。星点、圈注和标签都画在插画之上，所以八颗锚点星仍然清晰可读。

两张寻星卡也换成了新插画：浅色 A5 卡用 22% 的浅灰水印（画在网格、星点、连线之下），深色卡用 42% 的 starplot-art 着色；两张卡的星点和连线都在插画之上，不会被遮挡。

本项目的 [`../starplot-art/`](../starplot-art/) 已经把这套接入做成可直接使用的数据包：`data/` 下正好三个专用文件（`badger.json`、`badger-stars.json`、`badger.png`），`catalog-entry.json` 是 catalog 的一行，`render_badger_field.py` 会自动完成临时接入和渲染，输出两张图：`badger_field.png` / `.svg`（广角，保留完整猎户座与双子座）和 `badger_only.png` / `.svg`（只含飞獾、八星连线与 5° 视场）。详见 `starplot-art/README.md`。

---

## 6. 来源与许可

- **插画**：改编自 DBCLS「202309 Japanese badger.svg」（CC BY 4.0）。本目录的 `badger.png` 做了镜像、灰度化、按八星骨架的 TPS 变形和透明背景处理；原图版权归 DBCLS，使用时请保留署名与许可链接。
- **星表**：HYG Database v4.1（CC BY-SA 4.0）与 Gaia DR3（ESA；使用条款见 Gaia 档案）。坐标为 J2000。
- **格式参考**：starplot-art / Stellarium Modern 星座插画数据格式；本项目不是 StarPlot 或 Stellarium 官方项目。
- **提案**：Night Whisper Star Party。对外建议写 **“a newly proposed binocular asterism”**，不要写“全球首次发现”。
- **文本**：本文与伪历史由 Night Whisper Star Party 撰写，建议以 CC BY 4.0 分享。

---

*它叫飞獾。*
