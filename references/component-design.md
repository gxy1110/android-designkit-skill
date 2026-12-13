# DesignKit 组件设计思路

这份文档回答一个问题：**在 DesignKit 里，一个新组件从想法到合并，应该经过哪些设计判断。**
组件不是“把 Material 控件包一层”，而是一份**可执行的设计合同**：语义、结构、视觉、行为、双实现，五者缺一不可。

---

## 1. 先回答四个问题

写代码前先写清楚，写不出来就说明还没想明白：

| 问题 | 产出 |
|---|---|
| 用户要完成什么任务？ | 一句话语义，例如“在两项互斥选项间切换” |
| 信息层级是什么？ | 主标题 / 说明 / 前置图标 / 尾部动作 / 内容区，各槽位的优先级 |
| 需要哪些状态？ | default / pressed / selected / disabled / loading / error / empty |
| 两种风格下哪些必须一致？ | 结构、尺寸、状态语义、触控区；哪些可以不同？ | 圆角、描边、字重等微观差异 |

**反例**：先画一个漂亮的开关，再想“它用在哪”。这会把组件做成孤立的视觉物件，页面只能围着它拼。

---

## 2. 五层设计模型

| 层 | 要决定的事 | 交付物 |
|---|---|---|
| 语义层 | 解决什么任务、何时用/不用、替代方案 | 组件名 + 一句用途 + 使用边界 |
| 结构层 | 槽位、密度、触控区、是否可滚动 | 结构草图 / 槽位表 |
| 视觉层 | 颜色角色、字号角色、圆角、间距、描边 | 只引用 `DkColors` / `DkTextStyle` / `DkSpacing` / `DkRadius` |
| 行为层 | 受控状态、点击/拖拽/长按、禁用、完成回调 | 状态矩阵 + 回调契约 |
| 双实现层 | Material 与 Miuix 各自怎么画、哪些共享 | `when (LocalDkUiMode.current)` 两条路径 |

> 前四层与平台无关；只有第五层才允许出现 `material3` / `miuix` 的 import。

---

## 3. API 设计七原则

### 3.1 语义命名，不暴露平台

```kotlin
// ✅
DkTextField(value, onValueChange, placeholder)
DkBottomSheet(visible, onDismiss, title) { ... }

// ❌
DkOutlinedTextField(...)   // 名字绑定了 Material
DkMiuixDialog(...)         // 名字绑定了实现
```

### 3.2 状态受控

组件不持有业务状态；调用方传 `value` / `checked` / `selected`，组件只回调。

```kotlin
DkSwitch(checked = enabled, onCheckedChange = { enabled = it })
DkSlider(value = opacity, onValueChange = { opacity = it })
```

只有纯 UI 的临时状态（下拉是否展开、搜索词）才允许内部 `remember`。

### 3.3 默认值来自令牌

```kotlin
// ✅
contentPadding: PaddingValues = PaddingValues(DkSpacing.lg)
cornerRadius: Dp = DkRadius.lg

// ❌
contentPadding: PaddingValues = PaddingValues(13.dp)
```

### 3.4 文案与图标由调用方传入

组件不写死中文或英文；默认值只用于开发预览，并在文档里标注“调用方应传本地化文案”。

```kotlin
DkCodeBlock(code = snippet, codeLabel = stringResource(R.string.code), copyLabel = stringResource(R.string.copy))
```

### 3.5 变体用枚举，不用模式参数

```kotlin
// ✅
DkButton(text, onClick, variant = DkButtonVariant.Tonal)

// ❌
DkButton(text, onClick, uiMode = DkUiMode.Miuix)   // 把实现泄漏给页面
```

### 3.6 Slot 优先于布尔开关

与其加 `showLeadingIcon: Boolean`、`showSubtitle: Boolean` 一路膨胀，不如开放 `leading: @Composable (() -> Unit)?`、`subtitle: String?`。空值即不显示。

### 3.7 向后兼容

新增参数必须带默认值；不要改已有参数的语义。破坏性变更走版本号与迁移说明。

---

## 4. 双实现映射

