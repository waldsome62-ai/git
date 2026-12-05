# 三维高斯（3DGS）与四维高斯（4DGS）论文方向深度调研报告（2023–2026）

> [!NOTE]
> **调研方式说明**：本报告通过智谱 BigModel API（`https://open.bigmodel.cn/api/paas/v4/`，模型 `glm-5.3-flash`）并行调度 4 个专项调研 Worker 完成，结合了本仓库中已有的 3 篇本地 PDF 全文精读，以及截至 2026 年 12 月的顶会（CVPR / ICCV / ECCV / SIGGRAPH / ICLR / NeurIPS / TPAMI / ACM CSUR）最新文献进展。

---

## 总览：NeRF → 3DGS → 4DGS 核心范式演进

```mermaid
flowchart LR
    A["NeRF (2020)<br/>隐式 MLP + 体渲染"] --> B["3DGS (SIGGRAPH 2023)<br/>显式 3D 高斯 + 光栅化"]
    B --> C["3DGS 生态扩展 (2024-2026)<br/>2DGS / Mip-Splatting / FCGS / SLAM"]
    B --> D1["4DGS 形变场路线<br/>Wu et al. CVPR 2024 / Deformable 3DGS"]
    B --> D2["4DGS 原生 4D 图元路线<br/>Yang et al. ICLR 2024 / 4D-Rotor GS"]
    D1 --> E["动静混合与流式压缩<br/>Spacetime GS / Hybrid 3D-4DGS / Anchor"]
    D2 --> E
    C --> F["前馈与基础模型驱动 4DGS (2025-2026)<br/>VGGT + AllTracker → Mono4D / Dense Tracks"]
    E --> F
```

### 核心范式演进对比表

| 维度 | NeRF (2020) | 3DGS (2023) | 4DGS-形变场 (Wu et al., CVPR'24) | 4DGS-原生 4D (Yang et al., ICLR'24) | 4DGS-前馈 (2025–2026) |
|---|---|---|---|---|---|
| **核心表示** | 隐式 MLP 连续场 | 显式各向异性 3D 高斯集合 | Canonical 3DGS + HexPlane 形变网络 $\mathcal{F}(\mathbf{x},t)$ | 时空一体 4D 高斯（$\mu\in\mathbb{R}^4$，双四元数 4D 旋转） | 基础模型先验 + 前馈网络直接回归 4D 高斯 |
| **优化方式** | 逐场景、逐像素 ray-marching | 逐场景梯度优化 | 两阶段（静态 warm-up → 形变联合优化） | 端到端纯渲染损失监督（含时间维致密化） | 免逐场景优化，依赖 DUSt3R / VGGT / MonST3R / AllTracker |
| **渲染机制** | 数值积分，~1 FPS | Tile-based 光栅化 α-blending，>100 FPS | 复用 3DGS 光栅化，形变后 splatting | 时间切片 → 条件 3D 高斯投影，复用光栅化器 | 同 3D/4D 光栅化，单次前向即推理 |
| **效率特点** | 训练数小时–数天；极慢 | 训练 <1h；渲染 >100 FPS | 训练分钟级，存储经济 $O(N+F)$，实时 | 114 FPS，多视角 SOTA 画质 | 秒级重建，强泛化能力 |
| **运动建模** | 需 D-NeRF 附加时变 MLP | 静态不支持 | 归结为 canonical 属性增量 $(\Delta X, \Delta r, \Delta s)$ | 运动从 4D 时空协方差耦合中无监督“涌现” | 由稠密点轨迹 / 几何基础模型显式驱动 |
| **核心假设** | 空间连续性 | 静态场景 | 拓扑不变、可形变 | 无规范空间假设，可建模生灭与拓扑变化 | 输入视角 / 几何与轨迹先验充分 |
| **典型短板** | 极慢、难编辑 | 静态局限 | 拓扑剧变与大位移易失效；形变 MLP 为推理瓶颈 | 静态区域 4D 自由度冗余；存储与切片开销较大 | 先验误差传播；退化/野外输入鲁棒性不足 |

### 2023–2026 四大范式拐点

