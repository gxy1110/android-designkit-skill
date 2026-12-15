# 从页面任务到 Compose

先决定最重要的确认信息和动作，再安排其余内容。参考 SukiSU 时，匹配对应风格的首页和设置页。保留目标应用的真实数据和操作。没有统计需求的工具页可以直接从常用操作开始。

| 页面 | 推荐阅读顺序 | 窄屏或大字体时 |
|---|---|---|
| 首页 | 当前状态与原因 → 与状态有关的指标 → 高频入口 | 指标标签与数值可上下排。少用重复品牌、技术栈列表和纯装饰数字 |
| 设置 | 高频偏好 → 相关选项 → 低频说明 | 选项过长时从分段选择换成下拉或详情。行尾放控件，解释移至行下 |
| 目录或列表 | 搜索或筛选 → 结果 → 详情 | 分组随筛选结果更新，清空搜索可恢复。无结果时解释如何撤销当前条件 |
| 详情 | 名称 → 当前状态 → 核心信息 → 可执行操作 | 简短标题放顶栏，完整名称或长描述在正文允许换行 |
| 关于 | 产品、版本和用途 → 致谢、协议、支持入口 | 长许可文字独立可滚动，版本取构建信息。区分根 Tab 与设置页进入的二级路由 |
| 表单 | 可见字段名 → 输入 → 行内反馈 → 提交 | 让键盘出现后仍可到达提交区，保存失败时保留输入。按操作后果决定是否需要二次确认 |

## 可复用片段

下面的片段可放在同一 Kotlin 文件。上层已提供 `DkTheme`。字符串参数从宿主资源或当前数据取得，回调接入已有导航与状态。名称以本地模板为准。旧模板若没有 `DkGroupItem`，参照[组件索引](components.md)里的兼容写法。

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyListState
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalFocusManager
import dev.daji.designkit.ui.*
```

### 首页状态或关于页的内容区

已经有 `DkScreen` 时，只插入内容。状态文案说明用户现在可以做什么。品牌页可以传产品名和版本信息。

```kotlin
@Composable
fun OverviewContent(status: String, detail: String, action: String, onOpen: () -> Unit) {
    val colors = dkColors()
    DkCard(containerColor = colors.primaryContainer, modifier = Modifier.fillMaxWidth()) {
        DkText(status, style = DkTextStyle.Title, color = colors.onPrimaryContainer)
        DkText(
            text = detail,
            modifier = Modifier.padding(top = DkSpacing.xs),
            color = colors.onPrimaryContainer,
        )
        DkButton(
            text = action,
            onClick = onOpen,
            modifier = Modifier.padding(top = DkSpacing.md),
            variant = DkButtonVariant.Tonal,
        )
    }
}
```

### 设置分组

`DkSection` 管理区块间距。把连续行放进同一个 `Column`，避免每行之间都出现卡片级的留白。

```kotlin
@Composable
fun AppearanceContent(
    heading: String,
    glassLabel: String,
    glass: Boolean,
    onGlassChange: (Boolean) -> Unit,
    paletteLabel: String,
    onOpenPalette: () -> Unit,
) {
    DkSection(title = heading) {
        Column {
            DkGroupItem(index = 0, count = 2) {
                DkSwitchRow(glassLabel, checked = glass, onCheckedChange = onGlassChange)
            }
            DkGroupItem(index = 1, count = 2) {
                DkArrowRow(paletteLabel, onClick = onOpenPalette)
            }
        }
    }
}
```

### 可搜索的长列表

宿主按路由保存搜索词和 `listState`，让它们在进入详情、切换主题和重建后一起恢复。下面的示例接收完整的本地列表，按标题或摘要匹配。每个 `id` 在列表中唯一且稳定。占位提示和清除按钮的描述由宿主从字符串资源读取。

```kotlin
data class DirectoryEntry(val id: String, val title: String, val summary: String?)

