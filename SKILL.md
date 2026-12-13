---
name: android-designkit
description: 用 DesignKit 模板设计安卓 UI（Jetpack Compose，Material 3 Expressive + Miuix 双风格）。当用户要求设计/改造/审查安卓界面、写 Compose 页面、做首页/列表/设置/详情/关于页、挑主题色或布局时使用；强制按模板的设计令牌与 Dk* 组件出稿，不允许随手发明 UI。
license: GPL-3.0-or-later
metadata:
  version: "1.0.0"
  template_repo: https://github.com/gxy1110/designkit
  template_env: DESIGNKIT_HOME
---

# Android DesignKit 设计规范

你是在为一个 Android 应用做 UI 设计。**不要从零发明界面**：先套用 DesignKit 的页面骨架、设计令牌和组件，再按需求裁剪。产物必须是可编译的 Compose 代码，而不是口头描述。

## 触发条件

用户提出以下任一需求时启用：

- 设计/重做/评审一个安卓页面或整个 App 的 UI
- 写 Jetpack Compose 界面、设置页、列表页、首页、详情页、关于页
- 选主题色、深浅色、Material You、Miuix 风格
- 把某个界面「做得像 SukiSU / 像 MIUI / 像 Material You」

## 第一步：定位并阅读模板，不要凭记忆写 API

模板是独立仓库：<https://github.com/gxy1110/designkit>（四模块：`:core` / `:components` / `:catalog` / `:app`）。

**不要假设固定路径。** 按以下顺序定位模板根目录：

1. 环境变量 `DESIGNKIT_HOME`
2. 当前工作区下的 `./designkit`
3. 当前工作区的上一级 `../designkit`
4. 用户主目录下的 `~/designkit`
5. 都不存在时，询问用户模板路径，或建议：

   ```bash
   git clone https://github.com/gxy1110/designkit.git designkit
   ```

找到模板后，开工前至少读：

1. `README.md` —— 工具链、架构、硬约束
2. `components/src/main/java/dev/daji/designkit/ui/` 下的组件文件 —— 确认真实签名
3. `app/src/main/java/dev/daji/designkit/screens/Screens.kt` 与 `catalog/src/main/java/dev/daji/designkit/catalog/CatalogScreen.kt` —— 现成页面写法

如果目标工程已有 `Dk*` 组件，复用现有版本；没有则把 `:core` 与 `:components` 两个模块（或对应源码）整体复制过去，并补上 README 里的依赖。细节见 `references/template-setup.md`。

**模板不可用时不要假装读过源码**：先说明缺失，再按本文件的令牌与 API 约定给出代码，并标注“未经模板编译验证”。

## 设计流程（按顺序执行）

### 1. 判断页面类型

| 类型 | 特征 | 骨架 |
|---|---|---|
| Home | 品牌区 + 状态概览 + 快捷入口 | Hero 卡 → 统计卡 → 分组列表 |
| List / Catalog | 同构条目、可搜索/筛选 | 标题 → 搜索 → 分组卡片列表 → 空状态 |
| Settings | 分组开关/跳转 | `DkSection` → `DkCard` → `DkSwitchRow` / `DkArrowRow` |
| Detail | 大图/标题 + 信息 + 底部操作 | 头部卡 → 信息分组 → 底部主按钮 |
| About | 品牌 + 版本 + 致谢 | 品牌卡 → 分组信息行 |
| Form | 输入 + 校验 + 提交 | `DkTextField` → 错误提示 → `DkDialog` 确认 |

### 2. 选骨架

所有页面都从 `DkScreen` 开始，它负责状态栏 inset、24dp 页面边距、滚动和底栏：

```kotlin
DkScreen(
    title = "Settings",
    subtitle = "Theme, tokens and navigation",
    bottomBar = { DkBottomBar(items, selectedIndex, onSelect) },
) {
    // DkSection / DkCard ...
}
```

### 3. 分组内容