1. **隐式 → 显式（2023，“表示革命”）**：3DGS 以无网络的显式高斯基元 + 可微光栅化取代 MLP 体渲染，速度提升 1–2 个数量级，打开了编辑、SLAM、表面提取与动态扩展的空间。
2. **时间如何入模（2024，“加场 vs 加维”）**：4DGS 确立了两条互补路线——**形变场**（Canonical + HexPlane/MLP 增量预测，存储经济、训练极快）与 **原生 4D 图元**（4D 协方差 + 双四元数旋转 + 4DSH，运动无监督涌现、无拓扑先验）；随后**动静混合与分解**（Spacetime GS、Hybrid 3D-4DGS）成为质量与效率权衡的主流。
3. **逐场景优化 → 前馈泛化（2024–2026，“基础模型驱动”）**：从静态前馈（pixelSplat / MVSplat）演进到动态前馈（Mono4D、Feed-Forward 4DGS from Dense Tracks），技术底座转向几何基础模型（DUSt3R → MonST3R → CUT3R → VGGT / VGGT-Ω）+ 稠密长程点追踪（CoTracker / AllTracker / SpatialTracker / D4RT）。
4. **保真优先 → 压缩与可分发格式（2025–2026，“4DGS 媒体化”）**：锚点化（Scaffold-GS）、率失真优化、流式增量训练、前馈压缩（FCGS 单次前向 20×）推动 3DGS/4DGS 向可流式传输的下一代媒体格式演进。

---

## 第一部分：三维高斯泼溅（3DGS）核心原理与技术演进

> 本地参考资料：[[CS482] 3D Gaussian Splatting for Real-Time Radiance Field Rendering.pdf](./3D高斯/%5BCS482%5D%203D%20Gaussian%20Splatting%20for%20Real-Time%20Radiance%20Field%20Rendering.pdf)

### 1.1 数学框架与渲染管线

3DGS（Kerbl et al., SIGGRAPH 2023）使用一组显式的各向异性 3D 高斯基元集合 $\mathcal{G} = \{G_i\}_{i=1}^N$ 表示三维场景，每个高斯包含四组可微参数：

1. **中心位置**：$\mu = (x, y, z)^\top \in \mathbb{R}^3$，通常由 SfM（COLMAP）稀疏点云初始化。
2. **协方差矩阵**（为保持半正定性 $\Sigma \succeq 0$，分解为四元数旋转 $R \in SO(3)$ 与对角尺度 $S = \mathrm{diag}(s_x, s_y, s_z)$）：
   $$\Sigma = R S S^\top R^\top, \qquad G(\mathbf{x}) = \exp\!\left(-\frac{1}{2}(\mathbf{x}-\mu)^\top \Sigma^{-1}(\mathbf{x}-\mu)\right)$$
3. **不透明度**：$\alpha \in [0, 1]$（经 sigmoid 激活）。
4. **视角相关颜色**：采用球谐函数（Spherical Harmonics, SH，通常 $\ell_{\max} = 3$，共 48 个系数）：
   $$c(\mathbf{d}) = \sum_{\ell=0}^{\ell_{\max}}\sum_{m=-\ell}^{\ell} c_{\ell m} Y_{\ell m}(\mathbf{d})$$

**EWA Splatting 投影与 Tile-based 光栅化**：
设相机视图变换为 $W$，透视投影在 $\mu$ 处的一阶泰勒近似雅可比矩阵为 $J$，则屏幕空间 2D 协方差为：
$$\Sigma' = J W \Sigma W^\top J^\top$$
将屏幕划分为 $16 \times 16$ 的 tile，对落入每个 tile 的高斯按深度排序后并行执行前向 $\alpha$-blending（当累积透射率 $T = \prod(1-\alpha_j) < \epsilon$ 时提前终止）：
$$C = \sum_{i=1}^{N} c_i \alpha_i \prod_{j=1}^{i-1}(1 - \alpha_j), \qquad \alpha_i = \alpha \cdot G'(\mathbf{u}_i)$$

