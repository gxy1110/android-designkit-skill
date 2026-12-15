package designkit.examples

import androidx.compose.foundation.lazy.LazyListState
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.runtime.Composable
import dev.daji.designkit.ui.*

data class Source(val id: String, val title: String, val detail: String)

/** Host retains stable IDs even when order, language, or the visible filter changes. */
@Composable
fun SelectionPage(
    title: String,
    backLabel: String,
    rows: List<Source>,
    selected: Set<String>,
    listState: LazyListState,
    enabled: Boolean,
    onChange: (Set<String>) -> Unit,
    onBack: () -> Unit,
    empty: @Composable () -> Unit,
) {
    DkScreen(
        title = title, onBack = onBack, backContentDescription = backLabel,
        listState = listState, lazyContent = {
            if (rows.isEmpty()) item("empty") { empty() }
            itemsIndexed(rows, key = { _, row -> "source:" + row.id }) { index, row ->
                DkGroupItem(index, rows.size) {
                    DkCheckboxRow(
                        row.title, row.id in selected,
                        { checked -> onChange(if (checked) selected + row.id else selected - row.id) },
                        summary = row.detail, enabled = enabled,
                    )
                }
            }
        },
    )
}
