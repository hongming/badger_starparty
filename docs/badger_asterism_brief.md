# 獾形望远镜星象 · 可行性核验简报
**The Badger Beneath the Christmas Tree — a 5° binocular / 1° telescopic asterism in Monoceros**

> 用途：把本文件整段粘贴给另一个 AI 工具，让它核验“这个星象是否真实可观测、是否可辨认、是否新颖”。
> 编号提醒：**嘴/鼻尖是 13 Mon**；15 Mon（S Mon）在獾背上方约 2°，是圣诞树星团的**树基（树干）**，树尖朝南、锥状星云在树尖。

---

## 1. 一句话概念

在冬季麒麟座（Monoceros），4 颗肉眼/双筒可见的星——13、14、16、17 Mon——构成一只**低头嗅地/拱土**的獾：13 是鼻尖，14 是眼/颊，16 是上臀，17 是尾根。獾背上方约 2° 是 15 Mon 与 NGC 2264（圣诞树星团 + 锥状星云），作为 1° 望远镜视场里的“圣诞树 / 獾窝”。5° 双筒视场看整只獾，1° 望远镜视场看它的窝。

**Title:** The Badger Beneath the Christmas Tree
**Host constellation:** Monoceros（麒麟座，冬季，猎户座以东）
**Animal:** badger / 獾（Meles meles）
**Pose:** nose-down sniffing/rooting（低头嗅地，非站立、非仰卧）

---

## 2. 核心关键词（中 / 英）

### 星象与观测
- 望远镜星象 / telescopic asterism
- 双筒星象 / binocular asterism
- 星象 / star pattern, star asterism
- 真实视场 / true field of view (TFOV), 1° / 5°
- 极限星等 / limiting magnitude
- 光害等级 / Bortle scale
- 星空派对 / star party, star hop, finder chart
- 冬季星空 / winter sky, winter constellations

### 目标与天体
- 麒麟座 / Monoceros
- 圣诞树星团 / NGC 2264 / Christmas Tree Cluster
- 锥状星云 / Cone Nebula
- 疏散星团 / open cluster
- 獾 / badger, European badger, Meles meles
- 低头嗅地 / nose-down, rooting, sniffing the ground

### 认知与人文
- 空想性错视 / pareidolia
- 星座发明 / constellation invention, constellation creation
- 文化天文学 / cultural astronomy, ethnoastronomy
- 暗星座 / dark constellation
- 图形辨认 / pattern recognition, shape recognition
- 盲测 / blind recognition test

### 先例与工具（查新用）
- RASC World Asterisms Project
- Chiravalle, *Pattern Asterisms*
- Stellarium asterism JSON（AST ID，支持 DSO:M7 顶点）
- tetra3 / tetra3rs（ESA, Apache-2.0；4-star pattern, edge-ratio hash）
- ASTAP G05（Gaia DR3, 1–10° FOV）
- plate solving / 板解算
- HYG database / Gaia DR3 / OpenNGC / SIMBAD

### 中文检索词
獾 星象；麒麟座 星象；圣诞树星团 双筒；望远镜星象；双筒星象；星座 想象；空想性错视 星座；冬季 星空派对 目标；NGC 2264 目视。

---

## 3. 锚点数据（J2000，HYG v4.1）

| 星 | HIP | RA | Dec | Vmag | SpType | 角色 |
|---|---|---|---|---|---|---|
| 13 Mon | 31216 | 06h32m54.2s | +07°19′58.7″ | 4.47 | A0Ib | 鼻尖 |
| 14 Mon | 31385 | 06h34m46.3s | +07°34′20.9″ | 6.44 | A0Vs | 眼/颊 |
| 15 Mon (S Mon) | 31978 | 06h40m58.7s | +09°53′44.7″ | 4.66 | O7 | 树基 / 窝（非身体） |
| 16 Mon | 32463 | 06h46m32.4s | +08°35′13.8″ | 5.92 | B2.5V | 上臀 |
| 17 Mon | 32533 | 06h47m19.8s | +08°02′14.1″ | 4.77 | K4III | 尾根 |