**自适应密度控制（ADC）与损失函数**：
训练中每隔约 100 次迭代执行 **Clone**（复制欠重建区域的小高斯）、**Split**（拆分过重建的大高斯）和 **Prune**（剔除近透明高斯并周期性重置 $\alpha$ 抑制漂浮物）；损失函数为 L1 与 D-SSIM 的加权组合：
$$\mathcal{L} = (1 - \lambda)\mathcal{L}_1 + \lambda \mathcal{L}_{\mathrm{D\text{-}SSIM}}, \quad \lambda \approx 0.2$$

### 1.2 3DGS 关键演进分支（2023–2026）

| 演进方向 | 核心痛点 | 代表工作（2024–2026） | 核心思想 |
|---|---|---|---|
| **渲染与抗锯齿** | 缩放/多尺度下出现走样与针状伪影 | **Mip-Splatting** (CVPR 2024) | 引入 3D 平滑滤波与 2D Mip 滤波，对齐采样与渲染频率 |
| **几何与表面重建** | 3D 椭球沿表面倾斜导致多视角深度不一致 | **SuGaR** (CVPR 2024)、**2DGS** (SIGGRAPH 2024)、**GOF** (TOG 2024)、**SurfSplat** (2026) | 平面化 2D 有向圆盘、不透明度场提取网格、前馈式 2DGS 表面重建 |
| **图元理论创新** | 单个高斯表达锐利边界与高频纹理效率低 | **Textured Gaussians** (2025)、**3D Convex / Triangle Splatting** (2025)、**Universal Beta Splatting** (ICLR 2026) | 附加局部纹理、以凸多面体/三角形或广义 Beta 核替代纯高斯 |
| **压缩与紧凑表示** | 单场景数百万高斯导致数百 MB 存储瓶颈 | **Scaffold-GS**、**3DGS.zip** (EG 2025 STAR 综述)、**FCGS** (ICLR 2025)、**ZPressor** (2025) | 锚点 + 神经解码、向量量化与熵编码、单次前向 20× 无优化压缩 |
| **前馈与泛化重建** | 逐场景优化耗时长且依赖稠密视角 | **pixelSplat** (CVPR 2024)、**MVSplat** (ECCV 2024)、**RobustGS** (2026) | 极线 Transformer / 代价体直接回归高斯、增强低质输入鲁棒性 |
| **下游应用生态** | 建图、编辑、重光照与生成 | **SplaTAM / GS-SLAM / MonoGS** (CVPR 2024)、**GaussianShader** (CVPR 2024)、**TPAMI 2026 应用综述** (arXiv:2508.09977)、**ACM CSUR 2026 综述** (arXiv:2401.03890v9) | 实时稠密 SLAM、环境光照与反射解耦、开放词汇分割/编辑/3D 生成 |

---

## 第二部分：仓库内两篇 4DGS 奠基论文深度精读与对比

仓库中收藏的两篇 PDF 正好代表了 4DGS 最核心的两大正交范式：
- **论文 A（原生 4D 图元路线）**：[Yang et al., ICLR 2024 — Real-time Photorealistic Dynamic Scene Representation and Rendering with 4D Gaussian Splatting](./ICLR-2024-real-time-photorealistic-dynamic-scene-representation-and-rendering-with-4d-gaussian-splatting-Paper-Conference.pdf)
- **论文 B（Canonical 3DGS + HexPlane 形变场路线）**：[Wu et al., CVPR 2024 — 4D Gaussian Splatting for Real-Time Dynamic Scene Rendering](./Wu_4D_Gaussian_Splatting_for_Real-Time_Dynamic_Scene_Rendering_CVPR_2024_paper.pdf)

### 2.1 论文 A（Yang et al., ICLR 2024）：原生 4D 高斯与时空切片

1. **4D 高斯参数化与双四元数旋转**：
   将动态场景建模为四维时空体中的 4D 高斯集合，均值 $\mu = (\mu_x, \mu_y, \mu_z, \mu_t) \in \mathbb{R}^4$，协方差 $\Sigma = R S S^\top R^\top$（$S = \mathrm{diag}(s_x, s_y, s_z, s_t)$）。4D 空间旋转分解为一对各向同性旋转（isoclinic rotations），由左右双四元数 $q_l, q_r$ 表示：
   $$R = L(q_l)\, R(q_r)$$
