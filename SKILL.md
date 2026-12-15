---
name: android-designkit
description: 用 DesignKit 设计、实现和评审 Jetpack Compose 界面，适用于 SukiSU 风格移植、Material 3 Expressive 与 Miuix 双主题、液态玻璃底栏、折叠顶栏和 Pager 动效调校。
license: GPL-3.0-or-later
metadata:
  version: "3.0.0"
  template_version: "1.0.0"
  template_repo: https://github.com/gxy1110/designkit
  template_env: DESIGNKIT_HOME
---

# Android DesignKit

先确认本次目标。评审时定位问题、证据和影响，设计时给出信息层级和交互状态，要求实现时直接在目标工程中改动并验证。沿用产品文案、导航和数据源。示例应用的首页统计、四个 Tab、主题开关都可按任务裁剪。

## 先确定产品边界

先读[设计原则与视觉对照](references/design.md)。从用户要完成的动作决定首屏内容。沿用宿主的品牌、数据、路由和语言。四个标签、首页数字、状态卡装饰、主题切换器都属于示例应用。只有确实有此需求时才采用。移植 SukiSU 时限于 UI 与交互，保留来源署名。

## 找到基准

优先用目标工程正在编译的 `Dk*` 组件。在源码包根目录，`designkit/` 是模板，`source/SukiSU/manager/` 是原版参考。单独安装技能后，可从 `DESIGNKIT_HOME`、当前目录及相邻的 `designkit/` 寻找模板。需要接入新工程时读[模板接入](references/template-setup.md)。

- 查实际调用链。在 `app/.../MainActivity.kt` 看偏好与语言，在 `DesignKitApp.kt` 看分页、导航和状态归属，在 `components/.../ui/` 核对函数签名、默认值和被调用的分支。旧截图、README 或未调用的函数可能来自另一版。
- 要还原原版时，记录参考版本、主题、悬浮开关和对应画面。对比同一操作前、中、后的布局与反馈。移植 UI 结构、材质和交互，保留目标工程的业务边界。缺少原版或设备时明确可验证的范围。

独立安装可查 [1.0.0 API 快照](references/api.json)，按函数名检索参数与默认值。它只覆盖公开 Dk 函数与布局令牌。遇到冲突先核对宿主源码。维护这套模板或升级技能时按[版本检查与交付](references/maintenance.md)验证，普通产品接入无需修改技能仓库。

## 按任务选读

| 任务 | 从哪里开始 | 需要作出的判断 |
|---|---|---|
| 重排页面、设计新页 | [页面配方](references/page-recipes.md) | 用户打开页面首先确认什么，接下来做什么，哪些信息可放进详情 |
| 选色、密度、字阶、圆角 | [设计令牌](references/design-tokens.md) | 哪些区域需要突出，两种主题的留白和表面如何区分 |
| 平板、分屏、字体放大、读屏 | [响应式与无障碍](references/adaptive.md) | 谁持有选择，何时切换侧栏，屏幕缩小时能否继续操作 |
| 选控件、查 API | [组件索引](references/components.md) | 页面壳是否已有，列表是否需要惰性组合，用户如何修改状态 |
| 新增或改造控件 | [组件设计](references/component-design.md) | 共享哪些语义，哪里需要主题分支，禁用、取消和重建后会怎样 |
| 玻璃、拖拽、翻页、滚动 | [原版对照与动效诊断](references/glass-motion.md) | 取样来自哪一层，谁在驱动位移，抬手和取消各提交几次 |
| 验收、回归 | [检查与截图对照](references/review-checklist.md) | 哪个操作能复现偏差，用什么证据说明修复 |

## 实现时的关键约定

1. 同一份页面使用 `DkTheme`、`dkColors()` 与 `Dk*` 控件。主题差异放在令牌或组件内。已有布局能表达目标时，直接组合 Compose 的 `Row`、`Column`、`Box` 等布局原语。
2. 每条路由只有一层负责滚动和系统边距的页面壳。已有 `DkScreen` 的内容槽只填内容。长列表用 `lazyContent`，同一页不再叠加纵向滚动。紧凑根页共享一条底栏，宽屏可改用侧栏，详情页沿用返回栈。
3. 用真实的长标题、空数据和窄屏检查层级。优先保留状态、数值、主要操作和可读说明，必要时将横排改为纵排。带行内边距的控件嵌入卡片时检查缩进是否叠加。
4. 用项目资源提供文案、返回和清除等按钮描述。切换主题、语言或恢复进程后，当前页、滚动位置与需要保留的输入仍应对应同一数据。
5. 只报告实际做过的验证。静态截图可对齐位置，动画要看操作过程，性能结论要有同条件帧数据。交付时说明有意保留的设计差异和未测项。
