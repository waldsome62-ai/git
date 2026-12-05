# 04. 头部与面部 Mesh 绑定 3DGS（FLAME/三角网格）

## 方向概述

2023 年底，GaussianAvatars、FlashAvatar、MonoGaussianAvatar 与 Relightable Gaussian Codec Avatars 几乎同时将 3DGS 引入可动画头部化身，确立了「高斯绑定参数化人脸网格」的两条奠基路线：以三角面局部坐标系刚性绑定高斯并学习位移偏移（GaussianAvatars），以及在 FLAME 表面嵌入均匀高斯场并学习空间偏移（FlashAvatar）。2024 年研究重心转向渲染质量、效率与表示混合：MeGA 以 Mesh-Gaussian 混合表征分别建模皮肤与头发，SplatFace 让高斯与可优化 3DMM 表面非刚性联合优化并直接输出网格，HeadStudio 把 FLAME 先验引入文本驱动生成，GraphAvatar 用 GNN 从跟踪网格生成高斯以压缩存储。2025 年，UV/UVD 切空间嵌入成为兼顾 4K 高分辨率与自适应密度控制兼容性的主流方案（TeGA、STAvatar、SynShot），GRMM 将 PCA 网格 3DMM 扩展为带残差的全头高斯形态模型。2026 年，FLAME 网格进一步从「驱动骨架」演变为「结构化操作空间与共享接口」：SpatialAvatar-0 与 MATCH 以 FLAME 绑定表征贯通前馈生成和逐主体精修，KaoLRM 借 LRM 先验做 FLAME 回归与网格耦合 2DGS，ManifoldSplat 在 FLAME 流形内做语言引导编辑，CompHairHead 引入头发笼网格 PBD 物理模拟，GaussianEmoTalker 与 AGORA 则分别探索情感/音频驱动与 GAN 生成式可动画头像。

## 速览总表

