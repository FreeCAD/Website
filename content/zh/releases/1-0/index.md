---
title: FreeCAD 1.0 发布说明
description: 面向自由开源 CAD 的新篇章。
date: 2024-11-19
cover:
  image: 1-0.webp
  caption: FreeCAD 1.0 发布版
---

经过二十多年的开发，1.0 版本的发布标志着 FreeCAD 项目的一个重要里程碑。

FreeCAD 高度重视稳定性、易用性和呼声已久的核心功能，如今比以往任何时候都更强大、更灵活、更易扩展、更稳健。

{{< block title="稳健的实体建模" css_class="accent-1" >}}

{{< group >}}

> [!NOTE]
> FreeCAD 现在会通过构建一张历史映射表来追踪各个子元素（面、边、顶点）在建模操作过程中的演变，该表记录元素是被修改、生成还是删除。
> 这样一来，即使底层拓扑发生变化，也能保持稳定的引用关系。

- 长期存在的拓扑命名问题的缓解算法终于合并进来
- 模型现在能更好地经受编辑，不会随机破坏依赖关系
- 参数化工作流和复杂的设计迭代变得可预测、稳健且高效得多

{{< /group >}}

```cpp {file="src/Mod/Part/App/PropertyTopoShape.cpp"}
void ShapeHistory::reset(
    BRepBuilderAPI_MakeShape& mkShape,
    TopAbs_ShapeEnum type,
    const TopoDS_Shape& newS,
    const TopoDS_Shape& oldS
)
{
    shapeMap.clear();
    this->type = type;

    TopTools_IndexedMapOfShape newM, oldM;
    TopExp::MapShapes(newS, type, newM);  // map with all old objects
    TopExp::MapShapes(oldS, type, oldM);  // map with all new objects
```

{{< /block >}}

{{< block title="集成化的装配" css_class="accent-2" >}}

![装配体中的爆炸视图](exploded-view.webp)

- 全新的内置装配工作台，由现代求解器驱动
- 通过改进的可靠性在零件之间定义约束
- 面向真实世界的多零件工程工作流而设计

{{< /block >}}

{{< block title="打磨过的界面" css_class="dots" >}}

- 全新的浅色与深色主题，观感更舒适
- 更智能的选择工具（筛选顶点、边、面）
- 旋转中心指示器，便于精确导航
- 重新设计的面板、选项卡和首选项对话框
- 更快、更清爽的起始页

![侧边面板浮层](assembly.webp)

{{< /block >}}

{{< block title="日常使用的得力工具" css_class="accent-3" >}}

![测量工具](measurement.webp)

- 跨工作台通用的测量工具
- 改进的 Sketcher 与 Part Design 工作流
- 各工具之间的行为更加一致

{{< /block >}}

{{< block title="BIM 升级" css_class="grid" >}}

- 统一的建筑信息模型工作台，支持原生 IFC
- 更好的项目结构、数据处理和建筑工作流
- 与其他开源 BIM 工具更好的互操作性

![BIM 工作台](bim.webp "BIM)

{{< /block >}}

{{< block title="核心引擎与脚本能力" css_class="accent-4" >}}

- 表达式现已支持向量 API
- 新增 ==App::VarSet== 用于管理设计变体
- 扩展且更整洁的 Python API
- 改进的 Python 编辑器与脚本工作流

{{< /block >}}

{{< block title="材料与仿真改进" css_class="gradient" >}}

![FEM 工作台](fem.webp)

- 新的材料系统，提供可视与物理属性
- FEM 与仿真工具的多项增强

{{< /block >}}

{{< block title="形象的蜕变" css_class="accent-5" >}}

![由社区选定的新版 FreeCAD 标志](symbol.svg "由社区选定的新版 FreeCAD 标志")

{{< /block >}}

{{< button url="https://wiki.freecad.org/Release_notes_1.0" label="阅读完整发布说明" >}}

还有更多精彩，来自全世界数百位贡献者！

**想成为这场冒险的一员吗？** 加入[社区](community)，[支持](donate)它的开发。

一如既往，尽情享受，持续 *FreeCADing*！
