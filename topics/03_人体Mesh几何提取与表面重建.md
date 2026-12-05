# 03. 人体 Mesh 几何提取、表面重建与高保真表征

## 方向概述

2023 年以来，3D Gaussian Splatting 凭借"显式-隐式混合"表征与实时渲染能力迅速进入人体建模领域：早期工作 GAvatar 以位姿驱动基元承载高斯并用 SDF 隐式网格学习正则化几何、提取纹理网格，GPS-Gaussian 则以像素级泛化高斯回归实现无需逐对象优化的人体新视角合成。2024 年研究重心转向"网格 × 高斯"的混合架构——HAHA 以 SMPL-X 纹理网格为底、仅在头发与衣物处补充高斯，RMAvatar 与 MeshAvatar 分别探索"高斯嵌入三角面片"与"从 SDF 场提取显式三角网格 + PBR"两条路线，ST-2DGS 与 MOSS 则用 2D 高斯表面约束和运动学驱动的体表高斯分裂提升动态/穿衣人体的几何质量。2025 年 2DGS 成为主流表面表征：2DGS-Avatar 以盘状高斯替代 3D 高斯获得更干净的体表，FMGS-Avatar 进一步把 2D 高斯绑定到模板网格面片并蒸馏 Sapiens 等基础模型先验以弥补单目信息不足。2026 年的 HumanSplatHMR 开始"闭环"：将 HMR 网格位姿参数与高斯化身联合优化，通过可微渲染反向精化人体网格几何，标志着该方向从"网格作先验"向"网格与高斯互相精化"的演进。

## 速览总表

