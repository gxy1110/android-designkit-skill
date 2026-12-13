# DesignKit 页面配方

五种页面的可复制骨架。所有配方都遵守：`DkScreen` → `DkSection` → `DkCard` → `DkRow`，只用 `Dk*` 组件。

## 1. Home（品牌 + 概览 + 入口）

```kotlin
@Composable
fun HomeScreen(onOpenSettings: () -> Unit) {
    val colors = dkColors()

    DkCard(
        containerColor = colors.primaryContainer,
        contentPadding = PaddingValues(DkSpacing.xl),
    ) {
        DkText("DesignKit", style = DkTextStyle.Headline, color = colors.onPrimaryContainer)
        Spacer(Modifier.height(DkSpacing.sm))
        DkText(
            "One source, two design languages.",
            style = DkTextStyle.Body,
            color = colors.onPrimaryContainer.copy(alpha = 0.85f),
        )
        Spacer(Modifier.height(DkSpacing.lg))
        Row(horizontalArrangement = Arrangement.spacedBy(DkSpacing.sm)) {
            DkStatusTag("2 styles", color = colors.onPrimaryContainer)
            DkStatusTag("1 codebase", color = colors.onPrimaryContainer)
        }
    }

    Spacer(Modifier.height(DkSpacing.md))
    Row(horizontalArrangement = Arrangement.spacedBy(DkSpacing.md)) {
        StatCard("12+", "Components", Modifier.weight(1f))
        StatCard("7", "Color modes", Modifier.weight(1f))
    }

    DkSection("QUICK ACTIONS") {
        DkCard(contentPadding = PaddingValues(0.dp)) {
            DkArrowRow("Open settings", onClick = onOpenSettings, leadingIcon = DkIcons.settings)
            DkDivider()
            DkArrowRow("Tune the theme", onClick = onOpenSettings, leadingIcon = DkIcons.star)
        }
    }
}
```

要点：Hero 卡只用 `primaryContainer`；统计卡两列；入口不超过 4 行。

## 2. Settings（分组开关）

```kotlin
@Composable
fun SettingsScreen(
    dark: Boolean,
    onDarkChange: (Boolean) -> Unit,
    uiMode: DkUiMode,
    onUiModeChange: (DkUiMode) -> Unit,
) {
    DkSection("APPEARANCE") {
        DkCard {
            DkText("UI style", style = DkTextStyle.Label)
            Spacer(Modifier.height(DkSpacing.sm))
            DkSegmented(
                options = DkUiMode.entries,
                selected = uiMode,
                onSelect = onUiModeChange,
                label = { if (it == DkUiMode.Material) "Material" else "Miuix" },
            )
        }
        DkCard(contentPadding = PaddingValues(0.dp)) {
            DkSwitchRow("Dark mode", dark, onDarkChange, summary = "Independent of the system")
        }
    }

    DkSection("TOKENS") {
        DkCard(contentPadding = PaddingValues(0.dp)) {
            TokenRow("Page gutter", "24dp")
            DkDivider()
            TokenRow("Card radius", "24dp")
        }
    }
}
```

要点：一个设置分区一张卡；开关行不加箭头；跳转行用 `DkArrowRow`。

## 3. List / Catalog（同构列表 + 空态）

```kotlin
@Composable
fun ModuleListScreen(items: List<Module>) {
    if (items.isEmpty()) {
        DkSection("MODULES") {
            DkCard {
                DkEmptyState(
                    title = "No modules installed",
                    description = "Install a module and it will appear here.",
                    icon = DkIcons.catalog,
                )
            }
        }
        return
    }

    DkSection("MODULES") {
        DkCard(contentPadding = PaddingValues(0.dp)) {
            items.forEachIndexed { index, item ->
                DkRow(
                    title = item.name,
                    summary = item.description,
                    leadingIcon = DkIcons.catalog,
                    trailing = { DkStatusTag(if (item.enabled) "Enabled" else "Disabled") },
                    onClick = { /* open detail */ },
                )
                if (index != items.lastIndex) DkDivider()
            }
        }
    }
}
```

要点：条目多时把 `Column` 换成 `LazyColumn`，但卡片的视觉分组保持不变；空态必须解释原因。

## 4. Detail（头部 + 信息 + 主操作）

```kotlin
@Composable
fun DetailScreen(item: Item, onPrimaryAction: () -> Unit) {
    val colors = dkColors()

    DkCard(contentPadding = PaddingValues(DkSpacing.xl)) {
        DkText(item.title, style = DkTextStyle.Title)
        Spacer(Modifier.height(DkSpacing.xs))
        DkText(item.subtitle, style = DkTextStyle.Caption, color = colors.onSurfaceVariant)
        Spacer(Modifier.height(DkSpacing.md))
        DkStatusTag(item.status)
    }

    DkSection("DETAILS") {
        DkCard(contentPadding = PaddingValues(0.dp)) {
            DkRow("Version", trailing = { DkText(item.version, style = DkTextStyle.Caption) })
            DkDivider()
            DkRow("Size", trailing = { DkText(item.size, style = DkTextStyle.Caption) })
        }
    }

    Spacer(Modifier.height(DkSpacing.xxl))
    DkButton("Install", onClick = onPrimaryAction, modifier = Modifier.fillMaxWidth())
}
```

要点：主操作只在页面末尾出现一次；详情行右侧用 Caption，不用按钮。

## 5. About（品牌 + 致谢）

