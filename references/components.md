# DesignKit 组件 API

包名 `dev.daji.designkit.ui`（主题在 `dev.daji.designkit.core.theme`）。以下签名与 v0.1 源码一致。

## 模块位置

| 模块 | 内容 |
|---|---|
| `:core` | `DkTheme`、`DkThemeConfig`、色彩模式、调色板、Material/Miuix 主题实现 |
| `:components` | 本文件所有 `Dk*` 组件、令牌、`dkColors()` |
| `:catalog` | `CatalogScreen` 组件画廊 |
| `:app` | `MainActivity`、Home / Settings / About 示例页 |

依赖方向：`:app` → `:catalog` / `:components` / `:core`；`:catalog` → `:components` → `:core`。

## 页面骨架

### DkScreen

```kotlin
@Composable
fun DkScreen(
    title: String,
    modifier: Modifier = Modifier,
    subtitle: String? = null,
    onBack: (() -> Unit)? = null,
    backContentDescription: String = "Back",
    listState: LazyListState = rememberLazyListState(),
    bottomBar: (@Composable () -> Unit)? = null,
    content: @Composable ColumnScope.() -> Unit,
)
```

负责：状态栏 inset、24dp 页面边距、可滚动内容、折叠大标题、底栏槽位、返回箭头（`onBack != null` 时显示）。**不要**在页面里再加 `verticalScroll` 或 `systemBarsPadding`。

`listState` 由导航层按路由持有，用于保留每个页面的滚动位置；普通页面用默认值即可。

### DkSection / DkCard

```kotlin
DkSection(title = "APPEARANCE") { ... }       // 上边距 24dp，标签用主色
DkCard(
    modifier = Modifier,
    onClick: (() -> Unit)? = null,
    containerColor: Color = Color.Unspecified, // 默认 surfaceContainer
    contentPadding: PaddingValues = PaddingValues(DkSpacing.lg),
) { ... }
```

同一卡片内的行之间加 `DkDivider()`；卡片内禁止再套 `DkCard`。

## 控件

```kotlin
DkButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    variant: DkButtonVariant = DkButtonVariant.Primary, // Primary / Tonal / Text
    enabled: Boolean = true,
    leadingIcon: ImageVector? = null,
)

DkSwitch(checked: Boolean, onCheckedChange: (Boolean) -> Unit, modifier, enabled = true)

DkStatusTag(text: String, modifier = Modifier, color: Color = dkColors().primary)

fun <T> DkSegmented(
    options: List<T>,
    selected: T,
    onSelect: (T) -> Unit,
    modifier: Modifier = Modifier,
    label: (T) -> String,
)

DkColorSwatches(colorsList: List<Int>, selected: Int, onSelect: (Int) -> Unit, modifier)

DkEmptyState(title: String, description: String, modifier, icon: ImageVector = Icons.Filled.Star)
```

## 行

```kotlin
DkRow(
    title: String,
    modifier: Modifier = Modifier,
    summary: String? = null,
    leadingIcon: ImageVector? = null,
    trailing: (@Composable () -> Unit)? = null,
    onClick: (() -> Unit)? = null,
    showArrow: Boolean = onClick != null,
)

DkSwitchRow(title, checked, onCheckedChange, modifier, summary = null, leadingIcon = null, enabled = true)

DkArrowRow(title, onClick, modifier, summary = null, leadingIcon = null)
```

- 行内标题一行、说明最多两行。
- `trailing` 优先于自动箭头；需要自定义右侧内容时传它并把 `showArrow` 设为 false。
- `DkSwitchRow` 的整行可点，点击与开关等价。

## 导航

```kotlin
data class DkNavItem(val label: String, val icon: ImageVector)

DkBottomBar(
    items: List<DkNavItem>,
    selectedIndex: Int,
    onSelect: (Int) -> Unit,
    modifier: Modifier = Modifier,
    glass: Boolean = true,
    pageOffset: Float = selectedIndex.toFloat(),
)
```

- 只有一套实现：`glass` 只切换表面（`drawBackdrop` 或实心），`DampedDragAnimation`、1.2× 按压缩放、胶囊挤压回弹在两种模式下一致。
- 玻璃透镜由 ghost 内容层提供：隐藏行用 `alpha(0f) + layerBackdrop` 录内容，透镜用 `combinedBackdrop(page, ghost) + lens` 采样；ghost 行不要再跟随 1.2× 缩放，否则会撑出 layer 边界、被采样成白色横条。
- 指示器 1.39× 放大允许溢出 64dp 底栏（外层不要加 `clip`）。
- `pageOffset` 传入 `pagerState.currentPage + currentPageOffsetFraction`，胶囊随手指连续移动；点击 item 由调用方 `animateScrollToPage`。
- 只在栈根显示；滚动自动隐藏由 `DkChromeState` 在共享 bar 与各 Tab 页之间同步。

## 文本与图标

```kotlin
DkText(
    text: String,
    modifier: Modifier = Modifier,
    style: DkTextStyle = DkTextStyle.Body, // Headline/Title/Subtitle/Body/Label/Caption
    color: Color = Color.Unspecified,      // 省略时按角色取语义色
    maxLines: Int = Int.MAX_VALUE,
    overflow: TextOverflow = Clip,
    fontSize: TextUnit? = null,            // 仅供组件内部动画使用，页面不要传
    fontWeight: FontWeight? = null,
)

DkIcon(
    imageVector: ImageVector,
    contentDescription: String? = null,
    modifier: Modifier = Modifier,
    tint: Color = Color.Unspecified,       // 省略时取 LocalContentColor
)

DkIconButton(
    imageVector: ImageVector,
    contentDescription: String?,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    tint: Color = Color.Unspecified,
)

DkDivider(modifier = Modifier, color = dkColors().outline.copy(alpha = 0.18f))

object DkIcons { home, catalog, settings, about, search, star, favorite, check, person, warning, close, back }
```

