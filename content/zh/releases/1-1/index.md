---
title: FreeCAD 1.1 发布说明
description: 更精细的自由开源 CAD。
date: 2026-03-24
cover:
  image: 1-1.webp
  caption: FreeCAD 1.1 发布版
---

经过一年半的持续开发，FreeCAD 1.1 在 1.0 里程碑的基础上带来了确有价值的新工具，并全面改进了工作流。

本次发布专注于让日常建模更可靠、更快速、更直观，同时为爱好者、高级用户和专业人士同等拓展了能力。

{{< button url="https://www.youtube.com/watch?v=a9biWv_M8p8" label="观看发布视频" icon="youtube_fill" >}}

{{< block title="打磨后的界面与使用体验" css_class="accent-1" >}}

{{< group >}}

{{< carousel images="transform.webp, transform2.webp" >}}

- 三点光照，改善 3D 视图中模型的渲染效果。
- 彻底重做变换工具，引入拖拽手柄、精确输入、对齐、吸附和目标功能。
- 全新的主题编辑器和主题令牌系统，可轻松定制样式表。
- 合并了 ==添加属性（Add Property）== 对话框与表达式编辑器，自动补全更完善，并支持 VarSet 输入。

{{< /group >}}

{{< group >}}

- 状态栏新增工具、快捷键提示和快速测量。
- 新的“突出显示选择”功能可临时透明化，以显示附近的所有几何实体。
- 改进了导航控件、对齐到选择以及可视化辅助工具。
- 首选项编辑器新增搜索功能。

![突出显示选择](clarify.webp)

{{< /group >}}

{{< /block >}}

{{< block title="移动中的零件设计与装配" css_class="background: var(--gradient);" >}}

![通过操纵器预览特性并进行调整](pd.webp)

- 借助透明预览和可交互的拖拽手柄，建模与编辑过程中的反馈更及时。
- 彻底重做孔工具的任务面板，支持锥度和螺纹，并提升性能。
- 凸台支持双向模式，变换工具支持不同的间距设置。
- 新增零件插入、关节运动与动画仿真，以及装配体的物料清单。

{{< /block >}}

{{< block title="为草图而生" css_class="dots" >}}

{{< group >}}

{{< compare before="sketcher.webp" after="pad.webp" >}}

- Sketcher 中新增投影、相交与外部几何。
- 通过为闭合轮廓提供内部构建方式，改进了主草图工作流。
- 大量易用性与界面调整，让草图工作流更顺畅。

{{< /group >}}

{{< /block >}}

{{< block title="CAM、FEM 与 TechDraw 工作流" css_class="accent-2" >}}

- CAM 中引入新的刀位库与刀位编辑器，改进了多工序支持并加入后处理器。
- FEM 结果现已支持动画、静电分析和字形筛选。
- TechDraw 改进了吸附、视图框开关、注释和尺寸标注工具。

![用于字形筛选的力场可视化](glyph.webp)

{{< /block >}}

{{< block title="基于 BIM 与 Draft 构建" css_class="grid" >}}

![更好的图层、尺寸与样式管理](plan.webp)

- 新增视图面板，用于查看、交互和管理项目空间结构与二维视图。
- 为场地提供交互式的太阳位置与光线可视化。
- 改进图层管理，支持覆盖、阵列工具以及草图对象的创建和编辑。

{{< /block >}}

{{< block title="整体性能与稳定性" css_class="accent-3" >}}

- 持续改进拓扑命名问题的缓解机制，提升模型稳定性。
- 为 Linux 用户提供更好的 Wayland 支持。
- 启动更快，内存占用更少。
- 各工作台修复了大量缺陷。

![无人机 - Shrüm](drone.webp)

{{< /block >}}

{{< button url="https://wiki.freecad.org/Release_notes_1.1" label="阅读完整发布说明" >}}

还有更多精彩，感谢全世界社区数百份贡献。

**想成为这段旅程的一部分吗？** 加入[社区](community)，[共同塑造](donate) FreeCAD 的未来。

一如既往——尽情享受，持续 *FreeCADing*！