```kotlin
@Composable
fun AboutScreen() {
    DkCard(contentPadding = PaddingValues(DkSpacing.xl)) {
        DkText("DesignKit", style = DkTextStyle.Headline)
        DkText("Version 0.1.0", style = DkTextStyle.Caption)
        Spacer(Modifier.height(DkSpacing.md))
        DkText("Dual-style Android UI foundation.", style = DkTextStyle.Body)
    }

    DkSection("BUILT WITH") {
        DkCard(contentPadding = PaddingValues(0.dp)) {
            TechRow("Jetpack Compose", "UI runtime")
            DkDivider()
            TechRow("Miuix", "Design language B")
        }
    }
}
```

## 6. Form（输入 + 校验 + 提交）

```kotlin
@Composable
fun RenameScreen(
    name: String,
    onNameChange: (String) -> Unit,
    onSave: () -> Unit,
) {
    var showConfirm by remember { mutableStateOf(false) }

    DkSection("NAME") {
        DkCard {
            DkTextField(
                value = name,
                onValueChange = onNameChange,
                placeholder = stringResource(R.string.rename_placeholder),
                leadingIcon = DkIcons.person,
            )
            Spacer(Modifier.height(DkSpacing.md))
            DkText(
                text = stringResource(R.string.rename_hint),
                style = DkTextStyle.Caption,
            )
        }
    }

    DkSection("ACTIONS") {
        DkCard(contentPadding = PaddingValues(0.dp)) {
            DkArrowRow(
                title = stringResource(R.string.rename_confirm),
                summary = stringResource(R.string.rename_confirm_summary),
                leadingIcon = DkIcons.check,
                onClick = { showConfirm = true },
            )
        }
    }

    DkDialog(
        visible = showConfirm,
        title = stringResource(R.string.rename_dialog_title),
        message = stringResource(R.string.rename_dialog_message),
        confirmLabel = stringResource(R.string.rename_dialog_confirm),
        dismissLabel = stringResource(R.string.rename_dialog_cancel),
        onConfirm = {
            showConfirm = false
            onSave()
        },
        onDismiss = { showConfirm = false },
    )
}
```

要点：错误提示放在字段下方（Caption + `colors.error`）；保存动作先弹 `DkDialog` 确认；所有文案走资源。

## 7. 二级页面与返回栈

```kotlin
sealed interface Route {
    data object Home : Route
    data object Settings : Route
    data class Detail(val id: String) : Route
}

class Navigator(initial: Route) {
    val stack = mutableStateListOf(initial)
    val current get() = stack.last()
    val canGoBack get() = stack.size > 1
    fun push(route: Route) = stack.add(route)
    fun pop() = if (canGoBack) stack.removeAt(stack.lastIndex) else false
}

@Composable
fun App() {
    val navigator = remember { Navigator(Route.Home) }

    BackHandler(enabled = navigator.canGoBack) { navigator.pop() }

    DkScreen(
        title = titleFor(navigator.current),
        onBack = if (navigator.canGoBack) ({ navigator.pop() }) else null,
        bottomBar = if (!navigator.canGoBack) {
            { DkBottomBar(items, selected, onSelect) }
        } else {
            null
        },
    ) {
        when (val route = navigator.current) {
            Route.Home -> HomeScreen(onOpenDetail = { navigator.push(Route.Detail(it)) })
            Route.Settings -> SettingsScreen(onOpenAbout = { navigator.push(Route.Detail("about")) })
            is Route.Detail -> DetailContent(route.id)
        }
    }
}
```

要点：

- 返回箭头与系统返回键走同一个 `pop()`；二级页不要 `finish()`。
- 底栏只在 `!canGoBack` 时显示，避免二级页出现「已选中的父 Tab」。
- 每个路由单独持有一个 `LazyListState`（`Map<Route, LazyListState>`），返回父页面时滚动位置不丢，新页面从顶部开始。
- 二级页的标题用 `DkScreen(title = ...)`，返回后自动恢复父页标题。
- 导航栈本身用 `rememberSaveable` 保存（路由序列化为字符串 key），语言/主题切换触发 Activity 重建时仍停在当前页。
- 每个 Tab 再用 `HorizontalPager` 承载，左右滑动切换；底栏传 `pageOffset = currentPage + currentPageOffsetFraction`，胶囊跟随手指。
- 底栏与各页共享 `DkChromeState`，滚动隐藏由当前页写入、共享 bar 读取；玻璃开关用 `glass` 参数传入，关闭时回退实心。

## 8. 标签页 / 下拉 / 弹层

```kotlin
@Composable
fun FiltersContent() {
    var tab by remember { mutableStateOf(0) }
    var style by remember { mutableStateOf("TonalSpot") }
    var showSheet by remember { mutableStateOf(false) }

    DkTabRow(
        tabs = listOf("Overview", "Details", "Activity"),
        selectedIndex = tab,
        onSelect = { tab = it },
    )

    DkDropdown(
        label = "Palette style",
        selected = style,
        options = listOf("TonalSpot", "Vibrant", "Expressive"),
        onSelect = { style = it },
    )

    DkButton("More filters", onClick = { showSheet = true })
    DkBottomSheet(
        visible = showSheet,
        onDismiss = { showSheet = false },
        title = "Filters",
    ) {
        DkText("Sheet content")
        DkButton("Apply", onClick = { showSheet = false }, modifier = Modifier.fillMaxWidth())
    }
}
```

要点：Tab 只切换同一页面内的内容，不要拿它当导航；下拉选项不超过 6 个，更多时改用搜索；弹层只放一组相关操作，避免整页表单。