**视场中心：** 设计图 RA 100.00° = 06h40m00s，Dec +08.80° = +08°48′，5.0° 圆视场（绘图用 5.2° 留边）。**实际寻星建议中心：+08°18′**，13 Mon 距边缘由 0.21° 增至 0.49°，手持双筒更稳。寻星卡已出：`finder_card.png`（八星骨架版，3 步：S Mon → 13 Mon → 沿骨架到 17 Mon）；旧四星版保留为 `finder_card_4star.png`；白底 A5 打印版为 `finder_card_print.pdf`（210×148 mm）与 `finder_card_print.png`。

**v6 图形贴合（2026-12-13）：** 用薄板样条（TPS）把獾的插画轮廓钉到 8 个点：13 鼻尖、14 眼、16 臀/尾根、17 尾尖、HIP 31724/31787 右前腿、HIP 32094 右后脚尖、HIP 31996 背。文件 `badger_5deg_v6.png`；对比图 `compare_v5_v6.png`。纯连线版：`badger_skeleton.png`（带标注）与 `badger_skeleton_blind.png`（无标注，盲测用）。新增四颗星 V=6.53–7.43，双筒可见但比四颗主锚点暗，现场仍以 13/14/16/17 为主。
**方向：** 北向上，东在左。

**角距与位置角（PA，北→东）：**

| 关系 | 角距 | PA | 含义 |
|---|---|---|---|
| 13 → 14 | 0.521° | 62.6° | 眼在鼻的东北（后上方） |
| 13 → 16 | 3.602° | 69.4° | 身体主轴 |
| 13 → 17 | 3.643° | 78.6° | 鼻到尾 |
| 16 → 17 | 0.584° | 160.4° | 尾从臀向南南东垂下 |
| 13 → 15 | 3.248° | 37.8° | 树在鼻的东北 |
| 16 → 15 | 1.896° | 313.7° | 树在臀的西北 |

**包围盒：** RA 跨度 3.61°，Dec 跨度 2.56°。整只獾（13→17）长 3.64°，**放得进 5°，放不进 1°**。

---

## 4. 为什么这个姿势成立（几何自洽性）

- 13 与 14 只差 0.52°，且 14 在 13 的**北 0.24°、东 0.46°**——这是“眼在鼻后上方”的关系，不是“前爪在鼻下”。所以獾必须是**低头**姿态，鼻尖贴地，眼在鼻后上方。
- 16 比 13 高 1.25°、远 3.60°，形成抬起的臀部；17 比 16 低 0.55°、只东移 0.19°，正好是**从臀部下垂的尾巴**。
- 15 Mon 在 13 的东北 3.25°，远高于背线，不参与身体，承担“树/窝”的叙事，避免把 4.7 等星硬塞进身体。
- 因此四颗身体星的角色分工是几何上最自然的解：13 鼻、14 眼、16 臀、17 尾；不需要“肚皮朝上”。但这只约束了鼻/眼/臀/尾，**不证明物种就是獾**——14 距 13–16 主轴仅 0.06°（3.7′），四星整体是一个狭长楔形，缺少腹部、腿、耳。识别度必须盲测。

---

## 5. 观测可行性

**季节与高度**
- 赤经 6h40m：约在 12 月底午夜上中天；1 月 22:00、2 月 20:00 左右中天。
- 中天高度 = 90° − |纬度 − 8.8°|：25°N 约 74°，31°N 约 68°，40°N 约 59°。
- 中国大部分星party地点（25–40°N）冬季夜空中高，适合 20:00–24:00 观测。

**可见性**
- 13 Mon 4.47、17 Mon 4.77、15 Mon 4.66：Bortle 5 下肉眼可见，可作寻星起点。
- 16 Mon 5.92、14 Mon 6.44：需要 7×50 / 10×50 双筒或更暗的天空；14 是“眼睛”，光害重时会先消失。
- 5° 视场：7×50（约 6.4°）、10×50（约 5°）、8×42（约 7°）都能装下整只獾 + 树。
- 1° 视场：80mm f/6 + 25mm 目镜约 3.3°，加 2× Barlow 或 10mm 目镜可到 1° 左右；也可用 100° 广角目镜。

**寻星路径（star hop）**
1. 先找 NGC 2264 / 圣诞树星团（15 Mon，4.66，星图上有标记），它在猎户座参宿四以东约 11°，小犬座南河三西北约 15°。
2. 从 15 Mon 向**西南 3.25°**（PA 217.8°）找到 13 Mon（4.47，视场里最亮的星之一）。
3. 以 13 Mon 为鼻尖，向**东偏北**展开：14 在东北 0.52°，16 在东北东 3.60°，17 在东北东 3.64°（尾根）。
4. 双筒视场中心放在 06h40m / +08°48′，整只獾和上方的树同时在视野内。