| 年份 | 简称与标题 | 来源 | 与Mesh结合方式 | 人体先验/表示 | 链接 |
|---|---|---|---|---|---|
| 2026 | ⭐ **HumanSplatHMR** — HumanSplatHMR: Closing the Loop Between Human Mesh Recovery and Gaussian Splatting Avatar | arXiv 2026 | HMR 网格位姿经可微渲染闭环精化 | SMPL 系 HMR 网格 | [arXiv](https://arxiv.org/abs/2605.02784) |
| 2025 | ⭐ **FMGS-Avatar** — FMGS-Avatar: Mesh-Guided 2D Gaussian Splatting with Foundation Model Priors for 3D Monocular Avatar Reconstruction | arXiv 2025 | 2DGS 基元绑定模板网格面片 | Template Mesh + 基础模型先验 | [arXiv](https://arxiv.org/abs/2509.14739) |
| 2025 | ⭐ **2DGS-Avatar** — 2DGS-Avatar: Animatable High-fidelity Clothed Avatar via 2D Gaussian Splatting | arXiv 2025 | 2D 盘状高斯贴合体表、姿态驱动 | 姿态驱动参数化人体 | [arXiv](https://arxiv.org/abs/2503.02452) |
| 2025 | **RMAvatar** — RMAvatar: Photorealistic Human Avatar Reconstruction from Monocular Video Based on Rectified Mesh-embedded Gaussians | arXiv 2025 | 高斯嵌入三角面片 + 位姿相关校正 | 显式人体网格（LBS） | [arXiv](https://arxiv.org/abs/2501.07104) |
| 2024 | **ST-2DGS** — Space-time 2D Gaussian Splatting for Accurate Surface Reconstruction under Complex Dynamic Scenes | arXiv 2024 | 2DGS 深度/法线正则约束表面重建 | Generic（动态场景人体） | [arXiv](https://arxiv.org/abs/2409.18852) |
| 2024 | ⭐ **MeshAvatar** — MeshAvatar: Learning High-quality Triangular Human Avatars from Multi-view Videos | arXiv 2024 | SDF 隐式场提取显式三角网格 | 参数化人体（位姿驱动） | [arXiv](https://arxiv.org/abs/2407.08414) |
| 2024 | **MOSS** — MOSS: Motion-based 3D Clothed Human Synthesis from Monocular Video | arXiv 2024 | 运动学分布驱动体表高斯分裂 | 运动学先验（人体骨架） | [arXiv](https://arxiv.org/abs/2405.12806) |
| 2024 | ⭐ **HAHA** — HAHA: Highly Articulated Gaussian Human Avatars with Textured Mesh Prior | arXiv 2024 | SMPL-X 纹理网格 + 局部高斯混合 | SMPL-X | [arXiv](https://arxiv.org/abs/2404.01053) |
| 2023 | ⭐ **GAvatar** — GAvatar: Animatable 3D Gaussian Avatars with Implicit Mesh Learning | CVPR 2024 | SDF 隐式网格学习正则化高斯并提取网格 | 位姿驱动基元（Generic） | [arXiv](https://arxiv.org/abs/2312.11461) |
| 2023 | ⭐ **GPS-Gaussian** — GPS-Gaussian: Generalizable Pixel-wise 3D Gaussian Splatting for Real-time Human Novel View Synthesis | CVPR 2024 (Highlight) | 无显式网格；像素级高斯 + 深度提升 | Generic（人体扫描数据） | [arXiv](https://arxiv.org/abs/2312.02155) |

## 逐篇精要卡片

### ⭐ HumanSplatHMR: HumanSplatHMR: Closing the Loop Between Human Mesh Recovery and Gaussian Splatting Avatar

- 年份 / 来源：2026 · arXiv 2026
- 作者：Yeheng Zong（第一作者），Pou-Chun Kung, Yike Pan, Seth Isaacson, Yizhou Chen, Ram Vasudevan, Katherine A. Skinner
- 链接：[arXiv](https://arxiv.org/abs/2605.02784) / [PDF](https://arxiv.org/pdf/2605.02784.pdf) / [Project](https://scottyehengz.github.io/HumanSplat/)

**核心贡献**：指出 ViT 类 HMR 方法易过拟合 2D 视图、而 NeRF/3DGS 化身将位姿与外观解耦导致新位姿泛化受限；提出 HumanSplatHMR 联合优化框架，在学习高保真化身的同时，将光度、分割与深度损失经可微渲染器反向传播至位姿参数与全局位置，实现几何位姿估计与可微渲染的闭环。仅依赖现成 HMR 估计器的网格估计（无需动捕或离线位姿精修），即可随时间持续精化全局 3D 位姿，在位姿恢复与新视角/新位姿渲染上均优于解耦式基线。

**Mesh 结合机制**：以 HMR 估计器输出的参数化人体网格（SMPL 系）作为化身的几何骨架与变形先验，但不止于此——通过可微渲染器将图像级损失回传至网格位姿参数与全局平移，使网格几何与高斯外观联合精化（Mesh 位姿 ↔ 高斯渲染闭环）。

**标签**：`HMR` `可微渲染` `SMPL` `位姿精化` `单目视频`

### ⭐ FMGS-Avatar: FMGS-Avatar: Mesh-Guided 2D Gaussian Splatting with Foundation Model Priors for 3D Monocular Avatar Reconstruction

- 年份 / 来源：2025 · arXiv 2025
- 作者：Jinlong Fan（第一作者），Bingyu Hu, Xingguang Li, Yuxiang Yang, Jing Zhang
- 链接：[arXiv](https://arxiv.org/abs/2509.14739) / [PDF](https://arxiv.org/pdf/2509.14739.pdf)

**核心贡献**：针对自由形态 3D 高斯导致表面细节丢失、单目视频几何信息稀缺两大问题，提出 Mesh-Guided 2D Gaussian Splatting——将 2D 高斯基元直接附着于模板网格面片并约束其位置、旋转与运动，获得更强的表面对齐与几何细节保持；同时引入 Sapiens 等基础模型的多模态先验，并设计带选择性梯度隔离的协同训练策略，化解不同模态损失因参数敏感度差异而产生的优化冲突。在几何精度与外观保真度上显著优于现有方法，共享规范空间中的先验蒸馏还带来了视角与时间一致的新视角/新位姿渲染。

**Mesh 结合机制**：2DGS 基元与模板网格面片显式绑定（面片局部约束的位置/旋转/运动），网格提供结构化表面先验，2D 高斯提供贴合表面的高保真渲染，属于"模板 Mesh 面片绑定 2DGS"混合表征。

**标签**：`2DGS` `模板网格面片绑定` `基础模型先验` `单目视频` `梯度隔离`

### ⭐ 2DGS-Avatar: 2DGS-Avatar: Animatable High-fidelity Clothed Avatar via 2D Gaussian Splatting

- 年份 / 来源：2025 · arXiv 2025（arXiv 备注栏注：ICVRV 2024）
- 作者：Qipeng Yan（第一作者），Mingyang Sun, Lihua Zhang
- 链接：[arXiv](https://arxiv.org/abs/2503.02452) / [PDF](https://arxiv.org/pdf/2503.02452.pdf)

**核心贡献**：以 2D Gaussian Splatting（2DGS）替代 3DGS 构建可动画的穿衣人体化身，在保留 3DGS 快速训练与实时渲染优势的同时，利用 2D 盘状高斯的表面一致性缓解 3DGS 几何不准带来的伪影，捕捉细致、动态、照片级真实的外观。在 AvatarRex 与 THuman4.0 数据集上定性与定量均表现优异。

**Mesh 结合机制**：由人体姿态参数驱动的可动画 2D 高斯化身，2D 盘状高斯天然贴合人体表面随姿态形变，以表面贴合的盘状高斯替代体积感 3D 高斯，间接获得更准确的体表几何。

**标签**：`2DGS` `穿衣人体` `实时渲染` `单目视频` `姿态驱动`

### RMAvatar: RMAvatar: Photorealistic Human Avatar Reconstruction from Monocular Video Based on Rectified Mesh-embedded Gaussians

- 年份 / 来源：2025 · arXiv 2025（arXiv 备注栏注：CVM 2025）
- 作者：Sen Peng（第一作者），Weixing Xie, Zilong Wang, Xiaohu Guo, Zhonggui Chen, Baorong Yang, Xiao Dong
- 链接：[arXiv](https://arxiv.org/abs/2501.07104) / [PDF](https://arxiv.org/pdf/2501.07104.pdf) / [Project](https://rm-avatar.github.io)

**核心贡献**：提出嵌入网格的高斯化身表示，以显式网格几何承载人体运动与形状、以高斯泼溅承载隐式外观渲染；包含高斯初始化与高斯校正两个模块：前者将高斯嵌入三角面片并由网格控制运动，保证低频运动与表面变形；后者针对 LBS 难以刻画复杂非刚性形变的局限，学习位姿相关的细粒度非刚性校正。在公开数据集上渲染质量与定量指标均达到 SOTA。

**Mesh 结合机制**：高斯直接嵌入三角面片、随网格 LBS 运动而变形（mesh-embedded Gaussians），并叠加位姿相关的高斯校正模块补充非刚性细节。

**标签**：`网格嵌入高斯` `LBS` `非刚性形变` `单目视频` `三角面片`

### ST-2DGS: Space-time 2D Gaussian Splatting for Accurate Surface Reconstruction under Complex Dynamic Scenes

- 年份 / 来源：2024 · arXiv 2024
- 作者：Shuo Wang（第一作者），Binbin Huang, Ruoyu Wang, Shenghua Gao
- 链接：[arXiv](https://arxiv.org/abs/2409.18852) / [PDF](https://arxiv.org/pdf/2409.18852.pdf) / [Project](https://tb2-sy.github.io/st-2dgs/)

**核心贡献**：面向多人活动、人物交互等真实复杂动态场景，提出时空 2D 高斯泼溅：在规范空间学习 2D 高斯并对其形变，同时引入深度与法线正则约束高斯圆盘贴合物体表面以提升动态几何质量；针对遮挡问题提出组合式不透明度形变策略，改善被遮挡区域的表面恢复。在稀疏视角真实视频与单目动态数据集上，细节表面重建优于 SOTA。

**Mesh 结合机制**：不依赖参数化人体网格；以规范空间 2D 高斯 + 形变 + 深度/法线正则实现贴合表面的动态场景表示，面向表面重建（2DGS 表面表示便于后续网格提取），人体作为动态场景中的一般对象处理。

**标签**：`2DGS` `动态场景` `表面重建` `深度法线正则` `多人交互`

### ⭐ MeshAvatar: MeshAvatar: Learning High-quality Triangular Human Avatars from Multi-view Videos

- 年份 / 来源：2024 · arXiv 2024
- 作者：Yushuo Chen（第一作者），Zerong Zheng, Zhe Li, Chao Xu, Yebin Liu
- 链接：[arXiv](https://arxiv.org/abs/2407.08414) / [PDF](https://arxiv.org/pdf/2407.08414.pdf) / [Project](https://shad0wta9.github.io/meshavatar-page/)

**核心贡献**：跳出 NeRF 化身与传统图形管线不兼容、难以编辑的局限，以从隐式 SDF 场提取的显式三角网格表示化身，并配合以位姿为条件的隐式材质场；基于该三角化身表示引入物理渲染（PBR）实现几何与纹理的精确分解。采用 2D UNet 作为骨干并引入伪法线真值作为额外监督以提升几何与外观细节，所学三角化身天然支持编辑、操作与重光照。

**Mesh 结合机制**：隐式 SDF 场 → 提取显式三角网格，几何以网格承载、外观由隐式材质场承载，是"隐式 SDF + 显式 Mesh"混合表征（非高斯路线，作为 Mesh 几何提取的对照工作收录）。

**标签**：`三角网格化身` `SDF` `物理渲染` `多视角视频` `重光照`

### MOSS: MOSS: Motion-based 3D Clothed Human Synthesis from Monocular Video

- 年份 / 来源：2024 · arXiv 2024
- 作者：Hongsheng Wang（第一作者），Xiang Cai, Xi Sun, Jinhong Yue, Zhanyun Tang, Shengyu Zhang, Feng Lin, Fei Wu
- 链接：[arXiv](https://arxiv.org/abs/2405.12806) / [PDF](https://arxiv.org/pdf/2405.12806.pdf) / [Project](https://wanghongsheng01.github.io/MOSS/)

**核心贡献**：针对单视角穿衣人体重建中服装形变缺乏全局运动约束的问题，提出运动感知的高斯分裂框架 MOSS：运动学高斯定位泼溅（KGAS）利用矩阵 Fisher 分布将全局运动传播至人体表面，以分布的密度与旋转因子显式控制高斯，提升重建表面真实性；表面形变检测器（UID）在 KGAS 基础上识别显著表面并执行几何重建以补偿单视角局部遮挡。相较 Human NeRF 与 Gaussian Splatting 基线，LPIPS* 分别改善 33.94% 与 16.75%。

**Mesh 结合机制**：以人体表面为载体进行运动感知的高斯分裂，运动学分布约束高斯在体表的位置与朝向，使高斯分布贴合人体/服装表面；遮挡区域通过几何重建补全表面。

**标签**：`穿衣人体` `运动学先验` `高斯分裂` `单目视频` `遮挡补全`

### ⭐ HAHA: HAHA: Highly Articulated Gaussian Human Avatars with Textured Mesh Prior

- 年份 / 来源：2024 · arXiv 2024
- 作者：David Svitov（第一作者），Pietro Morerio, Lourdes Agapito, Alessio Del Bue
- 链接：[arXiv](https://arxiv.org/abs/2404.01053) / [PDF](https://arxiv.org/pdf/2404.01053.pdf)

**核心贡献**：提出在高斯泼溅与纹理网格之间学习权衡的化身生成方法：由 SMPL-X 参数化模型控制的全身人体化身，仅在 SMPL-X 网格无法覆盖的区域（头发、网格外衣物）使用高斯泼溅，从而以极少的高斯数量表示完整化身并减少渲染伪影，同时能处理手指等传统方法忽略的小部位动画。在 SnapshotPeople 上以不到三分之一的高斯数达到 SOTA 同级质量，在 X-Humans 新位姿上定量与定性均超越此前 SOTA。

**Mesh 结合机制**：纹理网格（textured mesh）作为基础表示与 SMPL-X 身体先验，高斯仅在网格覆盖不足处补充——显式 Mesh + 局部高斯的混合表示。

**标签**：`SMPL-X` `纹理网格` `高斯-网格混合` `手指动画` `单目视频`

### ⭐ GAvatar: GAvatar: Animatable 3D Gaussian Avatars with Implicit Mesh Learning

- 年份 / 来源：2023 · CVPR 2024
- 作者：Ye Yuan（第一作者），Xueting Li, Yangyi Huang, Shalini De Mello, Koki Nagano, Jan Kautz, Umar Iqbal
- 链接：[arXiv](https://arxiv.org/abs/2312.11461) / [PDF](https://arxiv.org/pdf/2312.11461.pdf) / [Project](https://nvlabs.github.io/GAvatar)

**核心贡献**：以高斯泼溅从文本描述生成可动画的逼真化身。为解决朴素 3DGS 训练不稳定、难以捕捉精细几何、易出现退化肢体的问题，提出三点：基元式 3D 高斯表示（高斯定义于位姿驱动基元内以便动画）；用神经隐式场预测高斯属性（如颜色）以稳定并摊销数百万高斯的学习；提出面向 3D 高斯的 SDF 隐式网格学习，正则化底层几何并提取精细的纹理网格。在外观与几何质量上显著超越现有方法，1K 分辨率下达 100 fps。

**Mesh 结合机制**：SDF 隐式网格学习正则化高斯几何并提取高精度纹理网格（SDF + Gaussians 混合表征，可导出 Mesh）。

**标签**：`文本生成化身` `SDF` `隐式网格学习` `位姿驱动基元` `3DGS`

### ⭐ GPS-Gaussian: GPS-Gaussian: Generalizable Pixel-wise 3D Gaussian Splatting for Real-time Human Novel View Synthesis

- 年份 / 来源：2023 · CVPR 2024 (Highlight)
- 作者：Shunyuan Zheng（第一作者），Boyao Zhou, Ruizhi Shao, Boning Liu, Shengping Zhang, Liqiang Nie, Yebin Liu
- 链接：[arXiv](https://arxiv.org/abs/2312.02155) / [PDF](https://arxiv.org/pdf/2312.02155.pdf) / [Project](https://shunyuanzheng.github.io/GPS-Gaussian)

**核心贡献**：提出面向人物新视角合成的 GPS-Gaussian，在稀疏视角设置下实现 2K 分辨率实时渲染。与需要逐对象优化的 3DGS 或神经隐式方法不同，在源视图上定义高斯参数图并直接回归高斯泼溅属性，无需任何微调即可即时合成新视角；在大规模人体扫描数据上联合训练高斯参数回归模块与深度估计模块，将 2D 参数图提升至 3D 空间。全可微框架在多个数据集上超越 SOTA 并保持极高渲染速度。

**Mesh 结合机制**：不显式依赖参数化人体网格，而是以人体扫描数据为监督、通过深度估计将像素级高斯提升至 3D，隐式学习人体几何；属于"人体数据驱动 + 像素级高斯"的通用化路线，可作为无网格（mesh-free）的人体新视角合成基线。

**标签**：`像素级高斯` `泛化无需优化` `稀疏视角` `实时渲染` `人体扫描数据`

---

> 注：来源标注依据输入分片的 `venue_hint`（非空则用会议名，否则标 arXiv <year>）；标注"arXiv 备注栏注"的信息来自分片的 `comment` 字段，仅供参考。MeshAvatar 为非高斯的显式网格化身工作，作为"隐式 SDF → 显式 Mesh 几何提取"路线的对照收录。
