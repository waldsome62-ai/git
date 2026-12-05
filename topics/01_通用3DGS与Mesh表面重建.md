# 01. 通用 3DGS 与 Mesh 表面重建基础

## 方向概述

3DGS 自 2023 年问世以来，以显式各向异性高斯实现了 1080p 实时新视角合成，但其体积式、非结构化的原语难以直接得到干净几何，由此催生了「3DGS × Mesh」这一基础方向。2023–2024 年的主线是从「事后提取」走向「结构化表征」：SuGaR 以表面对齐正则 + Poisson 重建提取网格并反向把高斯绑定到 Mesh，2DGS 将 3D 体积坍缩为 2D 定向平面盘以获得视角一致的表面，GOF 用不透明度场 level-set 与自适应 Marching Tetrahedra 直接提取网格，PGSR / RaDe-GS 分别从无偏深度与深度-法线光栅化入手提升几何精度，GS2Mesh 则借助预训练立体模型把渲染图转为深度再融合成网格。2025–2026 年方向进一步分化：一方面与前馈/稀疏视角结合（SurfSplat、Sparse2DGS）、与隐式 SDF 混合（SurfaceSplat），并引入单目深度/法线、偏振、光度歧义等先验提升鲁棒性（2D-SuGaR、PolGS、AmbiSuR）；另一方面从「重建」走向「可编辑与动态」，DeMapGS、TagSplat、SpLap、Thin-Shell-SfT 分别探讨模板网格锚定与 UV 属性映射、拓扑一致动态网格、无代理 Laplacian 变形与薄壳物理驱动的连续表面，GOFish 则把表面重建拓展到鱼眼全视场。这些工作共同构成人体建模专题的方法基座——三角面片绑定、UV 贴图嵌入、2DGS + TSDF/Poisson 提取、隐式 SDF/Mesh 混合等机制均被后续人体 3DGS 工作直接继承。

## 速览总表