2. **条件 3D 高斯切片**：
   在给定时刻 $t$，由多元高斯条件分布性质，4D 高斯退化为条件 3D 高斯 $p(\mathbf{x} \mid t)$ 与一维时间边缘高斯 $p(t) = \mathcal{N}(t; \mu_t, \Sigma_{4,4})$：
   $$\mu_{xyz \mid t} = \mu_{1:3} + \Sigma_{1:3,4}\,\Sigma_{4,4}^{-1}(t - \mu_t), \qquad \Sigma_{xyz \mid t} = \Sigma_{1:3,1:3} - \Sigma_{1:3,4}\,\Sigma_{4,4}^{-1}\,\Sigma_{4,1:3}$$
   渲染时复用 3DGS 的 tile-based 光栅化器，只需在 $\alpha$-blending 中乘入时间权重 $p_i(t)$（实践中截断 $p_i(t) < 0.05$）：
   $$I(u,v,t) = \sum_i p_i(t)\, p_i(u,v \mid t)\,\alpha_i c_i(d,t) \prod_{j<i}\left(1 - p_j(t)\,p_j(u,v \mid t)\,\alpha_j\right)$$
3. **4D 球柱谐函数（4D Spherindrical Harmonics, 4DSH）**：
   将球谐函数与一维傅里叶基结合，显式建模视角与时间联合变化的外观：
   $$Z_{nl}^m(t, \theta, \phi) = \cos\!\left(\frac{2\pi n}{T} t\right) Y_l^m(\theta, \phi)$$
4. **时空致密化与运动涌现**：
   除空间梯度外引入 $\mu_t$ 梯度进行时空联合 Split（去掉时间维 Split 会使平均 PSNR 从 31.62 降至 30.25；去掉 4D 旋转耦合降至 30.79；去掉 4DSH 降至 31.38）。在无任何显式光流监督下，追踪 $\mu_{xyz \mid t}$ 轨迹投影得到的光流与 VideoFlow GT 高度一致。
5. **原文核心指标**：
   - **Plenoptic Video（多视角真实）**：PSNR **32.01**、DSSIM 0.014、LPIPS **0.055**、**114 FPS**（超越 DyNeRF 29.58 / 0.015 FPS、HexPlane 31.70 / 0.563 FPS、Wu et al. 31.02 / 36 FPS）。
   - **D-NeRF（合成单目均值）**：PSNR **34.09**、SSIM 0.98、LPIPS 0.02。

### 2.2 论文 B（Wu et al., CVPR 2024）：Canonical 3DGS + HexPlane 形变场

1. **核心思想与存储优势**：
   仅维护一套规范空间（canonical space）3D 高斯 $G$，通过轻量形变网络 $\mathcal{F}$ 在任意时刻 $t$ 预测形变后的 3D 高斯 $G' = G + \Delta G$ 再执行标准 3DGS 光栅化。存储复杂度为 $O(N + F)$（相比逐帧存储的 $O(tN)$ 极大节省空间）。
2. **多分辨率 HexPlane 时空编码器**：
   将 4D 神经体素分解为 6 个多分辨率 2D 平面（空间 3 平面 $(x,y),(x,z),(y,z)$ 与时空 3 平面 $(x,t),(y,t),(z,t)$），双线性插值后乘性融合：
   $$f_h = \bigcup_l \prod_{(i,j)} \mathrm{interp}\!\left(R^l(i,j)\right), \qquad f_d = \phi_d(f_h)$$
   该设计使邻近高斯共享局部时空特征，显著减少形变撕裂（avulsion）。