**叙事动线（star party）**
“先看树（NGC 2264 + 锥状星云，1° 目镜），再往西南扫 3°，树下的獾正低头拱土——13 是鼻尖，14 是眼睛，16 是臀，17 是尾巴。”

---

## 6. 请对方 AI 核验的 6 件事

1. **坐标与星等复核**：用 Gaia DR3 / SIMBAD / HYG 交叉核对 5 颗星的 RA、Dec、Vmag、HIP；确认 15 Mon = S Mon = NGC 2264 的成员/照亮星。
2. **角距与视场复核**：独立计算 13–14、13–16、13–17、16–17 的角距与 PA；确认 3.64° 的獾在 5° 内、不在 1° 内；确认 1° 圈（15 Mon 中心）包含 NGC 2264 主体与锥状星云。
3. **辨认度盲测**：只给 4 颗星 + 极淡的连线/轮廓，不给插画，让 10 个人独立回答“像什么动物”；统计“獾/badger”命中率与常见误答（獾 vs 水獭 vs 熊 vs 狗）。这是“真实可行性”的核心。
4. **查新**：RASC World Asterisms、Chiravalle *Pattern Asterisms*、Stellarium 星象库、中文/日文/英文文献与论坛，检索 “Monoceros badger asterism”“麒麟座 獾 星象”“NGC 2264 binocular pattern”；确认没有同名/同星组的既有星象。
5. **实际可观测性**：给定星party地点（经纬度）与日期（2027 年 1 月/2 月 20:00–23:00），计算 13/15/16/17 Mon 的 alt-az、月相与银河背景；判断 14 Mon（6.44）在该地点是否可见。
6. **1° 目镜取景**：给定望远镜口径/焦距/目镜，计算 TFOV 与放大率；确认 NGC 2264 + 锥状星云 + 15 Mon 能进入 1° 视场，并给出推荐目镜组合。
7. **五星备选**：核验 HD 48144（HIP 32094，V≈6.86，K5；沿主轴 2.20°、轴下 0.75°）作为“腹部/前腿”是否真的提升辨识度；对比四星与五星两种盲测结果。
8. **真实星场复找**：给出 Gaia G<9 与 V<9 两种星场，测试参与者能否在 30 秒讲解后复找四颗锚点；比较星场密度对寻星的影响。

**期望输出格式：** 每项给“通过 / 存疑 / 不通过 + 证据（数据、计算、引用）+ 修正建议”。

---

## 7. 可直接粘贴的英文提示词

```text
You are an astronomy feasibility reviewer. Verify a proposed telescopic asterism called
"The Badger Beneath the Christmas Tree" in Monoceros.

Concept: four stars form a nose-down rooting badger:
- 13 Mon (HIP 31216, 06h32m54.2s, +07°19′58.7″, V=4.47) = nose tip
- 14 Mon (HIP 31385, 06h34m46.3s, +07°34′20.9″, V=6.44) = eye/cheek
- 16 Mon (HIP 32463, 06h46m32.4s, +08°35′13.8″, V=5.92) = upper rump
- 17 Mon (HIP 32533, 06h47m19.8s, +08°02′14.1″, V=4.77) = tail root
- 15 Mon / S Mon (HIP 31978, 06h40m58.7s, +09°53′44.7″, V=4.66) + NGC 2264
  (Christmas Tree Cluster, Cone Nebula) sit ~2° above the back as the "tree/den",
  not part of the body.

Field: centre 06h40m00s, +08°48′; 5.0° binocular field; north up, east left.
Measured separations: 13–14 0.521° (PA 62.6°), 13–16 3.602° (PA 69.4°),
13–17 3.643° (PA 78.6°), 16–17 0.584° (PA 160.4°), 13–15 3.248° (PA 37.8°).
Body length 3.64°; the 1° field is the den, not the badger.

Tasks:
1. Cross-check all coordinates, magnitudes and the 15 Mon / NGC 2264 association
   against Gaia DR3, SIMBAD and HYG.
2. Independently recompute the separations and position angles; confirm the 5° fit
   and the 1° den framing.
3. Run a blind recognisability test: show only the four stars plus a very faint
   outline (no illustration) to 10 people; report the hit rate for "badger" and
   the most common alternative animals.
4. Check novelty against RASC World Asterisms, Chiravalle's Pattern Asterisms,
   the Stellarium asterism database, and Chinese/Japanese/English literature.
5. For a given star-party site and date (Jan–Feb, 20:00–23:00 local), compute
   alt-az, Moon phase and whether 14 Mon (V=6.44) is visible.
6. Recommend an eyepiece/telescope combination that gives ~1° TFOV on NGC 2264
   and confirm the cluster + Cone Nebula + 15 Mon fit.

Output: for each task, verdict (pass / doubtful / fail), evidence (data, calculation,
citation), and a concrete fix. End with an overall feasibility score from 1 to 5 and
the single biggest risk to the concept.
```