| 年份 | 简称与标题 | 来源 | 与Mesh结合方式 | 人体先验/表示 | 链接 |
|---|---|---|---|---|---|
| 2026 | ManifoldSplat: Language-Guided Semantic Shape Editing of 3D Gaussian Head Avatars | arXiv 2026 | 在 FLAME 流形内执行编辑，DeltaRegion CVAE 预测分区域形状增量 | FLAME | [arXiv](https://arxiv.org/abs/2610.03599) |
| 2026 | GaussianEmoTalker: Real-Time Emotional Talking Head Synthesis with Audio-Driven and Blendshape-Based 3D Gaussian Splatting | arXiv 2026 | GaussianBlendshapes 构建中性空间，网格位移线索驱动情感残差形变 | FLAME / Blendshape | [arXiv](https://arxiv.org/abs/2607.00959) |
| 2026 | SpatialAvatar-0: High-Quality 4D Head Avatar with Multi-Stage Reconstruction | arXiv 2026 | FLAME 网格绑定高斯作为前馈生成与逐主体精修的共享表征 | FLAME | [arXiv](https://arxiv.org/abs/2606.15659) |
| 2026 | CompHairHead: One-shot Compositional 3D Head Avatars with Deformable Hair | arXiv 2026 | 光头高斯非刚性配准绑定 FLAME 三角面；头发高斯由笼网格 + PBD 驱动 | FLAME + Hair Cage Mesh | [arXiv](https://arxiv.org/abs/2604.14782) |
| 2026 | MATCH: Feed-forward Gaussian Registration for Head Avatar Creation and Editing | arXiv 2026 | Transformer 在模板网格固定 UV 布局内预测高斯贴图，配准引导注意力 | Template Head Mesh | [arXiv](https://arxiv.org/abs/2603.15811) |
| 2026 | KaoLRM: Repurposing Pre-trained Large Reconstruction Models for Parametric 3D Face Reconstruction | arXiv 2026 | LRM 三平面特征回归 FLAME 参数，网格耦合 2D 高斯建模外观 | FLAME / 2DGS | [arXiv](https://arxiv.org/abs/2601.12736) |
| 2025 | AGORA: Adversarial Generation Of Real-time Animatable 3D Gaussian Head Avatars | ECCV 2026 (Interactive Social Avatars Workshop) | FLAME 条件形变分支预测逐高斯残差；参数化网格合成渲染做双判别器 | FLAME | [arXiv](https://arxiv.org/abs/2512.06438) |
| 2025 | STAvatar: Soft Binding and Temporal Density Control for Monocular 3D Head Avatars Reconstruction | CVPR 2026 | UV 自适应软绑定学习逐高斯特征偏移，兼容自适应密度控制 | FLAME | [arXiv](https://arxiv.org/abs/2511.19854) |
| 2025 | GRMM: Real-Time High-Fidelity Gaussian Morphable Head Model with Learned Residuals | arXiv 2025 | 粗解码器输出 3DMM 顶点级形变，细解码器输出逐高斯残差外观 | Generic 3DMM | [arXiv](https://arxiv.org/abs/2509.02141) |
| 2025 | TeGA: Texture Space Gaussian Avatars for High-Resolution Dynamic Head Modeling | SIGGRAPH 2025 | 3D 高斯嵌入 3DMM 网格连续 UVD 切空间，UVD 形变场驱动 | Mesh-based 3DMM | [arXiv](https://arxiv.org/abs/2505.05672) |
| 2025 | SynShot: Synthetic Prior for Few-Shot Drivable Head Avatar Inversion | arXiv 2025 | 卷积编解码器在 UV 纹理空间输出高斯参数，按部位上采样 | Tracked Mesh (Synthetic Heads) | [arXiv](https://arxiv.org/abs/2501.06903) |
| 2024 | GraphAvatar: Compact Head Avatars with GNN-Generated 3D Gaussians | AAAI 2025 | 几何/外观 GNN 从跟踪网格生成高斯属性 | FLAME (Tracked Mesh) | [arXiv](https://arxiv.org/abs/2412.13983) |
| 2024 | Gaussian Deja-vu: Creating Controllable 3D Gaussian Head-Avatars with Enhanced Generalization and Personalization Abilities | WACV 2025 | 泛化网格先验初始化高斯，表情感知混合图修正 | Generic Mesh / Blendshape | [arXiv](https://arxiv.org/abs/2409.16147) |
| 2024 | ⭐ MeGA: Hybrid Mesh-Gaussian Head Avatar for High-Fidelity Rendering and Head Editing | CVPR 2025 | 增强 FLAME 网格 + UV 位移贴图；头发用 3DGS + MLP 形变场 | FLAME + Hair 3DGS | [arXiv](https://arxiv.org/abs/2404.19026) |
| 2024 | SplatFace: Gaussian Splat Face Reconstruction Leveraging an Optimizable Surface | arXiv 2024 | 高斯与 3DMM 表面 splat-to-surface 非刚性联合对齐，直接输出网格 | Generic 3DMM | [arXiv](https://arxiv.org/abs/2403.18784) |
| 2024 | HeadStudio: Text to Animatable Head Avatars with 3D Gaussian Splatting | ECCV 2024 | 3D 高斯与 FLAME 先验关联，初始化/蒸馏/正则联合优化 | FLAME | [arXiv](https://arxiv.org/abs/2402.06149) |
| 2023 | ⭐ MonoGaussianAvatar: Monocular Gaussian Point-based Head Avatar | arXiv 2023 | 自由高斯点 + 3DMM 参数驱动的高斯形变场（松耦合） | 3DMM (Pose/Expression) | [arXiv](https://arxiv.org/abs/2312.04558) |
| 2023 | ⭐ RGCA: Relightable Gaussian Codec Avatars | CVPR 2024 (Oral) | 3D 高斯几何 + 显式眼球网格模型重光照与视线控制 | Parametric Head Mesh | [arXiv](https://arxiv.org/abs/2312.03704) |
| 2023 | ⭐ GaussianAvatars: Photorealistic Head Avatars with Rigged 3D Gaussians | arXiv 2023 | 三角面局部坐标系绑定高斯 + 显式位移偏移，端到端联合优化 | FLAME | [arXiv](https://arxiv.org/abs/2312.02069) |
| 2023 | ⭐ FlashAvatar: High-fidelity Head Avatar with Efficient Gaussian Embedding | arXiv 2023 | 参数化人脸模型表面嵌入均匀高斯场 + 空间偏移 | FLAME (Parametric Face Model) | [arXiv](https://arxiv.org/abs/2312.02214) |

## 逐篇精要卡片

### ManifoldSplat: ManifoldSplat: Language-Guided Semantic Shape Editing of 3D Gaussian Head Avatars

- **年份/来源**：2026 · arXiv 2026 ｜ **作者**：Antonio Canela, Jordi Sànchez-Riera ｜ **链接**：[arXiv](https://arxiv.org/abs/2610.03599) / [PDF](https://arxiv.org/pdf/2610.03599.pdf) / [Project](https://a-canela.github.io/manifoldsplat/)

**核心贡献**：首个面向单目视频重建的可动画 3DGS 头像的端到端语言引导语义形状编辑框架。不直接在无结构高斯云上优化，而是在结构化的 FLAME 流形内执行编辑，严格保持身份与动画绑定；提出 DeltaRegion 分区域解耦 CVAE 前馈预测形状增量并配合精修阶段恢复视角一致细节。消费级 GPU 上约 90 秒完成重建与编辑、渲染约 800 FPS，在局部提示对齐、几何一致性与身份保持上树立新 SOTA。

**Mesh 结合机制**：以 FLAME 参数化流形作为编辑的「结构化操作空间」——形状增量在流形内由分区域 CVAE 预测后再作用于绑定高斯，而非直接扰动高斯云，从而保证编辑后的头像仍受 FLAME 骨架驱动。

**标签**：`FLAME` `语义编辑` `单目视频` `CVAE` `文本驱动`

### GaussianEmoTalker: GaussianEmoTalker: Real-Time Emotional Talking Head Synthesis with Audio-Driven and Blendshape-Based 3D Gaussian Splatting

- **年份/来源**：2026 · arXiv 2026 ｜ **作者**：Haijie Yang, Zhenyu Zhang, Yixuan Dong, Jianjun Qian, Jian Yang ｜ **链接**：[arXiv](https://arxiv.org/abs/2607.00959) / [PDF](https://arxiv.org/pdf/2607.00959.pdf) / [Project](https://njust-yang.github.io/GaussianEmoTalker.github.io/)

**核心贡献**：音频驱动的实时情感说话人头像合成框架，将情感动画建模为「中性→情感」的残差形变问题。先用 GaussianBlendshapes 构建身份特定的中性说话空间（高保真高斯属性 + 音素同步中性运动），再融合网格位移线索、音频特征、情感类别与强度编码，通过空间-音频-情感注意力模块估计高斯属性偏移，实现表情丰富且时序稳定的实时渲染。

**Mesh 结合机制**：基于混合形状（Blendshape）网格驱动——GaussianBlendshapes 以网格混合形状为基底生成中性高斯属性，情感残差形变以网格位移为几何线索，与音频/情感信号共同调制高斯偏移。

**标签**：`音频驱动` `情感说话人` `GaussianBlendshapes` `实时渲染` `残差形变`

### SpatialAvatar-0: SpatialAvatar-0: High-Quality 4D Head Avatar with Multi-Stage Reconstruction

- **年份/来源**：2026 · arXiv 2026 ｜ **作者**：Yiran Wang, Zeyu Zhang, Yuanming Li, Ziming Wang, Yang Zhao ｜ **链接**：[arXiv](https://arxiv.org/abs/2606.15659) / [PDF](https://arxiv.org/pdf/2606.15659.pdf) / [Project](https://spatialwalk.github.io/SpatialAvatar-0)

**核心贡献**：针对前馈预测器（单一数据集域偏置、硬编码源视角数）与逐主体精修器（300K–600K 迭代、致密化破坏上游布局）无法共享表征的问题，提出建立在「FLAME 网格绑定高斯」共享表征上的 SpatialAvatar-0。前馈生成器采用无参数 K 源均值池化与「单目时序→多视角空间」两阶段训练调度以抵抗身份先验坍缩；精修仅需 10K 次迭代，冻结 FLAME 绑定与高斯数量，用三分量反尖峰正则替代致密化。VFHQ/HDTF 跨域零样本超 GAGAvatar 1.5 dB，SplattingAvatar 基准上以最多 60 倍缩短的调度超 GeoAvatar 1.3 dB。

**Mesh 结合机制**：FLAME 网格绑定作为「共享接口」——前馈生成与逐主体精修两阶段共用同一套 FLAME 绑定的高斯布局，精修阶段显式冻结绑定关系与高斯数量，保证上游布局不被破坏。

**标签**：`FLAME` `前馈生成` `少样本重建` `布局保持精修` `4D头部`

### CompHairHead: One-shot Compositional 3D Head Avatars with Deformable Hair

- **年份/来源**：2026 · arXiv 2026 ｜ **作者**：Yuan Sun, Xuan Wang, WeiLi Zhang, Wenxuan Zhang, Yu Guo, Fei Wang ｜ **链接**：[arXiv](https://arxiv.org/abs/2604.14782) / [PDF](https://arxiv.org/pdf/2604.14782.pdf) / [Project](https://yuansun-xjtu.github.io/CompHairHead.io)

**核心贡献**：从单张图像构建完整 3D 头像的组合式方法，显式解耦头发与面部并采用不同形变范式，解决整体式单样本方法因头发与面部纠缠导致动画中头发动态不真实的问题。借助图像到 3D 提升保留输入图像细粒度纹理，缓解广义模型高频信息丢失；头发引入支持 PBD 模拟的笼结构，在头部运动、重力与惯性下产生物理合理的动态，相比单样本 SOTA 头发行为显著更真实且面部细节保留完整。

**Mesh 结合机制**：双重网格机制——光头 3DGS 通过带先验的非刚性配准绑定到 FLAME 网格，动画时随三角面形变；头发高斯则由笼状网格（cage）驱动，通过 Position-Based Dynamics 模拟实现物理可控的形变。

**标签**：`单图重建` `FLAME` `头发笼网格` `PBD物理模拟` `组合式头像`

### MATCH: Feed-forward Gaussian Registration for Head Avatar Creation and Editing

- **年份/来源**：2026 · arXiv 2026 ｜ **作者**：Malte Prinzler, Paulo Gotardo, Siyu Tang, Timo Bolkart ｜ **链接**：[arXiv](https://arxiv.org/abs/2603.15811) / [PDF](https://arxiv.org/pdf/2603.15811.pdf) / [Project](https://malteprinzler.github.io/projects/match)

**核心贡献**：MATCH（Multi-view Avatars from Topologically Corresponding Heads）提出多视角高斯配准方法，无需耗时的头部跟踪与昂贵的优化，从标定多视角图像中每帧 0.5 秒直接预测拓扑对应的高斯贴图。学到的帧内与跨主体对应关系支持快速个性化头像创建、表情迁移、免优化跟踪、语义编辑与身份插值；在新视角合成、几何配准与头像生成上超越现有方法，头像创建比最近基线快 10 倍。

**Mesh 结合机制**：UV 贴图空间嵌入——Transformer 在模板网格的固定 UV 布局中预测高斯贴图，并提出配准引导注意力块，使每个 UV token 仅关注描绘其对应网格区域的图像 token，以网格拓扑建立跨帧、跨主体对应。

**标签**：`多视角` `前馈配准` `UV空间高斯` `Transformer` `表情迁移`

### KaoLRM: KaoLRM: Repurposing Pre-trained Large Reconstruction Models for Parametric 3D Face Reconstruction

- **年份/来源**：2026 · arXiv 2026 ｜ **作者**：Qingtian Zhu, Xu Cao, Zhixiang Wang, Yinqiang Zheng, Takafumi Taketomi ｜ **链接**：[arXiv](https://arxiv.org/abs/2601.12736) / [PDF](https://arxiv.org/pdf/2601.12736.pdf) / [Code](https://github.com/CyberAgentAILab/KaoLRM)

**核心贡献**：将预训练大型重建模型（LRM）的先验迁移到单视角参数化 3D 人脸重建，解决现有 3DMM 回归器跨视角一致性差的问题。把 LRM 预训练三平面特征投影到 FLAME 参数空间恢复几何，并以与 FLAME 网格紧密耦合的 2D 高斯基元建模外观，将基于 FLAME 的 2DGS 引入 LRM 渲染管线。丰富 3D 先验使 FLAME 回归器具备 3D 结构感知，在自遮挡与多样视角下仍精确、鲁棒且跨视角一致。

**Mesh 结合机制**：隐式-显式混合——LRM 三平面（隐式）特征回归 FLAME 参数，FLAME 网格再作为 2D 高斯基元的锚定载体，高斯与网格紧密耦合建模外观，端到端可微训练。

**标签**：`FLAME` `2DGS` `LRM` `单图人脸重建` `跨视角一致`

### AGORA: AGORA: Adversarial Generation Of Real-time Animatable 3D Gaussian Head Avatars

- **年份/来源**：2025 · ECCV 2026 (Interactive Social Avatars Workshop) ｜ **作者**：Ramazan Fazylov, Sergey Zagoruyko, Aleksandr Parkin, Stamatis Lefkimmiatis, Ivan Laptev ｜ **链接**：[arXiv](https://arxiv.org/abs/2512.06438) / [PDF](https://arxiv.org/pdf/2512.06438.pdf) / [Project](https://ramazan793.github.io/AGORA/)

**核心贡献**：将 3DGS 扩展进 GAN 框架以生成可动画头像，弥补 NeRF 渲染慢/动态不一致与 3DGS 多局限于静态头像生成的空白。核心是轻量 FLAME 条件形变分支预测逐高斯残差，实现保身份的细粒度表情控制；身份分支以空间形状条件化保身份，双判别器利用参数化网格的合成渲染保证表情保真。表情精度超越 NeRF-based SOTA，单 GPU 250 FPS，并首次演示纯 CPU 推理（约 9 FPS）的可动画 3DGS 头像合成。

**Mesh 结合机制**：FLAME 条件驱动——生成器以 FLAME 表情参数为条件，由形变分支预测逐高斯残差；训练时渲染参数化网格的合成图像作为额外判别信号，约束高斯头像与网格表情一致。

**标签**：`FLAME` `GAN生成` `可控表情` `实时推理` `CPU推理`

### STAvatar: STAvatar: Soft Binding and Temporal Density Control for Monocular 3D Head Avatars Reconstruction

- **年份/来源**：2025 · CVPR 2026 ｜ **作者**：Jiankuo Zhao, Xiangyu Zhu, Zidu Wang, Zhen Lei ｜ **链接**：[arXiv](https://arxiv.org/abs/2511.19854) / [PDF](https://arxiv.org/pdf/2511.19854.pdf) / [Project](https://jiankuozhao.github.io/STAvatar/)

**核心贡献**：指出现有方法将高斯绑定到网格三角面并仅靠 LBS 形变导致运动僵硬、表现力不足，且缺乏处理口腔、眼睑等频繁遮挡区域的策略。提出 (1) UV 自适应软绑定框架，结合图像与几何先验在 UV 空间学习逐高斯特征偏移，支持动态重采样从而完全兼容自适应密度控制；(2) 时序 ADC 策略，聚类结构相似帧以更有针对性地计算致密化准则，并引入融合感知误差作为克隆准则联合捕捉几何与纹理差异。在四个基准上取得 SOTA，尤其在细粒度细节与遮挡区域重建上表现突出。

**Mesh 结合机制**：UV 贴图空间软绑定——高斯以网格 UV 坐标为锚，不再硬绑定三角面，通过可学习的 UV 特征偏移实现「软」绑定并支持重采样致密化，突破传统三角面绑定与 ADC 不兼容的限制。

**标签**：`FLAME` `UV软绑定` `自适应密度控制` `单目视频` `CVPR 2026`

### GRMM: GRMM: Real-Time High-Fidelity Gaussian Morphable Head Model with Learned Residuals

- **年份/来源**：2025 · arXiv 2025 ｜ **作者**：Mohit Mendiratta, Mayur Deshmukh, Kartik Teotia, Vladislav Golyanik, Adam Kortylewski, Christian Theobalt ｜ **链接**：[arXiv](https://arxiv.org/abs/2509.02141) / [PDF](https://arxiv.org/pdf/2509.02141.pdf) / [Project](https://mohitm1994.github.io/GRMM/)

**核心贡献**：首个全头高斯 3D 形态模型，在基础 3DMM 之上增加残差几何与残差外观组件，恢复皱纹、细皮肤纹理、发际线变化等高频细节，同时通过低维可解释参数（身份形状、表情）实现解耦控制。粗解码器产生顶点级网格形变，细解码器表示逐高斯外观，轻量 CNN 精修光栅化图像，保持 75 FPS 实时渲染。发布 EXPRESS-50 数据集（50 身份 × 60 对齐表情），在单目 3D 人脸重建、新视角合成与表情迁移上超越 SOTA。

**Mesh 结合机制**：分层 3DMM-高斯混合——粗层由 3DMM 解码器产生顶点级网格形变，细层在高斯上学习残差外观/几何，高斯依附于变形后的 3DMM 网格，形成「网格形变 + 高斯残差」两级表征。

**标签**：`3DMM` `全头高斯` `残差学习` `EXPRESS-50` `实时渲染`

### TeGA: TeGA: Texture Space Gaussian Avatars for High-Resolution Dynamic Head Modeling

- **年份/来源**：2025 · SIGGRAPH 2025 ｜ **作者**：Gengyan Li, Paulo Gotardo, Timo Bolkart, Stephan Garbin, Kripasindhu Sarkar, Abhimitra Meka, Alexandros Lattas, Thabo Beeler ｜ **链接**：[arXiv](https://arxiv.org/abs/2505.05672) / [PDF](https://arxiv.org/pdf/2505.05672.pdf) / [Project](https://syntec-research.github.io/UVGA/)

**核心贡献**：针对可动画模型因运动估计不准导致的细节损失及显存限制高斯数量的问题，提出支持 4K 分辨率渲染的高细节 3D 头部模型，大幅增加高斯数量与建模质量。3D 高斯嵌入网格 3DMM 的连续 UVD 切线空间使致密化在最需要处更有效；新颖 UVD 形变场对高斯做形变以捕捉细微局部运动与皮肤皱纹等瞬态高频特征。核心贡献是可形变高斯编码与整体拟合流程，在捕捉面部运动的同时保留外观细节。

**Mesh 结合机制**：UVD 切线空间嵌入——以网格 3DMM 作为粗形变层，高斯在网格的连续 UVD（UV + 深度）切线空间中参数化并由此获得形变，致密化亦在切线空间内进行。

**标签**：`3DMM` `UVD切线空间` `4K分辨率` `多视角视频` `SIGGRAPH 2025`

### SynShot: Synthetic Prior for Few-Shot Drivable Head Avatar Inversion

- **年份/来源**：2025 · arXiv 2025 ｜ **作者**：Wojciech Zielonka, Stephan J. Garbin, Alexandros Lattas, George Kopanas, Paulo Gotardo, Thabo Beeler, Justus Thies, Timo Bolkart ｜ **链接**：[arXiv](https://arxiv.org/abs/2501.06903) / [PDF](https://arxiv.org/pdf/2501.06903.pdf) / [Project](https://zielon.github.io/synshot/)

**核心贡献**：基于合成先验的可驱动头像少样本反演方法 SynShot，应对真实配对数据稀缺、隐私法规限制与单目模型泛化差三大挑战。从大规模合成头部数据（多样身份、表情、视角）学习先验模型，再用少量输入图像微调弥合域差距，使照片级真实头像泛化到新表情与新视角。相比 SOTA 单目与 GAN 方法显著提升新视角与表情合成。

**Mesh 结合机制**：UV 纹理空间嵌入——头像以 3DGS 建模，卷积编解码器在参数化网格的 UV 纹理空间输出高斯参数，并支持按部位（皮肤 vs 头发）显式控制上采样图元数量。

**标签**：`合成先验` `少样本` `UV空间高斯` `单目视频` `域适应`

### GraphAvatar: GraphAvatar: Compact Head Avatars with GNN-Generated 3D Gaussians

- **年份/来源**：2024 · AAAI 2025 ｜ **作者**：Xiaobao Wei, Peng Chen, Ming Lu, Hui Chen, Feng Tian ｜ **链接**：[arXiv](https://arxiv.org/abs/2412.13983) / [PDF](https://arxiv.org/pdf/2412.13983.pdf) / [Code](https://github.com/ucwxb/GraphAvatar)

**核心贡献**：利用 GNN 为头像生成 3D 高斯：训练几何 GNN 与外观 GNN 从跟踪网格生成 3D 高斯属性，只需存储 GNN 模型而非高斯，存储开销降至约 10MB。提出图引导优化模块在训练中精修人脸跟踪参数以降低跟踪误差影响；引入 3D 感知增强器后处理提升渲染质量。在视觉保真度与存储消耗上超越现有方法，消融研究揭示渲染质量与模型大小的权衡。

**Mesh 结合机制**：网格作为生成源——以跟踪得到的人脸网格（顶点及连接关系）构建图，几何 GNN 与外观 GNN 在图上生成绑定于网格顶点的高斯属性，网格拓扑即图拓扑。

**标签**：`GNN` `跟踪网格` `存储压缩` `单目视频` `AAAI 2025`

### Gaussian Deja-vu: Gaussian Deja-vu: Creating Controllable 3D Gaussian Head-Avatars with Enhanced Generalization and Personalization Abilities

- **年份/来源**：2024 · WACV 2025 ｜ **作者**：Peizhi Yan, Rabab Ward, Qiang Tang, Shan Du ｜ **链接**：[arXiv](https://arxiv.org/abs/2409.16147) / [PDF](https://arxiv.org/pdf/2409.16147.pdf)

**核心贡献**：为缩短可控 3DGS 头像通常需数十分钟到数小时的创建时间，提出「先泛化后个性化」框架。泛化模型在大规模 2D（合成与真实）图像数据集上训练，提供良好初始化的 3D 高斯头部；随后用单目视频精修得到个性化头像。个性化阶段提出可学习的表情感知修正混合图（rectification blendmaps）校正初始高斯，无需依赖神经网络即可快速收敛。照片级真实质量超越 SOTA 3DGS 头像，训练时间降至现有方法四分之一以下，数分钟完成创建。

**Mesh 结合机制**：基于混合形状（blendshape）的修正——以泛化先验给出的网格对齐高斯头部为初始化，用与表情混合形状关联的可学习混合图对高斯做逐区域修正，实现快速个性化。

**标签**：`泛化+个性化` `混合图` `快速重建` `单目视频` `WACV 2025`

### ⭐ MeGA: MeGA: Hybrid Mesh-Gaussian Head Avatar for High-Fidelity Rendering and Head Editing

- **年份/来源**：2024 · CVPR 2025 ｜ **作者**：Cong Wang, Di Kang, He-Yi Sun, Shen-Han Qian, Zi-Xuan Wang, Linchao Bao, Song-Hai Zhang ｜ **链接**：[arXiv](https://arxiv.org/abs/2404.19026) / [PDF](https://arxiv.org/pdf/2404.19026.pdf) / [Project](https://conallwang.github.io/MeGA_Pages/)

**核心贡献**：提出混合 Mesh-Gaussian 头部头像 MeGA，针对单一表示难以同时高质量渲染皮肤、头发等特性迥异组件的问题，为不同组件选择更合适的表示。面部采用增强 FLAME 网格并预测 UV 位移贴图提供逐顶点偏移以改善个性化几何细节，通过延迟神经渲染获取面部颜色并将神经纹理解耦为三部分；头发先用 3DGS 构建静态规范头发，再以刚性变换与 MLP 形变场处理动态表情，并配合遮挡感知融合。在 NeRSemble 上超越 SOTA，天然支持发型更换与纹理编辑等下游任务。

**Mesh 结合机制**：Mesh-Gaussian 混合表征——面部由 FLAME 网格（+ UV 位移贴图逐顶点偏移）承担几何与渲染，头发由规范空间 3D 高斯承担；两者通过遮挡感知融合统一渲染，网格负责精细面部几何，高斯负责拓扑复杂的发丝。

**标签**：`FLAME` `混合表征` `UV位移贴图` `延迟神经渲染` `CVPR 2025`

### SplatFace: SplatFace: Gaussian Splat Face Reconstruction Leveraging an Optimizable Surface

- **年份/来源**：2024 · arXiv 2024 ｜ **作者**：Jiahao Luo, Jing Liu, James Davis ｜ **链接**：[arXiv](https://arxiv.org/abs/2403.18784) / [PDF](https://arxiv.org/pdf/2403.18784.pdf)

**核心贡献**：不依赖精确预定几何的 3D 人脸高斯泼溅重建框架，同时交付高质量新视角渲染与精确 3D 网格重建。引入通用 3DMM 提供表面几何结构使有限输入图像下的重建成为可能；提出联合优化策略通过协同的非刚性对齐同时精修高斯与形态模型表面；提出考虑高斯位置与协方差的 splat-to-surface 距离度量改善对齐，并利用表面信息设计世界空间致密化。新视角合成与其他高斯方法相当，输出人脸网格几何精度可与其他 3D 重建方法竞争。

**Mesh 结合机制**：可优化 3DMM 表面与高斯双向对齐——高斯与网格表面通过 splat-to-surface 度量做非刚性联合优化，网格既为高斯提供结构与致密化参考，又作为最终输出的 3D 人脸网格。

**标签**：`3DMM` `联合优化` `网格输出` `稀疏输入` `Splat-to-Surface`

### HeadStudio: HeadStudio: Text to Animatable Head Avatars with 3D Gaussian Splatting

- **年份/来源**：2024 · ECCV 2024 ｜ **作者**：Zhenglin Zhou, Fan Ma, Hehe Fan, Zongxin Yang, Yi Yang ｜ **链接**：[arXiv](https://arxiv.org/abs/2402.06149) / [PDF](https://arxiv.org/pdf/2402.06149.pdf) / [Code](https://github.com/ZhenglinZhou/HeadStudio)

**核心贡献**：利用 3DGS 从文本提示生成真实可动画头部头像，克服 FLAME 难以表现细致纹理与几何、高质量静态 3D 表示难以用动态先验语义驱动的矛盾。将 3D 高斯与可动画头部先验模型关联，使高质量 3D 表示上的语义动画成为可能，并从初始化、蒸馏与正则化三方面增强优化以联合学习形状、纹理与动画。头像可实时（≥40 FPS）渲染 1024 分辨率新视角，并能被真实语音与视频平滑驱动。

**Mesh 结合机制**：FLAME 先验驱动——3D 高斯与 FLAME 可动画头部先验模型绑定，借助 FLAME 的语义参数（表情/姿态）驱动高斯形变，文本到 3D 的蒸馏优化在 FLAME 绑定约束下进行。

**标签**：`文本生成` `FLAME` `SDS蒸馏` `可动画头像` `ECCV 2024`

### ⭐ MonoGaussianAvatar: MonoGaussianAvatar: Monocular Gaussian Point-based Head Avatar

- **年份/来源**：2023 · arXiv 2023 ｜ **作者**：Yufan Chen, Lizhen Wang, Qijing Li, Hongjiang Xiao, Shengping Zhang, Hongxun Yao, Yebin Liu ｜ **链接**：[arXiv](https://arxiv.org/abs/2312.04558) / [PDF](https://arxiv.org/pdf/2312.04558.pdf) / [Project](https://yufan1012.github.io/MonoGaussianAvatar)

**核心贡献**：将 3D 高斯点表示与高斯形变场结合，从单目人像视频学习显式头部头像，突破 3DMM 固定拓扑、点云训练负担重、隐式表示形变不灵活且渲染低效的限制。头像由形状可自适应的高斯点定义，拓扑灵活；高斯点随与目标姿态、表情对齐的高斯形变场移动实现高效形变，并凭借可控形状、大小、颜色与不透明度实现高效训练与渲染，取得 SOTA。

**Mesh 结合机制**：3DMM 参数驱动的松耦合——不将高斯绑定到网格面片，而是以跟踪得到的姿态/表情参数驱动高斯形变场，高斯点在规范空间自由分布，突破固定拓扑限制。

**标签**：`高斯点云` `形变场` `单目视频` `灵活拓扑`

### ⭐ RGCA: Relightable Gaussian Codec Avatars

- **年份/来源**：2023 · CVPR 2024 (Oral) ｜ **作者**：Shunsuke Saito, Gabriel Schwartz, Tomas Simon, Junxuan Li, Giljoo Nam ｜ **链接**：[arXiv](https://arxiv.org/abs/2312.03704) / [PDF](https://arxiv.org/pdf/2312.03704.pdf) / [Project](https://shunsukesaito.github.io/rgca/)

**核心贡献**：构建可动画、可生成新表情的高保真可重光照头部头像。基于 3D 高斯的几何模型在动态面部序列上捕捉发丝、毛孔等 3D 一致的亚毫米细节；为统一支持眼睛、皮肤、头发等多样材质，提出基于可学习辐射传输的可重光照外观模型，结合全局光照感知球谐函数处理漫反射，用球面高斯实现全频反射的实时重光照，可高效在点光源与连续光照下重照。进一步引入可重光照显式眼球模型提升眼部反射保真度并支持显式视线控制，在消费级 VR 头显上演示实时重光照。

**Mesh 结合机制**：显式眼球网格 + 高斯几何——头发、皮肤等由 3D 高斯建模以捕捉亚毫米细节，眼睛引入显式参数化眼球网格模型以实现精确视线控制与眼部反射重光照，体现「网格负责刚性可控部件、高斯负责细节」的分工。

**标签**：`重光照` `显式眼球网格` `亚毫米细节` `实时渲染` `CVPR 2024 Oral`

### ⭐ GaussianAvatars: GaussianAvatars: Photorealistic Head Avatars with Rigged 3D Gaussians

- **年份/来源**：2023 · arXiv 2023 ｜ **作者**：Shenhan Qian, Tobias Kirschstein, Liam Schoneveld, Davide Davoli, Simon Giebenhain, Matthias Nießner ｜ **链接**：[arXiv](https://arxiv.org/abs/2312.02069) / [PDF](https://arxiv.org/pdf/2312.02069.pdf) / [Project](https://shenhanqian.github.io/gaussian-avatars)

**核心贡献**：创建在表情、姿态与视角上完全可控的照片级真实头部头像。核心思想是将 3D 高斯溅射绑定（rig）到参数化形态人脸模型的动态 3D 表示，既实现照片级真实渲染，又可通过底层参数化模型精确动画控制（如从驱动序列做表情迁移或手动修改参数）。每个溅射由一个三角面的局部坐标系参数化并优化显式位移偏移以获得更精确几何，重建时端到端联合优化形态模型参数与高斯参数；在驱动视频重演等挑战性场景中显著超越现有工作。

**Mesh 结合机制**：三角面局部坐标系绑定（奠基性方案）——每个高斯在所属 FLAME 三角面的局部标架中参数化，网格形变时高斯随面片运动，并附加学习的显式位移偏移补偿几何误差，实现「网格驱动、高斯渲染」。

**标签**：`FLAME` `三角面绑定` `表情迁移` `单目视频` `刚性绑定`

### ⭐ FlashAvatar: FlashAvatar: High-fidelity Head Avatar with Efficient Gaussian Embedding

- **年份/来源**：2023 · arXiv 2023 ｜ **作者**：Jun Xiang, Xuan Gao, Yudong Guo, Juyong Zhang ｜ **链接**：[arXiv](https://arxiv.org/abs/2312.02214) / [PDF](https://arxiv.org/pdf/2312.02214.pdf) / [Project](https://ustc3dv.github.io/FlashAvatar/)

**核心贡献**：新颖轻量的 3D 可动画头像表示，可从短单目视频序列在数分钟内重建数字头像，并在消费级 GPU 上以 300 FPS 渲染高保真照片级真实图像。在参数化人脸模型表面维护均匀 3D 高斯场，学习额外空间偏移建模非表面区域与细微面部细节；充分利用几何先验可捕捉高频面部细节并保留夸张表情，合理初始化有助于减少高斯数量实现超快渲染。视觉质量与个性化细节超越现有工作，渲染速度快近一个数量级。

**Mesh 结合机制**：网格表面嵌入——高斯场均匀采样于参数化人脸模型（FLAME）表面并随网格形变，额外学习空间偏移以覆盖头发等非表面区域与皱纹等细节，兼顾几何先验与拓扑灵活性。

**标签**：`参数化人脸模型` `表面嵌入` `单目视频` `300FPS` `轻量级`