3. **多头轻量形变解码器**：
   分别预测位置、旋转四元数与尺度的增量（不透明度与 SH 颜色保持不变）：
   $$(X', r', s') = \left(X + \varphi_x(f_d),\; r + \varphi_r(f_d),\; s + \varphi_s(f_d)\right)$$
   消融表明三头均必要：去掉 $\varphi_x$ 时 PSNR 从 34.05 暴跌至 26.67，去掉 $\varphi_r$ / $\varphi_s$ 分别降至 33.08 / 33.02。
4. **两阶段训练**：
   - **Coarse 阶段**（前 3000 迭代）：冻结形变场，仅优化静态 Canonical 3DGS，让静态区域稳定在原位；
   - **Fine 阶段**：联合优化 Canonical 3DGS 与形变场，损失函数为 $\mathcal{L} = |\hat{I} - I| + \mathcal{L}_{\mathrm{tv}}$（网格总变分正则）。
5. **原文核心指标（RTX 3090）**：
   - **D-NeRF（800×800）**：PSNR **34.05**、SSIM 0.98、LPIPS 0.02、训练 **8 分钟**、**82 FPS**、存储仅 **18 MB**（对比 V4D 33.72 / 6.9 h / 377 MB）。
   - **HyperNeRF vrig（960×540）**：PSNR **25.2**、MS-SSIM 0.845、训练 30 分钟、**34 FPS**、61 MB。
   - **Neu3D（1352×1014，多视角真实）**：PSNR **31.15**、D-SSIM 0.016、LPIPS **0.049**、训练 40 分钟、**30 FPS**、90 MB。

### 2.3 两篇奠基论文系统对比

| 对比维度 | 论文 A（Yang et al., ICLR 2024） | 论文 B（Wu et al., CVPR 2024） |
|---|---|---|
| **表示哲学** | **“加维”**：时空一体 4D 高斯基元，条件切片投影 | **“加场”**：Canonical 3DGS + HexPlane/MLP 形变场 |
| **时变外观** | 4D 球柱谐函数（4DSH）显式建模时变高光/火焰/烟雾 | 仅静态 SH，不随时间改变颜色与不透明度 |
| **拓扑变化处理** | 无固定拓扑先验，支持高斯在时间维生灭与分裂 | 隐含拓扑不变假设，单目下动静耦合与物体出现/消失较难 |
| **多视角真实画质** | Plenoptic Video **32.01 PSNR / 114 FPS**（画质更优） | Neu3D **31.15 PSNR / 30 FPS**（速度远超体素法） |
| **合成单目画质** | D-NeRF **34.09 PSNR** | D-NeRF **34.05 PSNR**（基本持平） |
| **训练耗时与存储** | 默认 30k 迭代；4D 协方差与 4DSH 参数量较大 | **8–40 分钟**完成训练；存储 **18–90 MB**，复杂度 $O(N+F)$ |
| **下游任务友好度** | 无监督光流涌现，时空结构直观 | 天然支持 Canonical↔World 双向 3D 追踪、编辑与场景组合 |
| **工程选型建议** | 适合**多视角稠密采集 + 追求极致画质/体积特效** | 适合**单目/长序列 + 低存储/快速训练 + 追踪与编辑** |

---

## 第三部分：4DGS 全景分类体系、基准数据集与应用（2023–2026）

### 3.1 4DGS 五大表示家族（Taxonomy）

综合 2026 年 11 月最新 4DGS 综述（*A Comprehensive Survey of 4D Gaussian Splatting for Dynamic Scene Reconstruction*），当前 4DGS 方法可按时间建模与推理范式划分为五大家族：

1. **Deformation-based（形变场类）**
   - 代表：**Deformable 3DGS** (CVPR 2024)、**4D-GS** (Wu et al., CVPR 2024)、**Dynamic 3D Gaussians** (Luiten et al., 3DV 2024，逐帧显式追踪 + 物理刚性/等距正则)。
   - 特点：动静解耦、存储经济，但受限于规范空间拓扑假设与形变网络推理开销。
2. **Native 4D-primitive（原生 4D 图元类）**
   - 代表：**4DGS** (Yang et al., ICLR 2024)、**4D-Rotor GS** (Duan et al., SIGGRAPH 2024，采用几何代数四维旋量参数化 4D 旋转，优化更稳定)。
   - 特点：无规范空间假设、表达力强，但静态区域存在 4D 自由度冗余。
3. **Hybrid / Decomposition（动静混合与时空分解类）**
   - 代表：**Spacetime Gaussian Feature Splatting** (Li et al., CVPR 2024，时间不透明度 + 多项式轨迹 + 特征蒸馏)、**Hybrid 3D-4DGS** (2025/2026，迭代将时间不变高斯自适应退化为 3D 高斯，仅对动态区域保留 4D 表示)。
   - 特点：消除静态区域冗余，是当前**画质与效率平衡**的主流工程方向。
4. **Anchor / Streaming & Compression（锚点与流式压缩类）**
   - 核心思路：将 Scaffold-GS 锚点结构、3DGS.zip 压缩谱系、**FCGS** (ICLR 2025) / **ZPressor** (2025) 前馈压缩以及滑窗增量训练迁移至 4D 动态序列，结合率失真优化（$\min \lambda D + R$）解决长视频存储爆炸问题。
5. **Feed-forward / Generalizable 4DGS（前馈与泛化类，2025–2026 最大爆发方向）**
   - 核心范式：摆脱逐场景慢优化，依托冻结的**几何基础模型**（DUSt3R → MonST3R → CUT3R → VGGT → VGGT-Ω）与**稠密长程点追踪**（CoTracker → SpatialTracker → AllTracker → D4RT），单次前向直接回归 4D 高斯参数。
   - 代表工作：**Mono4D** (2026，单目视频单次前向重建 + 时空压缩)、**Feed-Forward 4DGS from Dense Tracks** (2026.11，以稠密 2D 轨迹提升为 3D 轨迹再由前馈网络预测高斯属性)。
   - 单目野外（In-the-wild）优化同源谱系：**Shape of Motion / SoM** (2025)、**MoSca** (2025)、**Marbles** (2024)、**MoDGS** (2025)、**Uncertainty Matters in Dynamic GS** (ICLR 2026)。

### 3.2 五大采集范式与评测基准数据集

| 采集范式 | 代表数据集 | 数据特征 | 主要挑战 |
|---|---|---|---|
| **合成单目环绕** | **D-NeRF** | 8 个合成物体、单目环绕、完美位姿 | 背景简单、单目欠约束、易过拟合 |
| **真实手持单目** | **HyperNeRF**、**NeRF-DS** | 手持真实非刚性动态、镜面反射 | 位姿噪声、动静歧义、视角覆盖窄 |
| **同步多视角阵列** | **Neural 3D Video (Plenoptic Video)**、**Technicolor** | 16–21+ 同步相机、高分辨率自由视角 | 数据量大、跨相机色彩与同步残差 |
| **自动驾驶户外** | **KITTI**、**Waymo**、**nuScenes** | 大尺度动态街景、RGB + LiDAR + 自车位姿 | 尺度巨大、高速运动车辆、长时序存储 |
| **事件相机高速/低光** | **E-4DGS** 基准 | 异步微秒级事件流、HDR、无运动模糊 | 事件-帧对齐、噪声过滤、时间分辨率匹配 |

### 3.3 核心应用场景

- **自动驾驶动态街景闭环仿真**：静动态解耦的街景 4DGS 支持车辆轨迹编辑与新视角重放，成为端到端智驾世界模型的数据闭环资产。
- **单目野外视频转 4D 资产**：通过 SoM / MoSca / Mono4D 将普通手机视频转为自由视角动态场景。
- **4D 内容生成与世界模型（World Models）**：相比隐式视频扩散模型，4DGS 提供几何一致且可交互的显式时空中间表示。
- **可驱动数字人（Avatars）**：结合 SMPL/FLAME 先验实现实时高保真人体与面部表情驱动。
- **动态 SLAM 与医疗内窥镜**：向动态环境建图、具身智能 4D 场景图以及软组织非刚性手术场景延伸。

---

## 第四部分：核心痛点、2026+ 高价值选题与论文精读路线图

### 4.1 五大核心痛点与高价值切入方向

> [!IMPORTANT]
> 领域重心已从“如何让高斯动起来”（2023–2024）转向**“如何免逐场景优化得到鲁棒 4DGS，并压缩为可流式分发、具备物理可交互性的格式”**（2025–2026+）。

| 优先切入方向 | 核心痛点 | 具体研究/实验切入点 |
|---|---|---|
| **1. Hybrid 3D-4DGS × 流式压缩交叉带**（发论文性价比最高） | 长时序存储爆炸、静态区域冗余、流式漂移 | 动静自适应分配 + 锚点率失真优化 + 滑窗增量更新；在 D-NeRF / Plenoptic Video / Technicolor 上同时报告 PSNR、码率（MB）与 FPS |
| **2. 前馈 4DGS 的鲁棒性与不确定性建模** | 依赖 MonST3R / VGGT / AllTracker 先验，运动模糊或弱纹理下误差传播崩溃 | 借鉴 RobustGS 与 Uncertainty Matters (ICLR 2026)，构建不确定性感知前馈 4DGS 或轻量 test-time refinement |
| **3. 物理一致与可交互 4DGS（Physics-aware）** | 当前 4DGS “视觉正确、物理错误”，无碰撞/重力/材质响应 | 结合可微物理引擎（MPM / XPBD）与持久高斯轨迹反演物理参数，实现实时交互仿真 |
| **4. 原生 4D 图元的数值与几何代数优化** | 4D 时间切片数值稳定性、4D 时空致密化策略不完善 | 深入 4D-Rotor / 几何代数参数化、广义核（Universal Beta Splatting 扩展至 4D） |
| **5. 动态 4D SLAM 与端到端语义编辑** | 高斯缺乏原生语义结构，动态环境下跟踪与建图易漂移 | 结合 SplaTAM / Dynamic 3DGS 持久追踪 + 语言特征蒸馏（Spacetime GS 路线），服务机器人与具身智能 |

### 4.2 个性化论文精读路线图（结合仓库现有 3 篇 PDF）

- **阶段 1：吃透 3DGS 基石（1 周）**
  1. 精读仓库本地 [[CS482] 3D Gaussian Splatting 课件](./3D高斯/%5BCS482%5D%203D%20Gaussian%20Splatting%20for%20Real-Time%20Radiance%20Field%20Rendering.pdf) 与原论文 Kerbl et al. (SIGGRAPH 2023)，掌握 EWA 投影、Tile 光栅化与 ADC。
  2. 延伸阅读：Mip-Splatting (CVPR 2024)、2DGS (SIGGRAPH 2024)。
- **阶段 2：掌握 4DGS 两大正交范式（2 周）**
  3. 精读仓库本地 [Wu et al. (CVPR 2024) 4D-GS](./Wu_4D_Gaussian_Splatting_for_Real-Time_Dynamic_Scene_Rendering_CVPR_2024_paper.pdf)（形变场 + HexPlane 路线，推荐优先复现其官方代码）。
  4. 精读仓库本地 [Yang et al. (ICLR 2024) 4DGS](./ICLR-2024-real-time-photorealistic-dynamic-scene-representation-and-rendering-with-4d-gaussian-splatting-Paper-Conference.pdf)（原生 4D 协方差 + 双四元数 + 4DSH 路线），对比两篇论文的表示与实验取舍。
  5. 延伸阅读：Dynamic 3D Gaussians (3DV 2024)、Deformable 3DGS (CVPR 2024)。
- **阶段 3：动静混合、压缩与前沿综述（2 周）**
  6. 阅读 Spacetime Gaussian Feature Splatting (CVPR 2024)、4D-Rotor GS (SIGGRAPH 2024)、Hybrid 3D-4DGS、FCGS (ICLR 2025)。
  7. 串联三篇综述：*A Survey on 3DGS* (ACM CSUR 2026)、*3DGS.zip* (EG 2025 STAR)、*A Comprehensive Survey of 4DGS* (2026.11)。
- **阶段 4：单目野外与前馈基础模型前沿（持续跟进）**
  8. 重点跟进：Shape of Motion (SoM) → MoSca → Uncertainty Matters (ICLR 2026) → **Mono4D (2026)** → **Feed-Forward 4DGS from Dense Tracks (2026.11)**，并熟悉 VGGT / MonST3R / AllTracker 等基础模型接口。