---

## 8. 需要提前说明的边界

- **插画不是数据**：橙色獾是 DBCLS 的日式獾插画（CC BY 4.0），只作低透明度轮廓提示；真正的星象只有 4 颗星。盲测时不要给插画。
- **1° 里没有獾**：獾长 3.64°，是 5° 双筒/寻星镜目标；1° 望远镜目标是它的“窝”（NGC 2264），不要说“1° 能看到整只獾”。
- **14 Mon 是薄弱点**：6.44 等，光害或小口径下会消失；如果眼睛丢了，图形仍成立（鼻-臀-尾），但“獾”的辨识度会下降。
- **主观性**：同一组星可以被读成獾、水獭、熊或狗；文化背景会影响答案。用盲测统计，而不是作者自证。
- **查新边界**：RASC 的 5,000+ 望远镜星象里可能已有近似图案；即使星组不同，名称/叙事也可能撞车。


---

## 9. 外部复核后的修订（2026-12-13）

另一套 AI 核验（Gaia/SIMBAD/Skyfield/RASC）的主要结论与处理：

**已采纳（事实性修正）**
1. **15 Mon 是树基，不是树顶。** 圣诞树的树尖朝南，锥状星云在树尖；北向上时是一棵倒挂的树。1° 图中心改为 **06h41m00s / +09°38′**（S Mon 北 16′，锥状星云南 17′），树形轮廓重画。
2. **5° 实际寻星中心 +08°18′**（设计图仍为 +08°48′），13 Mon 边缘余量 0.21°→0.49°。
3. **锥状星云是摄影目标**，不是小口径目视目标；1° 图标注为“树尖（摄影目标；目视需暗空/大口径）”。
4. **四星是狭长楔形**：14 Mon 距 13–16 主轴仅 0.06°（3.7′），缺少腹部/腿/耳；识别风险是核心，插画好看 ≠ 星点好认。原稿“分工是唯一自然解”已改为“角色分工最自然，但不证明物种”。
5. **查新措辞**：RASC、Stellarium 92 条现代星象、英/中/日公开资料均未发现同组獾星象；Chiravalle 全书未逐页比对。对外用 “newly proposed by …”，不要用“全球首次”。

**作为备选测试（暂不替换四星方案）**
6. **HD 48144（HIP 32094，V≈6.86，K5）** 可作第 5 颗“腹部/前腿”星：沿主轴 2.20°、轴下 0.75°。它增加身体厚度，但使最暗锚点降到 6.86（V），且四星变五星；与四星方案并排盲测后再定。
7. **真实星场密度**：Gaia G<9 在该 5° 场约 156 个光源，V<9 约 38 个；前者代表“天上有多少”，后者更接近“眼睛看到多少”。寻星卡建议用 V≈9，并配 3 步 star hop。

**活动设计（值得吸收）**
8. **三幕叙事**：5° 找獾 → 1° 找窝（S Mon/圣诞树）→ 锥状星云与恒星形成（摄影/电子观测）。适合儿童、家庭和第一次接触望远镜的人。
9. **盲测流程**：先给四星+极淡连线（不给插画），问“第一眼像什么”；再给低透明度獾轮廓，比较插画贡献；最后在真实星场里复找。建议设计目标（非学术标准）：自发说出“獾”≥3/10；揭晓后认可 ≥8/10；讲解后复找 ≥8/10。
10. **日期模板（上海参考）**：2027-01-30 20:00–23:00 月亮在地平线下，麒麟座高度 53–68°；2027-01-09 月龄约 2 天、也在地平线下。换地点/日期需用 Skyfield 重算。
