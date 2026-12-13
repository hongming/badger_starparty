# 飞獾 × starplot-art

这套文件把飞獾接进 [starplot-art](https://github.com/hongming/starplot-art)（StarPlot 的星座插画扩展），并生成两张浅色星图：一张包含飞獾、完整猎户座和双子座的广角天区，一张只保留飞獾与 5° 双筒视场的特写。

## 目录

```text
starplot-art/
├── data/
│   ├── badger.json          # 1. 连线 + 插画 3 锚点
│   ├── badger-stars.json    # 2. 八颗 HIP 星，J2000
│   └── badger.png           # 3. 640×464 RGBA 插画
├── catalog-entry.json       # 合并进 catalog.json 的一行：{"Bad": "badger"}
├── render_badger_field.py   # 自动接入并渲染天区图
├── badger_field.png         # 广角 PNG（3376×2304）
├── badger_field.svg         # 广角 SVG
├── badger_only.png          # 只含飞獾的 PNG（2532×2294）
├── badger_only.svg          # 只含飞獾的 SVG
├── requirements.txt         # starplot + cairosvg
└── README.md
```

`data/` 里正好是 starplot-art 每个星座使用的**三件套**：星座 JSON、星表 JSON、插画 PNG。`catalog-entry.json` 是共享 catalog 的一行，不计入这三件套。

## 接入 starplot-art

依赖：`pip install -r starplot-art/requirements.txt`（StarPlot 0.22+ 与 CairoSVG）。假设 starplot-art 检出目录为 `~/Documents/GitHub/starplot-art`：

1. 把 `data/` 里的三个文件复制到 `starplot-art/src/starplot_art/data/`。
2. 在 `starplot-art/src/starplot_art/data/catalog.json` 里加一行：
   ```json
   "Bad": "badger"
   ```
   可直接合并 `catalog-entry.json`。
3. 确认 `badger.json` 的 `image.file` 指向 `badger.png`，且插画尺寸为 `[640, 464]`。

starplot-art 的加载器要求**恰好 3 个锚点**；飞獾使用鼻尖 13 Mon、臀 16 Mon、右后脚尖 HIP 32094。接入后即可用：

```python
from constellation_art import MapPlot, ArtConfig

art = ArtConfig(constellations=("Bad",), color="#7a4a1e", opacity=0.86)
```

## 一键渲染

脚本会临时复制三件套、把 `"Bad"` 加进 catalog、渲染、再恢复 catalog；加 `--keep-data` 会保留三个文件和 catalog 里的 `Bad` 行。

```bash
cd /Users/stellartalk/Documents/ChatGPT/badger_starparty

# macOS + Homebrew cairo 需要把 libcairo 加进 dyld 搜索路径
DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib \
  python3 starplot-art/render_badger_field.py \
  --starplot-art ~/Documents/GitHub/starplot-art \
  --out starplot-art/badger_field.png
```

输出：

- `starplot-art/badger_field.png`：广角天区，3376×2304，StarPlot 原生 Cairo 渲染。
- `starplot-art/badger_field.svg`：同版矢量图；没有 cairo 时仍会生成。
- `starplot-art/badger_only.png`：只含飞獾、八星连线与 5° 视场的特写，2532×2294。
- `starplot-art/badger_only.svg`：同版矢量图。

广角图的飞獾连线不是 starplot-art 自动画的：StarPlot 不认识自定义的 `Bad`，所以脚本从 `badger.json` 的 `lines` 读取 HIP 折线，用 `MapPlot.line()` 画出金色连线，再用 `MapPlot.marker()` 标出八颗星。单星座图同理，并额外画了一个 5° 小圆。可用 `--out-solo` 改第二张图的输出路径。

如果 PNG 导出报 `no library called "cairo-2"`，安装 cairo（`brew install cairo`）或只保留 SVG；也可以直接用浏览器打开 SVG 截图。首次运行 StarPlot 会把星表/历表下载到 `starplot-art/.cache/`（约 100 MB），可随时删除。

## 天区参数

| 参数 | 广角 `badger_field` | 单星座 `badger_only` |
|---|---|---|
| 投影 | Miller | Miller |
| 视场 | RA 54°–117°，Dec −15.2°–+26° | RA 96.2°–103.8°，Dec +4.6°–+11.4° |
| 分辨率 | 3200（输出 3376×2304） | 2400（输出 2532×2294） |
| 背景 | StarPlot `BLUE_MEDIUM + MAP` | 同上 |
| 插画 | `Bad`，`#7a4a1e`，opacity 0.86 | 同上，opacity 0.90 |
| 飞獾连线 | 金色八星折线 + 星点标记 | 同上 |
| 其他星座 | 现代连线/边界/标签（无麒麟座） | 不画 |
| 5° 圆 | 无 | 有，青色虚线 |
| 标注 | `BADGER`，RA 100.4° / Dec +11.0° | `BADGER`，RA 100.4° / Dec +10.75° |
| 用途 | 星空定位 | 只认识飞獾 |

广角图刻意保留完整的猎户座与双子座，方便在 StarPlot 的浅色底图上同时看到“飞獾—麒麟—猎户/双子”的相对位置。第二张只保留飞獾，使用同一套连线、插画和 5° 圆，适合做单星座卡片或海报。

它和 Stellarium 截图是两种不同的呈现：这里是星图/印刷风格，Stellarium 是实时星空。

## 文件格式

`badger.json` 与 starplot-art 的星座 JSON 同构：

```json
{
  "id": "CON modern Bad",
  "lines": [[31216, 31385, 31996, 32463, 32533], "..."],
  "image": {
    "file": "badger.png",
    "size": [640, 464],
    "anchors": [
      {"pos": [575.9, 342.6], "hip": 31216},
      {"pos": [84.8, 160.8], "hip": 32463},
      {"pos": [237.5, 333.8], "hip": 32094}
    ]
  },
  "common_name": {"english": "Badger", "native": "飞獾"},
  "iau": "Bad"
}
```

`badger-stars.json` 是八颗星的 `hip`、`ra`、`dec`、`magnitude`、`epoch_year`；坐标为 J2000 度。

## 来源与许可

- 星表：HYG v4.1 / Gaia DR3，J2000；见主项目 `README.md`。
- 插画：改编自 DBCLS「202309 Japanese badger.svg」（CC BY 4.0），灰度、TPS 变形与透明背景处理由 Night Whisper Star Party 完成。
- starplot-art / StarPlot：代码 MIT；Stellarium 插画 Free Art License，文字/数据 CC BY-SA 4.0。详见 starplot-art 的 `THIRD_PARTY_NOTICES.md`。
- 飞獾的连线、坐标、文本文案：Night Whisper Star Party，建议 CC BY 4.0。

主项目说明见 [`../README.md`](../README.md)，飞獾数据与寻星卡见 [`../badger_constellation/`](../badger_constellation/)。