图标优先用 `DkIcons` 或 `androidx.compose.material.icons.Icons.Filled.*`；**不要**引入 `material-icons-extended`（体积大），需要更多图标时在 `DkIcons` 里补。

## 输入与反馈

```kotlin
DkTextField(
    value: String,
    onValueChange: (String) -> Unit,
    modifier: Modifier = Modifier,
    placeholder: String = "",
    leadingIcon: ImageVector? = null,
    trailingIcon: (@Composable () -> Unit)? = null,
    singleLine: Boolean = true,
)

DkSearchBar(
    value: String,
    onValueChange: (String) -> Unit,
    modifier: Modifier = Modifier,
    placeholder: String = "Search",
    clearContentDescription: String = "Clear",
)

DkDialog(
    visible: Boolean,
    title: String,
    message: String,
    confirmLabel: String,
    onConfirm: () -> Unit,
    onDismiss: () -> Unit,
    dismissLabel: String? = null,
)

DkCodeBlock(
    code: String,
    modifier: Modifier = Modifier,
    codeLabel: String = "CODE",
    copyLabel: String = "Copy",
)

DkSlider(
    value: Float,
    onValueChange: (Float) -> Unit,
    modifier: Modifier = Modifier,
    valueRange: ClosedFloatingPointRange<Float> = 0f..1f,
    steps: Int = 0,
    enabled: Boolean = true,
    onValueChangeFinished: (() -> Unit)? = null,
)

DkSearchableDropdown(
    label: String,
    selected: String,
    options: List<String>,
    onSelect: (String) -> Unit,
    modifier: Modifier = Modifier,
    placeholder: String = "Search",
    emptyText: String = "No match",
    enabled: Boolean = true,
    maxVisibleOptions: Int = 6,
)
```

- `DkTextField`：Material 用 `OutlinedTextField`，Miuix 用同等圆角/内边距的自绘 `BasicTextField`；不要绕过它直接用 `TextField`。
- `DkDialog`：两种风格都由 DesignKit 绘制，按钮顺序固定为「取消（可选）→ 确认」，确认按钮用 Primary。
- `DkCodeBlock`：等宽字体、横向滚动、复制按钮；`codeLabel` / `copyLabel` 由调用方传本地化文案。
- `DkSlider`：**自绘胶囊滑块**，Material 与 Miuix 同形（Material 3 Expressive 默认的竖条 thumb 与 Miuix 圆钮差异过大）；支持点击定位、拖拽、RTL、`steps` 分步与 `progressBarRangeInfo` 无障碍语义。
- `DkSearchableDropdown`：展开面板内置 `DkSearchBar`，按 `maxVisibleOptions` 截断（默认 6）；无匹配时显示 `emptyText`；选中项打勾。

## 下拉 / 弹层 / 标签页

```kotlin
DkDropdown(
    label: String,
    selected: String,
    options: List<String>,
    onSelect: (String) -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
)

DkBottomSheet(
    visible: Boolean,
    onDismiss: () -> Unit,
    title: String,
    modifier: Modifier = Modifier,
    content: @Composable ColumnScope.() -> Unit,
)

DkTabRow(
    tabs: List<String>,
    selectedIndex: Int,
    onSelect: (Int) -> Unit,
    modifier: Modifier = Modifier,
)
```

- `DkDropdown` 在布局内展开选项，不用平台 Popup；选中项右侧打勾，未选中项不显示箭头。
- `DkBottomSheet` 使用全屏 `Dialog` + 遮罩 + 顶部圆角卡片，自动 `navigationBarsPadding()`；点击遮罩关闭。
- `DkTabRow` 下划线用弹簧动画移动；标签文字最多一行，建议 2–4 个 Tab。
- 三者都不依赖 MaterialTheme/MiuixTheme 的组件默认值，切风格不会破相。

## 主题

```kotlin
DkTheme(uiMode: DkUiMode = LocalDkUiMode.current,
        config: DkThemeConfig = LocalDkThemeConfig.current,
        content: @Composable () -> Unit)

DkThemeConfig(
    colorMode: DkColorMode = DkColorMode.SYSTEM,
    keyColor: Int = 0,
    paletteStyle: DkPaletteStyle = DkPaletteStyle.TonalSpot,
    colorSpec: ColorSpec.SpecVersion = ColorSpec.SpecVersion.SPEC_2025,
    pureBlack: Boolean = false,
)

dkColors(): DkColors
```

## 反例

```kotlin
// ❌ 页面直接依赖 Material 控件，切到 Miuix 会破相
import androidx.compose.material3.Button
Button(onClick = {}) { Text("OK") }

// ✅
DkButton(text = "OK", onClick = {})

// ❌ 硬编码颜色
Text("Hi", color = Color(0xFF6750A4))

// ✅
DkText("Hi", style = DkTextStyle.Body, color = dkColors().primary)

// ❌ 非令牌间距
Modifier.padding(13.dp)

// ✅
Modifier.padding(DkSpacing.md)
```