| 结构 | Material 路径 | Miuix 路径 | 必须一致 |
|---|---|---|---|
| 页面 | `background` | `background` | 边距、滚动、inset |
| 卡片 | `Card` + `surfaceContainer` | `Card` + `surfaceContainer` | 24dp 圆角、16dp 内边距 |
| 文本 | `MaterialTheme.typography` | Miuix 字阶 | 六个角色、层级 |
| 按钮 | `Button` / `FilledTonalButton` / `TextButton` | `Button(buttonColorsPrimary)` / `Button(buttonColors)` / 自绘文字按钮 | 高度、圆角、强调级数 |
| 行 | `ListItem` | `BasicComponent` | 左右 16dp、上下 12dp、两行上限 |
| 开关 | `Switch` | `Switch` | 触控区、选中语义 |
| 滑块 | 平台默认是竖条 thumb | 胶囊 + 圆钮 | **DesignKit 改为共用自绘胶囊**，避免两种风格割裂 |
| 输入 | `OutlinedTextField` | 自绘 `BasicTextField` 胶囊 | 圆角、内边距、聚焦色 |
| 对话框/弹层 | `Dialog + DkCard` | 同左 | 完全共用，只有配色随主题 |
| 下拉 | 内联展开 | 同左 | 完全共用 |
| 标签页 | 自绘下划线 | 同左 | 完全共用 |
| 底栏 | 共用 `FloatingBottomBar` + `drawBackdrop` | 同左 | 位置、尺寸、玻璃开关、滑动指示器 |

规则：**共享的是解剖结构与状态，不是每个像素。** 允许字重、描边、模糊等微观差异；不允许出现“Material 是横条、Miuix 是圆钮”这种层级错位。

底栏是这条规则的基准实现：直接复用 SukiSU 的 `FloatingBottomBar` 结构（等宽槽位、单手势所有者、`drawBackdrop` 玻璃、`pageOffset` 连续指示器），并把 `Lens.kt` / `Vibrancy.kt` 原样移植到 `ui/liquid`。不要再为某个风格单独发明第二套底栏。

---

## 5. 状态矩阵

每个交互组件都要在文档里写全这张表：

| 状态 | 视觉 | 行为 |
|---|---|---|
| Default | 语义色 + 默认高度 | 可点击/可拖拽 |
| Pressed | 按下反馈（颜色/缩放） | 触发回调 |
| Selected | `primaryContainer` 或主色文字/指示器 | 再次点击的语义（切换/无操作） |
| Disabled | `onSurfaceVariant` 35% 或 `disabled*` | 不响应，语义仍可读 |
| Loading | 骨架/进度，保留原高度 | 阻止重复提交 |
| Error | `error` 色 + 说明 | 提供重试 |
| Empty | `DkEmptyState` | 解释原因，不给假数据 |

列表/异步页面必须四态齐全：loading / empty / error / content。

---

## 6. 视觉常量

| 项 | 值 |
|---|---|
| 最小触控 | 48dp |
| 单行控件高度 | 48–56dp |
| 图标 | 24dp（小图标 18dp） |
| 卡片圆角 | 24dp |
| 胶囊圆角 | 100dp |
| 行内边距 | 水平 16dp，垂直 12dp |
| 分节标签 | `Label` 角色，主色 |
| 分隔线 | `outline` 18% |
| 选中指示器 | 3dp 高，主色 |

所有值必须来自 `DkSpacing` / `DkRadius` / `DkSize`，禁止裸 dp。

---

## 7. 动效

| 场景 | 时长 | 曲线 |
|---|---|---|
| 按压反馈 | 150ms | 默认 spring |
| 展开/收起（下拉、弹层） | 280ms | `spring()` |
| 页面/底栏进出 | 450ms | slide + fade |
| 指示器移动 | spring | `animateDpAsState` |

原则：

- 只给“状态变化”加动画，不给滚动中的每一帧加动画。
- 顶栏折叠这类连续值直接用滚动偏移驱动，不要再套 `animate*AsState`。
- 动画不能改变布局占位（用 `AnimatedVisibility` 而不是手动改 padding）。

### 滚动性能（实测教训）