@Composable
fun DirectoryPage(
    title: String,
    entries: List<DirectoryEntry>,
    query: String,
    onQueryChange: (String) -> Unit,
    searchHint: String,
    clearLabel: String,
    emptyTitle: String,
    emptyHint: String,
    listState: LazyListState,
    onOpen: (String) -> Unit,
    chrome: DkChromeState? = null,
) {
    val focus = LocalFocusManager.current
    val matches = remember(entries, query) {
        val term = query.trim()
        if (term.isEmpty()) entries else entries.filter {
            it.title.contains(term, ignoreCase = true) ||
                it.summary.orEmpty().contains(term, ignoreCase = true)
        }
    }
    DkScreen(
        title = title,
        listState = listState,
        chromeState = chrome,
        lazyContent = {
            item(key = "search") {
                DkSearchBar(
                    value = query,
                    onValueChange = { next ->
                        onQueryChange(next)
                        listState.requestScrollToItem(0)
                    },
                    placeholder = searchHint,
                    clearContentDescription = clearLabel,
                    modifier = Modifier.padding(bottom = DkSpacing.md),
                )
            }
            if (matches.isEmpty()) {
                item(key = "empty") {
                    DkEmptyState(emptyTitle, emptyHint, icon = DkIcons.search)
                }
            }
            itemsIndexed(matches, key = { _, entry -> "row:${entry.id}" }) { index, entry ->
                DkGroupItem(index = index, count = matches.size) {
                    DkArrowRow(
                        title = entry.title,
                        summary = entry.summary,
                        onClick = {
                            focus.clearFocus()
                            onOpen(entry.id)
                        },
                    )
                }
            }
        },
    )
}
```

只在用户修改或清空搜索词时请求回到第一项。若改用 `LaunchedEffect(query)` 在进入页面时重置列表，从详情返回也会跳到顶部。远端搜索可由宿主直接提供匹配结果，忽略过期响应。加载结束后再显示空态，失败时提供原因和重试入口。

### 详情中的编辑表单

宿主根据当前输入传入错误与保存状态。实际业务中，提交成功后再返回父页，提交失败时允许修改。

```kotlin
@Composable
fun EditDetailPage(
    title: String,
    backLabel: String,
    nameLabel: String,
    name: String,
    onNameChange: (String) -> Unit,
    error: String?,
    saveLabel: String,
    saving: Boolean,
    onSave: () -> Unit,
    onBack: () -> Unit,
) {
    DkScreen(title = title, onBack = onBack, backContentDescription = backLabel) {
        DkCard(modifier = Modifier.fillMaxWidth()) {
            DkText(nameLabel, style = DkTextStyle.Subtitle)
            DkTextField(
                value = name,
                onValueChange = onNameChange,
                modifier = Modifier.padding(top = DkSpacing.sm),
            )
            if (error != null) {
                DkText(error, color = dkColors().error, style = DkTextStyle.Caption)
            }
            DkButton(
                text = saveLabel,
                enabled = name.isNotBlank() && error == null && !saving,
                onClick = onSave,
                modifier = Modifier.fillMaxWidth().padding(top = DkSpacing.lg),
            )
        }
    }
}
```

## 接入返回栈和共享底栏

模板导航代码位于 `app/src/main/java/dev/daji/designkit/`。按宿主已有导航方式复用以下约定。

- `navigation/DkNavigator.kt` 中的 `rememberDkNavigator()` 保存路由键。切 Tab 更新根路由，打开二级页用 `push`。系统返回和顶栏箭头共用 `pop`。有二级页时不要让后台 Pager 的回调清掉栈。
- `navigation/DkScrollPositions.kt` 按路由键保存列表位置。把详情 ID 纳入键，区分同名根 Tab 和它的二级入口，避免互相覆盖位置。过滤后的结果数量改变时验证滚动锚点。
- `DesignKitApp.kt` 示范 Pager、`DkChromeState`、取样层和 `DkBottomBar` 的接线。根页传共享状态，独立二级页不传。透镜与滚动诊断见[原版对照](glass-motion.md)。
