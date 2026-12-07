# 3DGS × 人体建模 × Mesh 专题论文数据库（2023–2026）

本论文库聚焦 **2023–2026 年** 围绕 **3D Gaussian Splatting（3DGS）建模**、重点面向 **人体/头部/服装建模** 并深入 **Mesh（网格绑定、表面重建、混合表征、形变与物理仿真）** 方向的代表性学术论文。

所有收录论文均经由 **arXiv 官方 API 原始元数据逐条核验**（标题、arXiv ID、发布日期、作者、PDF 链接 0 幻觉），并由 **Gemini 统筹架构与验证 + 本地 DeepSeek Harness（`dsh-delegate` / `glm-5.4`）并发整理摘要与结构化入库**。

## 数据库统计看板

| 维度 | 统计 |
| :--- | :--- |
| **收录总数** | **149 篇**（100% arXiv 原始元数据校验通过） |
| **年份覆盖** | 2023 年：**26 篇** / 2024 年：**42 篇** / 2025 年：**45 篇** / 2026 年：**36 篇** |
| **⭐ 核心里程碑** | **68 篇** |
| **附带代码/项目页** | **100 篇** |
| **结构化导出格式** | [papers.json](./data/papers.json) / [papers.csv](./data/papers.csv)（Excel/Numbers 直开） / [papers.bib](./data/papers.bib)（Zotero/LaTeX 直导） |

## 专题导航

| 编号 | 专题目录 | 篇数 | 核心聚焦 |
| :--- | :--- | :---: | :--- |
| 01 | [01_通用3DGS与Mesh表面重建.md](./topics/01_通用3DGS与Mesh表面重建.md) | 18 | 3DGS 几何基石：SuGaR、2DGS、GOF、RaDe-GS、PGSR 及 2025–2026 前馈/高精度表面提取 |
| 02 | [02_网格绑定人体3DGS.md](./topics/02_网格绑定人体3DGS.md) | 22 | SMPL/SMPL-X 骨架与网格面片绑定可驱动全身化身（SplattingAvatar、GoMAvatar、ExAvatar、ASH、GTAvatar 等） |
| 03 | [03_人体Mesh几何提取与表面重建.md](./topics/03_人体Mesh几何提取与表面重建.md) | 10 | 人体显式 Mesh 提取、SDF-GS 混合几何、2DGS 贴合人体表面与 HMR 闭环精化 |
| 04 | [04_头部与面部Mesh绑定3DGS.md](./topics/04_头部与面部Mesh绑定3DGS.md) | 20 | FLAME/3DMM 三角网格与 UV 空间嵌入头部化身（GaussianAvatars、FlashAvatar、MeGA、TeGA、STAvatar 等） |
| 05 | [05_网格驱动形变_服装与物理编辑.md](./topics/05_网格驱动形变_服装与物理编辑.md) | 19 | 网格/笼状驱动形变、分层外壳、服装拓扑重建、布料物理仿真与手部建模（GaMeS、Frosting、PhysAvatar、ReWeaver、CloDS 等） |
| 06 | [06_稀疏多视角_快速可驱动数字人.md](./topics/06_稀疏多视角_快速可驱动数字人.md) | 32 | **4–8 机位稀疏环绕 × 速度快 × 可驱动专项补充**：GHG、GPS-Gaussian+、DoubleUnproj-GS、TaoAvatar、LHM/LHM++、Human101、iHuman、HeadGAP、FastAvatar 等 |
| 07 | [07_多人独立运动_人景解耦与场景重组.md](./topics/07_多人独立运动_人景解耦与场景重组.md) | 13 | **多人独立运动、人景解耦与跨场景重组**：MultiPly、CrowdGaussian、Gaussian Grouping、ODHSR、CoGS、ComGS、SSD-GS、World2HOSI 等 |
| 08 | [08_3DGS与网格渲染对比及智能体驱动.md](./topics/08_3DGS与网格渲染对比及智能体驱动.md) | 15 | **3DGS vs. 传统网格渲染（像素/尺寸LOD/光照）对比 + 智能体驱动**：Mip-Splatting、AA-2DGS、Octree-GS、GaussianShader、GS-IR、HRAvatar、FacePlex、HumanSkill-4D 等 |
| **研讨会总纲** | [MEETING_ROADMAP_AND_INDEX.md](./MEETING_ROADMAP_AND_INDEX.md) | **4 份精研报告** | **完全对齐研讨会分工总看板**：田野（4–8 机位与人景解耦）、Mebuis绝迹（场景编辑/多人运动难点 + 3DGS vs. Mesh 渲染对比）及智能体前瞻报告 |
| 综述 | [SURVEY_SYNTHESIS.md](./SURVEY_SYNTHESIS.md) | — | **Gemini 跨专题技术综述**：6 大 3DGS×Mesh 范式横向对比、2023–2026 演进脉络与开放挑战 |
| 选型 | [notes/3-4机位_快速可驱动数字人_论文筛选与方案选型.md](./notes/3-4机位_快速可驱动数字人_论文筛选与方案选型.md) | — | **3–4 台环绕相机 × 快速可驱动交互数字人**专项筛选清单与 2 套端到端工程架构推荐 |

