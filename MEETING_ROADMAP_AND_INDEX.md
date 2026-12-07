# 数字人与 3D 高斯研究研讨会 —— 论文库总分类索引与任务看板

> **对齐会议**：《数字人与 3D 高斯研究研讨》（发言人：周东波、Mebuis绝迹、金垚、田野）
> **数据库规模**：**149 篇** 2023–2026 年已通过 arXiv 官方 API 逐条核验的论文（含 **68 篇**核心里程碑、**100 篇**附带代码/项目页，覆盖 **8 大基础专题** + **4 份大模型精细化分析报告**）。

---

## 一、会议任务分工与精细化分析报告直达看板

| 会议研究方向 | 责任人 | 核心工程与科研目标 | 精细化分析报告（含发展脉络 / 核心技术 / 数据集对比） | 关联底层专题库 |
| :--- | :---: | :--- | :--- | :--- |
| **1. 4–8 机位多视角成型方案与人景解耦** | **田野** | 调研国内外 4/8 摄像头成型方案；实现更快速渲染与自然动作还原；人物与场景/视角/动作解耦 | [01_田野_4至8机位多视角方案与人景解耦精细化分析.md](./reports/01_田野_4至8机位多视角方案与人景解耦精细化分析.md)<br/>[3-4机位_快速可驱动数字人_论文筛选与方案选型.md](./notes/3-4机位_快速可驱动数字人_论文筛选与方案选型.md) | Topic 02, 03, 06, 07 |
| **2. 场景可编辑、跨场景人物重组与多人独立运动** | **Mebuis绝迹** | 快速建立精准网格；跨场景重组独立人物；系统评估 3DGS 多人同场独立运动的 5 大技术瓶颈 | [02_Mebuis绝迹_场景可编辑_人物重组与多人独立运动难点分析.md](./reports/02_Mebuis绝迹_场景可编辑_人物重组与多人独立运动难点分析.md) | Topic 01, 05, 07 |
| **3. 3DGS 渲染 vs. 传统光滑网格渲染效果对比** | **Mebuis绝迹** | 对比 3DGS 与传统光滑 Mesh 在**局部像素、尺寸缩放变化、光照与阴影**上的核心差异与融合方案 | [03_Mebuis绝迹_3DGS与传统网格渲染效果系统对比分析.md](./reports/03_Mebuis绝迹_3DGS与传统网格渲染效果系统对比分析.md) | Topic 01, 03, 04, 08 |
| **4. 智能体驱动数字人动作与场景应用** | **全组前瞻** | 探索 LLM/VLM/语音/技能智能体驱动 3DGS 数字人动作与长程场景交互的分层架构 | [04_前瞻_智能体驱动数字人动作与场景交互分析.md](./reports/04_前瞻_智能体驱动数字人动作与场景交互分析.md) | Topic 04, 06, 07, 08 |

---

## 二、149 篇论文库八大专题总分类

| 编号 | 专题目录 | 篇数 | 核心覆盖方向 | 对应会议议题 |
| :---: | :--- | :---: | :--- | :--- |
| **01** | [01_通用3DGS与Mesh表面重建.md](./topics/01_通用3DGS与Mesh表面重建.md) | 18 | 3DGS、SuGaR、2DGS、GOF、PGSR、RaDe-GS、SurfaceSplat、SurfSplat、2D-SuGaR | 快速精准建 Mesh 底座 |
| **02** | [02_网格绑定人体3DGS.md](./topics/02_网格绑定人体3DGS.md) | 22 | SplattingAvatar、GauHuman、3DGS-Avatar、HUGS、ExAvatar、GoMAvatar、RoGSplat、HumanGS、AHA!、RAGA | 多视角可驱动人体 & 人景解耦 |
| **03** | [03_人体Mesh几何提取与表面重建.md](./topics/03_人体Mesh几何提取与表面重建.md) | 10 | MeshAvatar、GPS-Gaussian、GAvatar、HAHA、2DGS-Avatar、FMGS-Avatar、HumanSplatHMR | 人体精准 Mesh 与混合渲染 |
| **04** | [04_头部与面部Mesh绑定3DGS.md](./topics/04_头部与面部Mesh绑定3DGS.md) | 20 | GaussianAvatars、FlashAvatar、RGCA、MeGA、TeGA、STAvatar、GaussianEmoTalker | 头部网格绑定、微表情与语音驱动 |
| **05** | [05_网格驱动形变_服装与物理编辑.md](./topics/05_网格驱动形变_服装与物理编辑.md) | 19 | GaMeS、Gaussian Frosting、PhysAvatar、Mani-GS、CAGE-GS、CLOTH-HUGS、ReWeaver、CloDS | 场景/服装编辑、物理形变与换装 |
| **06** | [06_稀疏多视角_快速可驱动数字人.md](./topics/06_稀疏多视角_快速可驱动数字人.md) | 32 | GHG、GPS-Gaussian+、DoubleUnproj-GS、MVSC-HGS、HuGS、TaoAvatar、LHM/LHM++、Human101、iHuman、HeadGAP、FastAvatar | **4–8 机位稀疏多视角快速重建** |
| **07** | [07_多人独立运动_人景解耦与场景重组.md](./topics/07_多人独立运动_人景解耦与场景重组.md) | 13 | MultiPly、CrowdGaussian、Gaussian Grouping、MoGaF、ODHSR、CoGS、ComGS、SSD-GS、World2HOSI | **多人独立运动、人景解耦与跨场景重组** |
| **08** | [08_3DGS与网格渲染对比及智能体驱动.md](./topics/08_3DGS与网格渲染对比及智能体驱动.md) | 15 | Mip-Splatting、AA-2DGS、Scaffold-GS、Octree-GS、GaussianShader、GS-IR、HRAvatar、RelightAnyone、FacePlex、HumanSkill-4D | **3DGS vs. Mesh 渲染对比 + 智能体驱动** |

