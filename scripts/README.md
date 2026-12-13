# scripts — 飞獾生成脚本

这些脚本是“飞獾”从选星、拟合、渲染到寻星卡的完整原型。代码保持研究脚本的直白风格，方便改参数去试下一个动物/天区。

## 环境

```bash
cd /Users/stellartalk/Documents/ChatGPT/badger_starparty
python3 -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements.txt
```

## 数据

- `scripts/data/hyg_monoceros.csv`：HYG v4.1 的子集，取 (RA 100°, Dec +8.8°) 周围 12°、V < 9.5 的 1204 颗星，够跑飞獾的 5°/1° 图。
- 想搜新天区：用完整 HYG，或按新中心重新裁一个子集，然后设置环境变量：
  ```bash
  export HYG_CSV=/path/to/hyg.csv
  ```
- `scripts/assets/badger.svg.png`：DBCLS 獾图源文件（CC BY 4.0），脚本会做镜像、TPS 变形和灰度化。

## 运行

在**项目根目录**运行（脚本用相对路径找 `badger_constellation/`，输出写到根目录或 `output/`）：

```bash
python3 scripts/composite_art_5deg.py
python3 scripts/finder_card_print_art.py
python3 scripts/finder_card_skeleton_art.py
```

## 脚本清单

| 脚本 | 作用 | 主要输入 | 主要输出 |
|---|---|---|---|
| `make_badger_art_norim.py` | 从 DBCLS 源图生成无白边的 640×464 RGBA 插画 | `assets/badger.svg.png` | `badger_constellation/badger.png`、`badger_art_preview.png` |
| `v20_tps.py` | 8 控制点 TPS 非刚性变形，生成 v6 5° 图 | HYG、`assets/badger.svg.png` | `output/badger_5deg_v20.png` |
| `composite_art_5deg.py` | 三锚点仿射 + starplot-art 亮度→透明度着色，合成 5° 图 | HYG、`badger_constellation/badger.png`、`badger.json`、`badger-stars.json` | `badger_constellation/badger_5deg_art.png`、`_strong.png`、`_warm.png`、`compare_v6_art.png` |
| `finder_card_print_art.py` | 白底 A5 横版寻星卡（22% 浅灰水印） | HYG、`badger_constellation/badger.png` | `badger_constellation/finder_card_print.png` / `.pdf`；另存 `output/finder_card_print_art.*` |
| `finder_card_skeleton_art.py` | 深色 3 步寻星卡（42% 插画） | HYG、`badger_constellation/badger.png` | `badger_constellation/finder_card_dark_art.png`；另存 `output/finder_card_art.png` |
| `skeleton_final2.py` | 纯连线骨架图（标注版/盲测版） | HYG | `output/badger_skeleton*.png` |
| `finder_card_final.py` | 早期 3 步寻星卡（纯连线） | HYG | `output/finder_card*.png` |
| `finder_card_print.py` | 早期白底 A5（纯连线） | HYG | `output/finder_card_print.png` / `.pdf` |
| `finder_card_skeleton2.py` | 早期深色寻星卡（纯连线） | HYG | `output/finder_card_skeleton2.png` |
| `final1_v5.py` | 早期 v5 幽灵轮廓图 | HYG、`assets/badger.svg.png` | `output/badger_5deg_v5.png` |

## 改成下一个星座

1. 改 `composite_art_5deg.py` 里的 `r0,d0`（视场中心）和 `A13...` 等锚点坐标（单位：度，东为 x、北为 y）。
2. 改 `badger.json` 的 `lines`（HIP 折线）和 `image`（3 个锚点 + HIP）。
3. 重新裁 HYG 子集，或 `export HYG_CSV=...`。
4. 跑 `composite_art_5deg.py`，看 5° 图；再跑寻星卡脚本。
5. 用 `v20_tps.py` 的 TPS 思路做“身体贴合”，或者用 `composite_art_5deg.py` 的三锚点仿射做“刚性贴合”。

## 目录约定

- 脚本从项目根目录运行；包内成品写到 `badger_constellation/`，中间结果写到 `output/`，不再向根目录写文件。
- 根目录 `archive/root_scripts/` 保留了打补丁前的原始脚本，仅作对照，不参与流程。

## 注意

- 这些是原型脚本，不是库；很多参数（星等上限、视场、标签位置）是直接写在代码里的。
- 5° 图的投影是切平面近似（`xe = v·E`, `yn = v·N` 的角度），在 5° 内误差可忽略。
- 三锚点仿射要求三个锚点不共线；Stellarium 同样只接受恰好 3 个锚点。
- 插画源文件来自 DBCLS（CC BY 4.0）；发布时保留署名。