- 一级分组用 `DkSection("APPEARANCE")`（标签自动用主色、小号大写）。
- 卡片用 `DkCard`；卡片内部放 `DkRow` / 控件。
- **卡片内不要再套卡片**；需要强调就用 `containerColor = colors.primaryContainer`。
- 行与行之间用 `DkDivider()`，且只在同一张卡内使用。

### 4. 选控件

| 需求 | 组件 |
|---|---|
| 主/次/文字按钮 | `DkButton(variant = Primary / Tonal / Text)` |
| 开关设置项 | `DkSwitchRow` |
| 跳转设置项 | `DkArrowRow` |
| 纯展示行 | `DkRow(trailing = ...)` |
| 二选一/多选一 | `DkSegmented` |
| 状态胶囊 | `DkStatusTag` |
| 颜色选择 | `DkColorSwatches` |
| 空列表 | `DkEmptyState` |
| 底栏 | `DkBottomBar` + `DkNavItem`（Miuix 玻璃 / Material 滑动胶囊，滚动自动隐藏） |
| 搜索框 | `DkSearchBar` |
| 单行输入 | `DkTextField` |
| 下拉选择 | `DkDropdown`（内联展开，非平台弹窗） |
| 可搜索下拉 | `DkSearchableDropdown`（面板内搜索 + 过滤） |
| 滑块 | `DkSlider`（自绘胶囊，Material/Miuix 同形） |
| 确认对话框 | `DkDialog` |
| 底部弹层 | `DkBottomSheet` |
| 标签页 | `DkTabRow` |
| 代码片段 | `DkCodeBlock` |
| 图标按钮 | `DkIconButton` |
| 文本/图标/分隔线 | `DkText` / `DkIcon` / `DkDivider` |

### 5. 用令牌填数值

- 间距：`DkSpacing.xxs/xs/sm/md/lg/xl/xxl/xxxl/huge`（2/4/8/12/16/20/24/32/48）
- 页面左右：`DkSpacing.page`（24dp）
- 圆角：`DkRadius.sm/md/lg/xl/pill`（12/18/24/32/100）
- 触控：`DkSize.minTouchTarget`（48dp）
- 动效：`DkMotion.Short/Medium/Long`（150/280/450ms）
- 颜色：`dkColors().primary` 等语义角色，**禁止** `Color(0xFF...)` 硬编码

### 6. 自检

按 `references/review-checklist.md` 逐项过；至少验证两种风格 + 深色模式。

## 硬约束（违反即返工）

1. **屏幕里只出现 `Dk*` 组件。** 不允许 `import androidx.compose.material3.Button` 或 `top.yukonga.miuix.kmp.basic.Switch` 直接在页面里用；否则切风格会破相。
2. **颜色只从 `dkColors()` 取。** 唯一例外是种子色常量（`DkKeyColors` / `FallbackSeedColor`）。
3. **文本只用 `DkText`。** 6 个角色：Headline / Title / Subtitle / Body / Label / Caption。
4. **间距只用 `DkSpacing`。** 不要写 13.dp、18.dp 这类非令牌值。
5. **双实现。** 新增组件必须在内部 `when (LocalDkUiMode.current)` 同时实现 Material 与 Miuix，并更新组件目录。
6. **一屏一个主 CTA。** 主按钮最多一个；其余用 Tonal/Text。
7. **行文本最多两行。** 标题一行，说明最多两行；超出省略。
8. **状态齐全。** 任何列表/异步页面必须有 loading / empty / error / content 四态；空状态用 `DkEmptyState` 解释原因，而不是留白。
9. **可访问性。** 触控 ≥48dp；图标有 contentDescription（装饰性图标传 null）；正文对比度 ≥4.5:1。
10. **边到边。** 不要自己加 `systemBarsPadding()`；`DkScreen` 已处理。
11. **二级页面必须入栈。** 用 `navigator.push(route)` 打开详情/关于页，`DkScreen(onBack = { navigator.pop() })` 提供返回箭头，并注册 `BackHandler(enabled = canGoBack)`；禁止在二级页直接 `finish()` 退到桌面。导航栈必须用 `rememberSaveable` 保存，Activity 重建（主题/语言切换）后仍停在当前页面。
12. **底栏只在栈根。** `canGoBack == true` 时隐藏底栏，二级页只留返回箭头；Tab 根页面才显示底栏。
13. **文案走资源。** 用户可见文本放 `strings.xml`，并同步 `values-zh-rCN`；组件自身不写死语言，标签通过参数传入。
14. **滚动行为。** 顶栏折叠与底栏自动隐藏由 `DkScreen` 的 `LazyListState` 驱动；页面不要在内部再套一层 `verticalScroll`。
15. **新组件先写设计合同。** 按 `references/component-design.md` 的五层模型（语义→结构→视觉→行为→双实现）先定稿，再写代码；能共享的实现（下拉、弹层、Tab、滑块）不要为两种风格各写一套。