| 年份 | 简称与标题 | 来源 | 与Mesh结合方式 | 人体先验/表示 | 链接 |
|---|---|---|---|---|---|
| 2026 | GOFish: Full Field-of-View Gaussian Splatting and Mesh Extraction | arXiv 2026 | 鱼眼3DGS全视场重建，提取对齐碰撞Mesh | Generic Mesh（鱼眼全视场） | [arXiv](https://arxiv.org/abs/2610.37818) / [PDF](https://arxiv.org/pdf/2610.37818.pdf) / [Code/Project](https://3dgofish.github.io/) |
| 2026 | AmbiSuR: Revisiting Photometric Ambiguity for Accurate Gaussian-Splatting Surface Reconstruction | ICML 2026 | 光度消歧+歧义自指示，促使高斯收敛成面 | Generic Mesh | [arXiv](https://arxiv.org/abs/2605.12494) / [PDF](https://arxiv.org/pdf/2605.12494.pdf) / [Code/Project](https://fictionarry.github.io/AmbiSuR-Proj/) |
| 2026 | 2D-SuGaR: Surface-Aware Gaussian Splatting for Geometrically Accurate Mesh Reconstruction | Eurographics 2026 (Short Papers) | 单目深度/法线先验增强2DGS，TSDF提网格 | Generic Mesh（2DGS/TSDF） | [arXiv](https://arxiv.org/abs/2605.00569) / [PDF](https://arxiv.org/pdf/2605.00569.pdf) |
| 2026 | SurfSplat: Conquering Feedforward 2D Gaussian Splatting with Surface Continuity Priors | ICLR 2026 | 前馈预测2D平面高斯+表面连续性先验 | Generic Mesh（前馈 2DGS） | [arXiv](https://arxiv.org/abs/2602.02000) / [PDF](https://arxiv.org/pdf/2602.02000.pdf) / [Code/Project](https://hebing-sjtu.github.io/SurfSplat-website/) |
| 2025 | DeMapGS: Simultaneous Mesh Deformation and Surface Attribute Mapping via Gaussian Splatting | arXiv 2025 | 2D高斯锚定可变形模板Mesh，输出UV属性贴图 | Generic Mesh（可变形模板网格 + UV） | [arXiv](https://arxiv.org/abs/2512.10572) / [PDF](https://arxiv.org/pdf/2512.10572.pdf) / [Code/Project](https://shuyizhou495.github.io/DeMapGS-project-page/) |
| 2025 | TagSplat: Topology-Aware Gaussian Splatting for Dynamic Mesh Modeling and Tracking | arXiv 2025 | 高斯显式拓扑结构+可微Mesh光栅化，动态网格 | Generic Mesh（拓扑一致动态网格） | [arXiv](https://arxiv.org/abs/2512.01329) / [PDF](https://arxiv.org/pdf/2512.01329.pdf) / [Code/Project](https://haza628.github.io/tagSplat/) |
| 2025 | SpLap: Proxy-Free Gaussian Splats Deformation with Splat-Based Surface Estimation | 3DV 2026 | 无代理，表面感知Splat图Laplacian变形 | Generic Mesh（无代理，表面感知 Splat 图） | [arXiv](https://arxiv.org/abs/2511.19542) / [PDF](https://arxiv.org/pdf/2511.19542.pdf) / [Code/Project](https://github.com/kjae0/SpLap) |
| 2025 | PolGS: Polarimetric Gaussian Splatting for Fast Reflective Surface Reconstruction | ICCV 2025 | 偏振约束3DGS，分离镜面/漫反射后提网格 | Generic Mesh | [arXiv](https://arxiv.org/abs/2509.19726) / [PDF](https://arxiv.org/pdf/2509.19726.pdf) |
| 2025 | SurfaceSplat: Connecting Surface Reconstruction and Gaussian Splatting | ICCV 2025 | SDF与3DGS双向互补，隐式SDF提取Mesh | Generic Mesh（SDF 隐式混合） | [arXiv](https://arxiv.org/abs/2507.15602) / [PDF](https://arxiv.org/pdf/2507.15602.pdf) / [Code/Project](https://github.com/aim-uofa/SurfaceSplat) |
| 2025 | Sparse2DGS: Geometry-Prioritized Gaussian Splatting for Surface Reconstruction from Sparse Views | CVPR 2025 | MVS初始化2DGS，几何优先增强后提网格 | Generic Mesh（2DGS/TSDF） | [arXiv](https://arxiv.org/abs/2504.20378) / [PDF](https://arxiv.org/pdf/2504.20378.pdf) |
| 2025 | Thin-Shell-SfT: Fine-Grained Monocular Non-rigid 3D Surface Tracking with Neural Deformation Fields | CVPR 2025 | 连续隐式形变场+薄壳物理先验，表面诱导高斯 | Garment Mesh / 薄壳（Kirchhoff-Love）物理先验 | [arXiv](https://arxiv.org/abs/2503.19976) / [PDF](https://arxiv.org/pdf/2503.19976.pdf) / [Code/Project](https://4dqv.mpiinf.mpg.de/ThinShellSfT) |
| 2024 | ⭐ PGSR: Planar-based Gaussian Splatting for Efficient and High-Fidelity Surface Reconstruction | arXiv 2024 | 平面高斯+无偏深度正则，TSDF融合提网格 | Generic Mesh（平面高斯/TSDF） | [arXiv](https://arxiv.org/abs/2406.06521) / [PDF](https://arxiv.org/pdf/2406.06521.pdf) / [Code/Project](https://zju3dv.github.io/pgsr/) |
| 2024 | ⭐ RaDe-GS: Rasterizing Depth in Gaussian Splatting | arXiv 2024 | 原语不变光栅化深度/法线，TSDF融合提网格 | Generic Mesh（TSDF） | [arXiv](https://arxiv.org/abs/2406.01467) / [PDF](https://arxiv.org/pdf/2406.01467.pdf) |
| 2024 | ⭐ GOF: Gaussian Opacity Fields: Efficient Adaptive Surface Reconstruction in Unbounded Scenes | arXiv 2024 | 不透明度场Level-set，自适应四面体提网格 | Generic Mesh（隐式不透明度场） | [arXiv](https://arxiv.org/abs/2404.10772) / [PDF](https://arxiv.org/pdf/2404.10772.pdf) / [Code/Project](https://niujinshuchong.github.io/gaussian-opacity-fields) |
| 2024 | ⭐ 2DGS: 2D Gaussian Splatting for Geometrically Accurate Radiance Fields | arXiv 2024 | 2D定向平面盘原语，TSDF融合提Mesh | Generic Mesh（Surfel/TSDF） | [arXiv](https://arxiv.org/abs/2403.17888) / [PDF](https://arxiv.org/pdf/2403.17888.pdf) |
| 2024 | GS2Mesh: Surface Reconstruction from Gaussian Splatting via Novel Stereo Views | ECCV 2024 | 渲染立体视图喂预训练立体模型，深度融合成Mesh | Generic Mesh（立体深度融合） | [arXiv](https://arxiv.org/abs/2404.01810) / [PDF](https://arxiv.org/pdf/2404.01810.pdf) / [Code/Project](https://gs2mesh.github.io/) |
| 2023 | ⭐ SuGaR: Surface-Aligned Gaussian Splatting for Efficient 3D Mesh Reconstruction and High-Quality Mesh Rendering | arXiv 2023 | 表面对齐正则+Poisson提网格并绑定高斯 | Generic Mesh（Poisson 重建） | [arXiv](https://arxiv.org/abs/2311.12775) / [PDF](https://arxiv.org/pdf/2311.12775.pdf) / [Code/Project](https://anttwo.github.io/sugar/) |
| 2023 | ⭐ 3DGS: 3D Gaussian Splatting for Real-Time Radiance Field Rendering | ACM Transactions on Graphics 2023 | 显式3D高斯体积原语，原生不输出Mesh | 无（通用场景） | [arXiv](https://arxiv.org/abs/2308.04079) / [PDF](https://arxiv.org/pdf/2308.04079.pdf) / [Code/Project](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/) |

## 逐篇精要卡片

> 共 18 篇，按年份降序排列；⭐ 为里程碑工作。

### GOFish: Full Field-of-View Gaussian Splatting and Mesh Extraction

- **年份**：2026 ｜ **来源**：arXiv 2026 ｜ **作者**：Allen Tu et al.（共 8 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2610.37818) / [PDF](https://arxiv.org/pdf/2610.37818.pdf) / [Code/Project](https://3dgofish.github.io/)
- **核心贡献**：提出首个可直接在鱼眼图像上训练、光栅化超过 180° 视场并从同一场景提取对齐 Mesh 的 3DGS 表面重建方法 GOFish：校准致密化在整个视场恢复表面，校准 Mip 滤波与广角外观建模避免像素模糊与镜头衰减进入场景与网格。在 200° FIORD 与 205° FullCircle 基准上 PSNR 分别比最佳先前方法提升 2.28 与 1.97 dB，并在 FIORD 与 ScanNet++ 主集上取得最高网格 F-score，形成可实时渲染、可全视场光线追踪并提供碰撞几何的无 LiDAR 仿真就绪数字孪生。
- **Mesh 结合机制**：在鱼眼相机模型下进行 3DGS 表面重建，训练后从高斯场景中提取与渲染对齐的碰撞 Mesh；Gaussian 场景与 Mesh 共同构成仿真就绪的数字孪生（渲染 + 碰撞几何）。
- **标签**：`鱼眼相机`、`全视场`、`表面重建`、`数字孪生`、`碰撞Mesh`

### AmbiSuR: Revisiting Photometric Ambiguity for Accurate Gaussian-Splatting Surface Reconstruction

- **年份**：2026 ｜ **来源**：ICML 2026 ｜ **作者**：Jiahe Li et al.（共 7 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2605.12494) / [PDF](https://arxiv.org/pdf/2605.12494.pdf) / [Code/Project](https://fictionarry.github.io/AmbiSuR-Proj/)
- **核心贡献**：指出可微渲染表面重建中普遍存在的光度歧义是现有方法的瓶颈，并揭示高斯泼溅表征中两种内建的原语级歧义，同时发现 GS 具备歧义自指示的内在潜力。据此提出光度消歧模块约束病态几何以形成确定表面，并设计歧义指示模块识别并引导修正欠约束的重建，在多种挑战场景下表面重建优于现有方法且兼容性广。
- **Mesh 结合机制**：在高斯泼溅内部引入歧义感知的光度约束与自指示修正，使高斯原语收敛为确定、干净的表面，从而支撑高质量网格提取；该机制与具体提网格方式解耦，可广泛兼容既有 GS 表面重建管线。
- **标签**：`光度歧义`、`表面重建`、`歧义自指示`、`GS正则化`

### 2D-SuGaR: Surface-Aware Gaussian Splatting for Geometrically Accurate Mesh Reconstruction

- **年份**：2026 ｜ **来源**：Eurographics 2026 (Short Papers) ｜ **作者**：Prajwal Gupta C. R. et al.（共 5 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2605.00569) / [PDF](https://arxiv.org/pdf/2605.00569.pdf)
- **核心贡献**：针对 2DGS 对高斯初始化敏感、依赖 SfM 的问题，引入单目深度与法线先验以同时提升几何精度与鲁棒性：提出深度引导的高斯初始化策略，以及基于聚类的退化高斯剪枝技术。在 DTU 数据集上取得网格重建 SOTA，同时保持高质量新视角合成。
- **Mesh 结合机制**：在 2DGS 框架（2D 定向平面盘）内以单目深度/法线先验改进初始化与剪枝，使平面高斯更贴合表面，再经 TSDF 融合提取更干净的网格。
- **标签**：`2DGS`、`单目深度先验`、`深度引导初始化`、`聚类剪枝`、`Mesh重建`

### SurfSplat: Conquering Feedforward 2D Gaussian Splatting with Surface Continuity Priors

- **年份**：2026 ｜ **来源**：ICLR 2026 ｜ **作者**：Bing He et al.（共 8 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2602.02000) / [PDF](https://arxiv.org/pdf/2602.02000.pdf) / [Code/Project](https://hebing-sjtu.github.io/SurfSplat-website/)
- **核心贡献**：提出基于 2DGS 原语的前馈三维重建框架 SurfSplat：利用 2D 高斯更强的各向异性与更高的几何精度，结合表面连续性先验与强制 alpha 混合策略，从稀疏图像重建连贯几何与忠实纹理，克服现有 3DGS 前馈方法只能产生离散、偏色点云的问题。进一步提出高分辩率渲染一致性（HRRC）评估指标，在 RealEstate10K、DL3DV 与 ScanNet 上标准指标与 HRRC 均稳定超越先前方法。
- **Mesh 结合机制**：前馈网络直接预测 2D 定向平面高斯（而非 3D 体积高斯），以表面连续性先验约束相邻 splat 共面、连贯，形成可提取网格的连续表面；无需逐场景优化即可获得几何精度更高的 Mesh。
- **标签**：`前馈重建`、`2DGS`、`稀疏视图`、`表面连续性先验`、`HRRC指标`

### DeMapGS: Simultaneous Mesh Deformation and Surface Attribute Mapping via Gaussian Splatting

- **年份**：2025 ｜ **来源**：arXiv 2025 ｜ **作者**：Shuyi Zhou et al.（共 5 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2512.10572) / [PDF](https://arxiv.org/pdf/2512.10572.pdf) / [Code/Project](https://shuyizhou495.github.io/DeMapGS-project-page/)
- **核心贡献**：提出结构化高斯泼溅框架 DeMapGS，联合优化可变形表面与附着于表面的 2D 高斯 splats：通过将 splats 锚定到可变形模板网格，克服拓扑不一致并提升编辑灵活性。统一表征可提取高保真漫反射、法线与位移贴图，使重建 Mesh 继承 GS 的照片级渲染质量；提出梯度扩散策略与 2D/3D 交替渲染方案处理凹区域，取得 SOTA 网格重建质量并支持编辑与跨物体操作。
- **Mesh 结合机制**：显式 Mesh 绑定 + UV 贴图空间嵌入：2D 高斯通过可变形模板 Mesh 的参数化锚定在表面，网格形变与表面属性映射同步优化，最终输出带漫反射/法线/位移贴图的 Mesh，并可通过共享参数化表面做跨对象操控。
- **标签**：`Mesh绑定`、`UV属性贴图`、`可变形模板网格`、`2D高斯`、`可编辑`

### TagSplat: Topology-Aware Gaussian Splatting for Dynamic Mesh Modeling and Tracking

- **年份**：2025 ｜ **来源**：arXiv 2025 ｜ **作者**：Hanzhi Guo et al.（共 6 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2512.01329) / [PDF](https://arxiv.org/pdf/2512.01329.pdf) / [Code/Project](https://haza628.github.io/tagSplat/)
- **核心贡献**：提出基于高斯泼溅的拓扑感知动态重建框架：引入显式编码空间连通性的高斯拓扑结构，支持拓扑感知的致密化与剪枝以保持高斯表征的流形一致性；时间正则项确保跨时刻拓扑连贯，可微网格光栅化提升网格质量。重建的拓扑一致网格序列精度显著高于现有方法，并可支撑精确的 3D 关键点跟踪。
- **Mesh 结合机制**：为高斯构建显式拓扑连接（类网格流形结构），以可微 Mesh 光栅化联合优化高斯与网格，输出拓扑一致的动态 Mesh 序列，可直接用于动画、编辑与关键点跟踪。
- **标签**：`拓扑一致`、`动态Mesh`、`可微Mesh光栅化`、`4D重建`、`关键点跟踪`

### SpLap: Proxy-Free Gaussian Splats Deformation with Splat-Based Surface Estimation

- **年份**：2025 ｜ **来源**：3DV 2026 ｜ **作者**：Jaeyeong Kim et al.（共 3 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2511.19542) / [PDF](https://arxiv.org/pdf/2511.19542.pdf) / [Code/Project](https://github.com/kjae0/SpLap)
- **核心贡献**：提出无代理（proxy-free）的高斯泼溅变形方法 SpLap：基于新型表面感知 splat 图计算 Laplacian 算子，其邻域不仅由 splat 中心距离决定，还由 splat 间的相交关系决定，从而在变形中更好地保留细节与拓扑。提出高斯核自适应技术以在变形中保持表面结构、提升变形后渲染质量，在 ShapeNet/Objaverse/Sketchfab 的 50 个物体及 NeRF-Synthetic 上优于基于代理与无代理的基线。
- **Mesh 结合机制**：摒弃 cage/Mesh 等变形代理，把 splats 的空间排布与相交关系编码为「表面感知 splat 图」（隐式网格拓扑），并在该图上执行 Laplacian 变形——本质上是把 Mesh Laplacian 形变迁移到 splat 表面，同时保留 GS 渲染。
- **标签**：`高斯变形`、`Laplacian`、`无Proxy`、`表面感知图`、`编辑`

### PolGS: Polarimetric Gaussian Splatting for Fast Reflective Surface Reconstruction

- **年份**：2025 ｜ **来源**：ICCV 2025 ｜ **作者**：Yufei Han et al.（共 8 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2509.19726) / [PDF](https://arxiv.org/pdf/2509.19726.pdf)
- **核心贡献**：提出偏振高斯泼溅模型 PolGS，通过将偏振约束融入 3DGS 框架来有效分离镜面与漫反射分量，从而在 10 分钟内完成复杂反射表面的快速重建，提升挑战性反射材质的重建质量。在合成与真实数据集上验证了方法的有效性。
- **Mesh 结合机制**：利用 3DGS 的显式表面表示，以偏振观测约束镜面反射成分并辅助法线/几何估计，使高斯贴合反射表面以提取网格，弥补显式方法在镜面材质上落后于隐式表示的差距。
- **标签**：`偏振成像`、`反射表面`、`镜面-漫反射分离`、`快速重建`、`3DGS`

### SurfaceSplat: Connecting Surface Reconstruction and Gaussian Splatting

- **年份**：2025 ｜ **来源**：ICCV 2025 ｜ **作者**：Zihui Gao et al.（共 5 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2507.15602) / [PDF](https://arxiv.org/pdf/2507.15602.pdf) / [Code/Project](https://github.com/aim-uofa/SurfaceSplat)
- **核心贡献**：针对稀疏视图下 SDF 方法难以前沿细节、3DGS 方法缺乏全局几何一致性的问题，提出二者互补的混合方法：SDF 捕获粗几何以增强 3DGS 渲染，而 3DGS 新渲染的图像反过来细化 SDF 以获得精确表面。在 DTU 与 MobileBrick 数据集上表面重建与新视角合成均超越 SOTA。
- **Mesh 结合机制**：隐式 SDF × 显式 3DGS 的双向混合：SDF 提供全局几何一致的粗网格（Marching Cubes 提取），3DGS 渲染的新视图作为伪监督细化 SDF 细节，最终由精化后的 SDF 提取 Mesh。
- **标签**：`SDF`、`3DGS`、`隐式-显式混合`、`稀疏视图`、`表面重建`

### Sparse2DGS: Geometry-Prioritized Gaussian Splatting for Surface Reconstruction from Sparse Views

- **年份**：2025 ｜ **来源**：CVPR 2025 ｜ **作者**：Jiang Wu et al.（共 6 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2504.20378) / [PDF](https://arxiv.org/pdf/2504.20378.pdf)
- **核心贡献**：面向稀疏输入视图的表面重建：现有依赖稠密视图的方法在极稀疏 SfM 点初始化下表现不佳，而直接将学习型 MVS 稠密点与 GS 结合又因稀疏几何优化病态而次优。提出 MVS 初始化的 2DGS 流水线 Sparse2DGS 及几何优先的增强方案，在病态条件下实现直接、鲁棒的几何学习，显著超越现有方法且比 NeRF 微调方案快 2 倍。
- **Mesh 结合机制**：以 MVS 稠密点初始化 2D 定向平面高斯，加入几何优先的增强方案直接学习鲁棒几何，训练后由 2DGS 的深度/法线经 TSDF 融合提取完整、准确的网格。
- **标签**：`稀疏视图`、`2DGS`、`MVS初始化`、`表面重建`、`几何优先`

### Thin-Shell-SfT: Fine-Grained Monocular Non-rigid 3D Surface Tracking with Neural Deformation Fields

- **年份**：2025 ｜ **来源**：CVPR 2025 ｜ **作者**：Navami Kairanda et al.（共 5 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2503.19976) / [PDF](https://arxiv.org/pdf/2503.19976.pdf) / [Code/Project](https://4dqv.mpiinf.mpg.de/ThinShellSfT)
- **核心贡献**：提出单目 RGB 视频下高形变表面（如布料）的非刚性 3D 跟踪方法 ThinShell-SfT：将表面表示为隐式、连续的时空神经形变场，而非逐帧优化的离散多边形网格；引入基于 Kirchhoff-Love 模型的连续薄壳物理先验做空间正则。利用 3DGS 将表面可微渲染到图像空间，以分析-合成方式优化形变，凭借连续表面表述、定制仿真先验与表面诱导的 3D 高斯，在细粒度褶皱恢复上定性定量优于先前工作。
- **Mesh 结合机制**：以连续隐式形变场取代离散 Mesh 进行变形，并驱动「表面诱导的 3D 高斯」（绑定于连续薄壳表面的 splats）渲染；用连续薄壳力学先验替代 Mesh Laplacian 等离散正则，可从隐式场采样得到随时间演化的连续表面/网格。
- **标签**：`薄壳先验`、`非刚性跟踪`、`神经形变场`、`3DGS渲染`、`单目视频`

### ⭐ PGSR: Planar-based Gaussian Splatting for Efficient and High-Fidelity Surface Reconstruction

- **年份**：2024 ｜ **来源**：arXiv 2024 ｜ **作者**：Danpeng Chen et al.（共 10 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2406.06521) / [PDF](https://arxiv.org/pdf/2406.06521.pdf) / [Code/Project](https://zju3dv.github.io/pgsr/)
- **核心贡献**：提出基于平面的高斯泼溅表示 PGSR：直接渲染相机原点到高斯平面的距离与对应法线图并相除得到无偏深度，配合单视图几何、多视图光度与几何正则以及相机曝光补偿模型。在室内外场景上同时保持快速训练/渲染、高保真渲染与几何重建，优于 3DGS 与 NeRF 类方法。
- **Mesh 结合机制**：将高斯约束为贴附于平面的表示，通过无偏深度渲染与法线/多视图几何正则使高斯平面与真实表面对齐，再由深度/法线图经 TSDF 融合（无界场景用 Poisson 重建）提取网格，形成「平面高斯 → 几何正则 → 网格提取」的闭环。
- **标签**：`平面高斯`、`无偏深度`、`表面重建`、`几何正则`、`曝光补偿`

### ⭐ RaDe-GS: Rasterizing Depth in Gaussian Splatting

- **年份**：2024 ｜ **来源**：arXiv 2024 ｜ **作者**：Baowen Zhang et al.（共 6 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2406.01467) / [PDF](https://arxiv.org/pdf/2406.01467.pdf)
- **核心贡献**：针对通用 3D 高斯离散、非结构化导致形状提取困难的问题，提出对原始各向异性 3DGS 直接光栅化渲染深度图与表面法线图的方法，无需像 2DGS 那样改造高斯原语。在保持 3DGS 原生计算效率的同时显著提升形状重建精度，DTU 上 Chamfer 距离可比 NeuraLangelo，且可直接集成到现有 3DGS 方法中。
- **Mesh 结合机制**：保留 3D 高斯原语不变，将每个高斯近似为局部平面并光栅化得到透视正确的深度与法线，再经 TSDF 融合提取网格；作为「即插即用」的几何模块可服务于任何 3DGS 管线。
- **标签**：`3DGS`、`深度光栅化`、`法线估计`、`表面重建`、`即插即用`

### ⭐ GOF: Gaussian Opacity Fields: Efficient Adaptive Surface Reconstruction in Unbounded Scenes

- **年份**：2024 ｜ **来源**：arXiv 2024 ｜ **作者**：Zehao Yu et al.（共 3 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2404.10772) / [PDF](https://arxiv.org/pdf/2404.10772.pdf) / [Code/Project](https://niujinshuchong.github.io/gaussian-opacity-fields)
- **核心贡献**：提出高斯不透明度场 GOF，源自基于光线追踪的 3D 高斯体渲染，通过识别其 level-set 直接从 3D 高斯提取几何，无需 Poisson 重建或 TSDF 融合；将射线-高斯交点平面法视为高斯表面法线以施加正则增强几何。提出由高斯诱导、随场景复杂度自适应的四面体网格上的 Marching Tetrahedra 高效提取方法，在无界场景中表面重建与新视角合成均超越 3DGS 方法，并在质量与速度上媲美或超越神经隐式方法。
- **Mesh 结合机制**：隐式场 × 显式高斯的混合表征：把离散高斯的不透明度聚合为连续不透明度场，取其 level-set 作为表面，并在高斯诱导的自适应四面体网格上用 Marching Tetrahedra 直接输出 Mesh，兼顾精度与效率。
- **标签**：`不透明度场`、`Level-set`、`Marching Tetrahedra`、`无界场景`、`自适应网格`

### ⭐ 2DGS: 2D Gaussian Splatting for Geometrically Accurate Radiance Fields

- **年份**：2024 ｜ **来源**：arXiv 2024 ｜ **作者**：Binbin Huang et al.（共 5 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2403.17888) / [PDF](https://arxiv.org/pdf/2403.17888.pdf)
- **核心贡献**：提出 2D Gaussian Splatting，将 3D 体积坍缩为一组 2D 定向平面高斯盘，使其内蕴地建模表面并提供视角一致的几何，解决 3D 高斯多视角不一致导致无法准确表示表面的问题。采用基于射线-面元求交与光栅化的透视校正 2D 泼溅过程，并引入深度失真与法线一致性项，实现无噪声、细节丰富的几何重建，同时保持有竞争力的外观质量、快速训练与实时渲染。
- **Mesh 结合机制**：每个原语即一张带朝向的 2D 平面盘（surfel），原语集合本身近似 surfel 网格；训练后利用渲染的深度与法线通过 TSDF 融合提取 Mesh，成为后续大量「2DGS + 提网格」工作（含人体 2DGS）的标准范式。
- **标签**：`2DGS`、`Surfel`、`表面重建`、`TSDF融合`、`实时渲染`

### GS2Mesh: Surface Reconstruction from Gaussian Splatting via Novel Stereo Views

- **年份**：2024 ｜ **来源**：ECCV 2024 ｜ **作者**：Yaniv Wolf et al.（共 3 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2404.01810) / [PDF](https://arxiv.org/pdf/2404.01810.pdf) / [Code/Project](https://gs2mesh.github.io/)
- **核心贡献**：不在高斯属性上直接添加几何约束，而是把预训练立体匹配模型的真实世界知识注入深度提取过程：在原始训练位姿渲染立体对图像，送入立体模型得到深度，再将所有深度融合为单一网格。重建结果更平滑、更准确、细节更丰富，仅在 3DGS 优化之上增加少量开销，在手机采集的 in-the-wild 场景及 Tanks and Temples、DTU 基准上达到 SOTA。
- **Mesh 结合机制**：将 3DGS 视为「立体视图生成器」：渲染训练位姿的立体对 → 预训练立体/MVS 模型估计深度 → 多视图深度融合为 Mesh，形成独立于 2DGS/TSDF 范式的「渲染-立体-融合」网格提取路径。
- **标签**：`3DGS`、`立体匹配`、`MVS`、`深度融合`、`Mesh提取`

### ⭐ SuGaR: Surface-Aligned Gaussian Splatting for Efficient 3D Mesh Reconstruction and High-Quality Mesh Rendering

- **年份**：2023 ｜ **来源**：arXiv 2023 ｜ **作者**：Antoine Guédon, Vincent Lepetit（共 2 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2311.12775) / [PDF](https://arxiv.org/pdf/2311.12775.pdf) / [Code/Project](https://anttwo.github.io/sugar/)
- **核心贡献**：首次实现从 3DGS 中精确且极快地提取 Mesh：提出鼓励高斯与场景表面对齐的正则项，并利用该对齐通过 Poisson 重建提取网格（快速、可扩展、保留细节，优于神经 SDF 常用的 Marching Cubes）。进一步提出可选的精细化策略，将高斯绑定到网格表面并联合优化高斯与网格，几分钟即可获得可编辑网格（神经 SDF 方法需数小时）且渲染质量更好，可通过操作 Mesh 在传统软件中实现高斯的编辑、雕刻、绑定、动画、合成与重光照。
- **Mesh 结合机制**：表面对齐正则 → 基于高斯位置/法线的 Poisson 重建 → 将高斯绑定到三角面片局部坐标系并联合优化（Mesh 驱动 Gaussian）。这是「三角面片绑定」机制的源头，被后续人体 3DGS 工作广泛继承。
- **标签**：`Mesh绑定`、`Poisson重建`、`表面对齐`、`可编辑网格`、`3DGS`

### ⭐ 3DGS: 3D Gaussian Splatting for Real-Time Radiance Field Rendering

- **年份**：2023 ｜ **来源**：ACM Transactions on Graphics 2023 ｜ **作者**：Bernhard Kerbl et al.（共 4 人） ｜ **链接**：[arXiv](https://arxiv.org/abs/2308.04079) / [PDF](https://arxiv.org/pdf/2308.04079.pdf) / [Code/Project](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)
- **核心贡献**：提出 3D Gaussian Splatting：以标定得到的稀疏点初始化各向异性 3D 高斯表示场景，保留连续体积辐射场的可优化性质同时避免空区域的无谓计算；交替进行优化与密度控制，并开发支持各向异性泼溅的可见性感知快速光栅化渲染器。首次在 1080p 分辨率下实现实时（≥30 fps）的新视角合成并达到 SOTA 视觉质量，成为 3DGS × Mesh 与人体 3DGS 研究的通用基座。
- **Mesh 结合机制**：原生 3DGS 不输出 Mesh——高斯是无序、非结构化的体积原语，难以直接得到干净几何；但它提供了显式、可微、实时的泼溅渲染内核，后续 SuGaR/2DGS/GOF/PGSR 等在其上引入几何约束或网格提取流程，人体 3DGS 工作亦普遍以其为渲染器并与 SMPL/Mesh 绑定。
- **标签**：`3DGS`、`实时渲染`、`新视角合成`、`各向异性高斯`、`基础工作`
