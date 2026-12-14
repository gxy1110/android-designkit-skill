# 按用途定位组件

控件在 `dev.daji.designkit.ui`，主题在 `dev.daji.designkit.core.theme`。下表列出常用参数及容易混淆的行为。选好组件后，在正在使用的模板中核对重载和默认值，例如在工程根目录运行 `rg -n -A 16 '^fun DkScreen\(' components/src/main`。

## 页面与底栏

| 调用位置 | 接口和选择依据 |
|---|---|
| `DkShell.kt` | `DkScreen(title, ...)` 管理安全区、折叠标题、内容滚动和可选底栏。`onBack` 提供紧凑返回栏，同时传本地化的 `backContentDescription`。`actions` 可放标题旁的操作 |
| 短页 | 尾随 `content` 为 `ColumnScope`。`subtitle` 放简短说明，标题和内容区避免重复同一段文案 |
| 长页 | `lazyContent` 为 `LazyListScope`，指定后取代普通 `content`。传 `listState` 绑定页面位置。需要组合上下文的资源值在 `item` 内或作用域外读取 |
| 独立根页 | `bottomBar = { DkBottomBar(items, selectedIndex, onSelect) }`。`DkNavItem(label, icon)` 需要本地化文字及向量图标 |
| 横向翻页 | 根页传 `chromeState`，Pager 外放唯一 `DkBottomBar`。`glass` 指定材质，`pageOffset` 传浮点页位置。共享可见性及页面取样的接线参照 `MainActivity.kt` |
| 内容留底 | 指定 `bottomBar` 或 `chromeState` 时自动留出悬浮栏空间，详情页通常都不传。`contentBottomPadding` 覆盖系统导航区上方留白，谨慎覆盖，避免固定值在其他导航模式失效 |

## 分组和行

- `DkSection(title)` 带标题与区块间距。多行组成一个连续列表时，在区块中放一个 `Column`，里面排列 `DkGroupItem(index, count)`。长列表可以直接用惰性条目逐行输出。`index` 从零开始，`count` 是筛选后的同组行数。组件处理 Miuix 的连续卡片和 Material 的分段圆角，行间不再附加空隙。
- `DkCard` 用于独立状态或操作区，可指定 `containerColor`、`contentPadding` 和 `cornerRadius`（默认 `DkRadius.lg`）。可点击的 Miuix 状态卡可传 `press = DkCardPress.Tilt`，信息块可用 `DkCardPress.Sink`，Material 保留原生按压反馈。行组件已包含左右留白。旧模板若缺少 `DkGroupItem`，可以用 `DkCard(contentPadding = PaddingValues(0.dp))` 包裹多行，按需插入 `DkDivider()`。
- `DkRow(title, summary = ..., leadingIcon = ..., trailing = ...)` 展示信息。`trailing` 优先于箭头。跳转用 `DkArrowRow(title, onClick)`。整行切换用 `DkSwitchRow(title, checked, onCheckedChange)`，禁用时文字区与开关都应不可操作。
- `DkText` 选择 `style` 与语义色。底栏等紧凑控件可按需指定 `lineHeight`，同时检查大字体和多语言的上下裁切。`DkIcon` 的装饰图标传空描述，`DkIconButton(imageVector, contentDescription, onClick)` 传可朗读的动作名。常用向量见 `DkIcons`，分组逻辑见 `DkRows.kt`。

## 操作和输入

| 意图 | 组件 | 注意事项 |
|---|---|---|
| 单次执行 | `DkButton(text, onClick, variant = ...)` | `DkButtonVariant.Primary / Tonal / Text` 依重要性选择，可选 `enabled` 与 `leadingIcon` |
| 二值、范围 | `DkSwitch`、`DkSlider` | 滑块用 `valueRange`、`steps` 与 `onValueChangeFinished`。即时预览与昂贵写入分开 |
| 枚举值 | `DkSegmented(options, selected, onSelect, label = ...)` | 选项可为枚举或其他类型，标签由调用方本地化。长选项换行困难时考虑下拉 |
| 选择主题色 | `DkColorSwatches(colorsList, selected, onSelect)` | 颜色值用 ARGB Int。检查滚动和选中标记 |
| 输入与搜索 | `DkTextField(value, onValueChange)`、`DkSearchBar(value, onValueChange)` | 第二者提供清除操作。传 `placeholder` 和适用的 `clearContentDescription` |
| 少量选项 | `DkDropdown(label, selected, options, onSelect)` | 选中值和选项均为字符串。若业务标识与显示文字不同，映射回稳定标识 |
| 较多选项 | `DkSearchableDropdown` | 同上，另传 `placeholder`、`clearContentDescription` 和 `emptyText`。`maxVisibleOptions` 用于估算选项区的高度上限。保留全部匹配项，超出可见范围时在选项区内滚动。旧模板若使用 `take` 截断结果，先检查末项是否可达 |
| 同页内容切换 | `DkTabRow(tabs, selectedIndex, onSelect)` | 在局部切换内容，页面级导航使用 `DkBottomBar` |

## 反馈与详情

- `DkStatusTag(text, color = ...)` 保持短标签。`DkEmptyState(title, description, icon = ...)` 描述原因和下一步。
- `DkDialog(visible, title, message, confirmLabel, onConfirm, onDismiss, dismissLabel = ...)` 适合有后果的确认操作。`DkBottomSheet(visible, onDismiss, title)` 用于相关选项或补充操作。显示状态由调用方控制。
- `DkCodeBlock(code, codeLabel = ..., copyLabel = ...)` 显示可复制代码，两个标签都用本地化资源。
- 示例调用参考 `catalog/.../CatalogScreen.kt` 与 `Showcase.kt`。实现分别查 `DkComponents.kt`、`DkInputs.kt` 和 `DkOverlays.kt`。