## 技术脉络全景

```mermaid
flowchart LR
    A["3DGS 奠基 (2023)<br/>显式高斯体积渲染"] --> B["通用 Mesh 表面提取<br/>SuGaR / 2DGS / GOF / PGSR"]
    A --> C["人体网格绑定<br/>SMPL / SMPL-X / FLAME"]
    B --> D["高精度人体几何提取<br/>2DGS-Avatar / FMGS-Avatar / MeshAvatar"]
    C --> E["面片与 UV 空间绑定<br/>GaussianAvatars / SplattingAvatar / GoMAvatar / TeGA"]
    C --> F["混合 Mesh + 3DGS<br/>HAHA / MeGA / Gaussian Frosting"]
    E --> G["软绑定与前馈泛化 (2025-2026)<br/>STAvatar / RoGSplat / HumanSplatHMR / SurfSplat"]
    F --> H["物理仿真与拓扑服装 (2024-2026)<br/>PhysAvatar / CAGE-GS / ReWeaver / CloDS / CLOTH-HUGS"]
```

## 推荐阅读路线

### 第一阶段：必读基石（理解 3DGS 如何长出/绑定 Mesh）
1. **3DGS**（2023, `2308.04079`）：基础原语与可微光栅化起点。
2. **SuGaR**（2023/CVPR 2024, `2311.12775`）：首次提出表面对齐正则 + Poisson 提 Mesh + 高斯反向绑定网格。
3. **2DGS**（SIGGRAPH 2024, `2403.17888`）与 **GOF**（SIGGRAPH Asia 2024, `2404.10772`）：2D 平面盘 + TSDF 与不透明度场四面体提取两大主流几何路线。
4. **GaussianAvatars**（CVPR 2024, `2312.02069`）与 **SplattingAvatar**（CVPR 2024, `2403.05087`）：分别奠定“FLAME 三角面片局部系绑定”与“重心坐标网格嵌入行走”范式。
5. **GoMAvatar**（CVPR 2024, `2404.07991`）与 **ExAvatar**（ECCV 2024, `2407.21686`）：全身 Gaussians-on-Mesh 与 SMPL-X 拓扑保持全身驱动。
6. **GaMeS**（2024, `2402.01459`）与 **Gaussian Frosting**（ECCV 2024, `2403.14554`）：网格参数化形变与“底网格 + 表面高斯糖霜层”混合编辑范式。

### 第二阶段：2025–2026 前沿精选
- **高精度 2DGS / 表面重建**：`SurfaceSplat`（ICCV 2025）、`2D-SuGaR`（EG 2026）、`SurfSplat`（ICLR 2026）、`AmbiSuR`（ICML 2026）
- **全身与头部软绑定 / UV 嵌入**：`TeGA`（SIGGRAPH 2025）、`GTAvatar`（EG 2026）、`STAvatar`（CVPR 2026）、`2DGS-Avatar`、`FMGS-Avatar`、`HumanSplatHMR`
- **服装拓扑与物理布料仿真**：`ReWeaver`（CVPR 2026）、`CloDS`（ICLR 2026）、`CLOTH-HUGS`（2026）、`CAGE-GS`、`PGC`

## 本地检索工具使用

工作区内置零依赖检索脚本 [scripts/search_papers.py](./scripts/search_papers.py)，可按关键词、年份、专题、里程碑筛选，并支持直接导出筛选后的 BibTeX：

```sh
# 按关键词检索（匹配标题、摘要、Mesh机制、标签）
python3 scripts/search_papers.py --query "SMPL-X"

# 只看 2025-2026 年的服装/物理专题
python3 scripts/search_papers.py --topic 05 --min-year 2025

# 只看所有里程碑论文并导出筛选后的 BibTeX
python3 scripts/search_papers.py --landmark --export-bib /tmp/landmarks.bib

# 查看数据库全量统计
python3 scripts/search_papers.py --stats
```