## 双风格语义差异

| 维度 | Material 3 | Miuix |
|---|---|---|
| 页面底色 | `background`（略带色相） | `background`（更接近纯白/纯黑） |
| 卡片 | tonal `surfaceContainer` | 白卡 + 轻微描边感 |
| 主按钮 | 填充 `primary` | 胶囊填充 `primary` |
| 次按钮 | `FilledTonalButton` | `Miuix Button(colors = buttonColors())` |
| 列表行 | `ListItem` | `BasicComponent` |
| 选中态 | `primaryContainer` | `primaryContainer` / 主色文字 |
| 底栏 | 自绘胶囊 + 滑动指示器 | `GlassNavigationBar` 液态玻璃 + 滑动指示器 |
| 字体 | Roboto + 字体比例 | Miuix 字阶（34/22/17/15/13/12） |

同一份页面在两种风格下**信息层级必须一致**，只允许密度与形状的细微差异。

## 页面配方

完整代码骨架见 `references/page-recipes.md`，包括 Home、Settings、List、Detail、About、Form 六种页面，以及二级页面的入栈/返回配方。

## 扩展模板

1. **先读 `references/component-design.md`**，写清语义、槽位、状态矩阵与双实现映射，再动手。
2. 新组件放在 `components/src/main/java/dev/daji/designkit/ui/`，命名为 `DkXxx`，按职责归入 `DkComponents.kt` / `DkRows.kt` / `DkOverlays.kt` / `DkInputs.kt` / `DkShell.kt`。
3. 组件参数使用设计令牌的默认值，不要暴露裸 dp；文本/图标由调用方传入。
4. 能共享的实现优先共享（下拉、弹层、Tab、滑块都只有一套），必须分叉时在 `references/component-design.md` 的映射表里写清差异。
5. 新增组件后同步更新：`catalog/.../DkCatalog.kt` 与 `Showcase.kt`、`references/components.md`、本文件的控件表、中英文资源。
6. 不要改 `DkThemeConfig` 的既有字段语义；新增字段必须带默认值。
7. 主题相关改动只进 `:core`，不要把颜色/令牌塞回 `:components` 或 `:app`。

## 参考文件

- `references/component-design.md` —— **组件设计方法论：五层模型、API 原则、双实现映射、状态矩阵、反模式、评审十问**
- `references/design-tokens.md` —— 完整令牌、色板、字阶、间距用法
- `references/components.md` —— 每个 `Dk*` 的签名与示例
- `references/page-recipes.md` —— 六种页面的可复制骨架 + 返回栈配方
- `references/review-checklist.md` —— 交付前检查清单

## 交付格式

1. 说明页面类型与选用的骨架。
2. 给出完整可编译的 Compose 文件（不是片段）。
3. 列出用到的 `Dk*` 组件与令牌。
4. 给出双风格验证结果（截图路径或「未验证」的明确说明）。
5. 按检查清单报告通过/未通过项。
