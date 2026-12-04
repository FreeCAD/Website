---
title: FreeCAD 26.3 发布说明
description: 全新的发布节奏、大量改进的工作流，以及一如既往的自由设计。
date: 2026-12-03
cover:
  image: 26-3.webp
  caption: FreeCAD 26.3 发布版
---

FreeCAD 26.3 是我们全新发布节奏下的第一个版本：每年三个版本，版本号与日历年份对齐。

本次发布让 FreeCAD 在大型模型上响应更迅速，让零件设计与草图工作台更加多样，在 CAM 中开放多轴加工，并打磨了每个工作台的工作流。

{{< button url="https://www.youtube.com/watch?v=X_LYj9v2SL8" label="观看发布视频" icon="youtube_fill" >}}

{{< block title="跟得上你的核心" css_class="gradient" >}}

- 可同时编辑多个文档，每个文档都有各自的任务和撤销/重做栈，因此两个草图可以同时打开。
- 重算在后台进行且粒度更细，即使面对大型模型，界面依然保持响应。
- 表达式编辑器中的自动补全支持模糊匹配。
- 新增 ==质量属性（Mass Properties）== 命令，可计算体积、质量、密度、表面积、重心和惯性矩，结果会参考材料属性，并支持自定义参考坐标系。
- 拖拽框选已内置到常用的导航模式中。

{{< carousel images="multidoc.webp, expression_static.webp, mass.webp" >}}

{{< /block >}}

{{< block title="比以往更多样的零件设计" css_class="accent-5" >}}

{{< carousel images="defeaturing.webp, thread.webp, pattern.webp, pattern-ovp.webp, offset.webp" >}}

- 参数化的 ==去特征（Defeaturing）== 工具，以及孔上的装饰性螺纹。
- 点、路径和圆周阵列类型，可抑制单个阵列实例，并可直接在视图中调整阵列间距。
- 凸台、凹槽、孔、旋转和扫掠均支持起始偏移，可基于同一张主草图创建多个特征，无需额外的偏移平面。
- 每一种减材特征都提供 ==公共（Common）== 操作，只保留与本体共有的材料。
- 新建草图时，若尚未选中平面或基准平面，会自动打开附着对话框。

{{< /block >}}

{{< block css_class="dots" >}}

{{< group >}}

## 更聪明的草图

{{< compare before="faces-before.webp" after="faces-after.webp" >}}

- 为复杂重叠几何提供可靠的内轮廓，新建草图默认启用。
- 尺寸标注和约束工具可直接拾取草图之外的模型边，自动创建外部引用。
- 约束不易再发生翻转。
- 全新的文字工具（实验性）。

{{< /group >}}

{{< group >}}

![对草图之外的模型边进行尺寸标注](external_static.webp "对草图之外的模型边进行尺寸标注")

![文字工具（实验性）](text.webp "文字工具（实验性）")

{{< /group >}}

{{< /block >}}

{{< block title="动起来的装配" css_class="accent-3" >}}

- ==快照（Snapshots）== 可保存并恢复整个装配体的位置与可见性。
- ==刚性组（Rigid Group）== 关节可将任意数量的零部件彼此固定。
- 链接数组可用于放置重复的零部件。
- 可将仿真导出为视频。
- 在没有接地零部件的情况下拖动：未接地的岛屿会依据其关节作为一个刚性组整体移动。

{{< /block >}}

{{< block title="CAM 迈向多轴" css_class="accent-1" >}}

- 在倾斜工作面上进行 3+2 分度加工，新增 ==平面曲面（Planar Surface）== 和 ==旋转曲面（Rotary Surface）== 操作，用于三维和第四轴曲面加工。
- 全新的机床库与机床编辑器，支持刀头、回转轴和行程限制，并提供基于机床的后处理流程，以及通用和 Heidenhain Klartext 后处理器。
- 进给与转速助手，可根据材料和刀具几何在机床限制内计算参数。
- 重新设计的任务面板，仿真器作为主界面内的独立窗口，并支持只输出选中的工序。

{{< carousel images="multiaxis.webp, rotary.webp" >}}

{{< /block >}}

{{< block title="FEM 与 TechDraw 更锋利" css_class="grid" >}}

{{< group >}}

![借助 Gmsh 细化自动生成六面体网格](gmsh.webp "借助 Gmsh 细化自动生成六面体网格")

- FEM 通过新的 Gmsh 细化功能自动生成六面体网格。
- 重构后的 CalculiX 求解器现已成为默认选项。

{{< /group >}}

{{< group >}}

- TechDraw 绘制场景的速度大幅提升。
- 右键上下文菜单会依据当前选中内容自适应。
- 全新的 ==屏幕模式（Screen Mode）== 会随缩放级别缩放边、顶点和注释，使它们在复杂图纸中不再遮挡几何。

{{< compare before="screenmode-before.webp" after="screenmode-after.webp" >}}

{{< /group >}}

{{< /block >}}

{{< block title="用 BIM 与 Draft 构建" css_class="accent-2" >}}

{{< carousel images="trimex_static.webp, locking_static.webp" >}}

- ==报表（Report）== 工具，带有类似 SQL 的查询语言。
- 用于饰面与覆层的 ==覆面（Covering）== 工具。
- ==修剪延伸（Trimex）== 通过拾取端面直接对墙体、管线和结构进行修剪与延伸，而拉伸则移至独立命令。
- 坐标、长度和角度字段中键入的数值会被锁定，移动鼠标不再覆盖它们。

{{< /block >}}

{{< block title="引擎盖下" css_class="accent-4" >}}

- 插件可以使用 1.0 内部引入的拓扑命名 API，以及透明预览。
- 插件管理器对体积很大的插件改用 git，因此更新零件库时只拉取发生变化的部分。
- FreeCAD 基于 OpenCASCADE 8 构建，同时保留对 OpenCASCADE 7 的兼容性。
- 各工作台修复了数百项缺陷。

{{< /block >}}

{{< button url="https://wiki.freecad.org/Release_notes_26.3" label="阅读完整发布说明" >}}

还有更多精彩，感谢全世界社区数百份贡献。

**想成为这段旅程的一部分吗？** 加入[社区](community)，[共同塑造](donate) FreeCAD 的未来。

一如既往——尽情享受，持续 *FreeCADing*！