---

## 三、核心会议结论速览（周会汇报核心摘要）

1. **4–8 机位快速成型方案（田野）**：
   - **最稳先跑通（1–3 分钟训练 + 100–300 FPS 交互）**：4–8 台同步相机拍 10–15s 视频 → 借鉴 `GauHuman`（1–2min, 189 FPS）/ `Human101`（100s）快速剪枝 + `SplattingAvatar`（零 MLP, Unity >300 FPS）/ `ExAvatar`（SMPL-X 脸+手+体）网格绑定 + `HUGS` / `CLOTH-HUGS` 人景解耦。
   - **秒级前馈批量建库**：4–8 机位稀疏抓拍 → `HumanGS` (`2604.10259`) / `LHM++` / `FastAvatar` 秒级生成可驱动 SMPL-X 高斯，配合 `RoGSplat` / `DoubleUnproj-GS` / `MVSC-HGS` 解决低重叠稀疏视角几何破损。
2. **场景编辑、跨场景重组与多人独立运动难点（Mebuis绝迹）**：
   - **精准 Mesh 与重组闭环**：`2DGS / PGSR`（快速精准底网格）+ `Gaussian Grouping / HUGS / CLOTH-HUGS`（语义与人景解耦）+ `ComGS`（八面体光探针光照融合）+ `RAGA`（高斯空间实时光追阴影）。
   - **3DGS 多人独立运动 5 大核心瓶颈**：① 相互遮挡与身份漂移（`MultiPly`, `CrowdGaussian`）② 肢体交叠时单次深度排序闪烁与穿插（**最大方法论空白**，可用 2DGS 表面化原语缓解）③ 接触瞬间的独立形变场耦合与防穿模（需 SMPL-X 代理碰撞体）④ 多人互投阴影与全局光照耦合 ⑤ 多角色合并全局排序导致显存/帧率线性膨胀。
3. **3DGS vs. 传统光滑 Mesh 渲染三大维度结论（Mebuis绝迹）**：
   - **局部像素**：3DGS 胜在发丝/毛孔/半透明高频细节，但无滤波易膨胀锯齿（需 `Mip-Splatting` / `AA-2DGS`）；Mesh 胜在光滑表面连续性与硬边缘锐度。
   - **尺寸缩放变化**：原生 3DGS 拉近露椭球、拉远高频闪烁，需 `Mip-Splatting` 3D 平滑 + `Scaffold-GS / Octree-GS` LOD 锚点才能逼近 Mesh Mipmap/LOD 稳定性。
   - **光照阴影**：原生 3DGS 烘培 SH 难重打光，正通过 `GaussianShader` / `GS-IR` / `SSD-GS` / `HRAvatar` / `RAGA` 向传统 PBR Mesh 靠拢；**当前工程最优解是混合渲染（Mesh 定表面/碰撞/LOD，GS 补发丝与高频细节，如 `MeGA` / `HAHA` / `SplattingAvatar` / `GTAvatar`）**。
4. **智能体驱动前瞻**：推荐采用「高层 LLM/VLM 编排（`World2HOSI` / `HumanSkill-4D`）→ 语义动作/表情/对话中间层（`FacePlex` / `GaussianEmoTalker` / `TaoAvatar`）→ 底层网格绑定 3DGS 渲染」三层解耦架构。