- **不要在最外层 composition 读 `firstVisibleItemScrollOffset`。** 每帧重组整页（包括内容 lambda）会让列表“粘手”。把读取放进顶栏内部的 `derivedStateOf`，只在 `graphicsLayer` / `drawBehind` / `layout` 阶段消费。
- **不要每帧改标题字号或顶栏高度。** 字号变化会触发文本重测量，高度变化会让 `LazyColumn` 每帧重新布局。标题用固定字号 + `graphicsLayer` 缩放，顶栏高度固定，副标题用阈值触发的一次性 `AnimatedVisibility`。
- **长页面拆成多个 `LazyColumn` item。** 整页塞进一个 `item` 会让所有组件同时组合；按 section 或 card 分组后只组合视口附近内容。
- **玻璃/背景采样在底栏隐藏时暂停。** 全屏 `layerBackdrop` 每帧都要录制一次，是滚动掉帧的主要来源之一；底栏不可见时不要挂这个 modifier。
- 用 `adb shell dumpsys gfxinfo <pkg>` 看 50/90/99th percentile；只有截图不够，滚动必须看帧数据。

---

## 8. 可访问性

- 触控 ≥48dp；图标按钮必须有 `contentDescription`（装饰性传 null）。
- 语义角色：可点击用 `clickable`，选择用 `selectable`/`Role.Tab`，滑块用 `progressBarRangeInfo` + `setProgress`。
- 正文对比度 ≥4.5:1，辅助文字 ≥3:1。
- RTL：用 `start/end`，滑块/指示器按 `LayoutDirection` 翻转。
- 字体放大 1.3x 不截断关键信息；行说明最多两行。

---

## 9. 文档与画廊

每个新组件必须同时交付四样东西：

1. **API**：签名、参数含义、默认值、回调契约。
2. **Catalog 条目**：`id`、名称、分类、一句描述、可复制代码片段。
3. **可交互 demo**：至少覆盖 default / selected / disabled 中两种状态。
4. **验收截图**：Material 与 Miuix 各一张，深色至少一张。

缺任何一项都不算“完成”。

---

## 10. 新组件落地流程

1. 写设计合同：语义、槽位、状态矩阵、双实现映射。
2. 决定共享还是分叉：能共用的（下拉、弹层、Tab、滑块）优先共用；必须分叉的（行、按钮）明确映射表。
3. 实现 `DkXxx`：默认值来自令牌，文本/图标由调用方传。
4. 补状态：disabled、pressed、selected、空态。
5. 补 Catalog 条目 + 中英文资源 + demo。
6. 跑 `assembleDebug`，双风格截图。
7. 按 `review-checklist.md` 逐项过。
8. 更新 README、`components.md`、本文件（若新增原则）。

---

## 11. 反模式

1. 页面直接 `import androidx.compose.material3.*` 画 UI。
2. 硬编码 `Color(0xFF...)`。
3. 裸 dp（13dp、18dp、22dp）。
4. 组件参数暴露 `UiMode` 或平台名。
5. 用平台 Popup/AlertDialog，导致两套风格样式分裂。
6. 页面持有两套实现（`XxxMaterial` + `XxxMiuix`）。
7. 只做默认态，不做 disabled/empty/error。
8. 空列表留白，不用 `DkEmptyState`。
9. 卡片套卡片。
10. 长文本不设 `maxLines`，把列表撑高。
11. 只在一个风格下截图验收。
12. 新组件没有 Catalog 条目与代码片段。

---

## 12. 评审十问

1. 这个组件的用户任务能用一句话说清吗？
2. 名称是语义的，还是绑定了某个平台？
3. 状态是受控的吗？临时 UI 状态是否收敛在组件内部？
4. 默认值是否全部来自令牌？
5. 文案与图标是否由调用方传入？
6. Material 与 Miuix 的解剖结构一致吗？哪些差异是有意的？
7. 状态矩阵是否齐全？disabled 与 error 真的验证过吗？
8. 触控区、对比度、RTL、字体放大是否通过？
9. Catalog 条目、代码片段、双风格截图是否齐全？
10. 这次新增是否破坏了已有 API 或已有页面？
