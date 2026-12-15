package designkit.examples

import androidx.compose.foundation.layout.Column
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.semantics.disabled
import androidx.compose.ui.semantics.semantics
import dev.daji.designkit.ui.DkArrowRow
import dev.daji.designkit.ui.DkGroupItem
import dev.daji.designkit.ui.DkOpacity
import dev.daji.designkit.ui.DkRow
import dev.daji.designkit.ui.DkSwitchRow

/**
 * 在宿主的账号设置页中使用。由宿主通过 stringResource 提供两行标题，
 * 例如“接收通知” / “Notifications”和“隐私设置” / “Privacy settings”。
 * 通知写入期间可将 [canChangeNotifications] 设为 false，隐私入口仍可用。
 * 仅在隐私页不可访问时将 [onOpenPrivacy] 设为 null。
 */
@Composable
fun AccountPreferencesContent(
    notificationsLabel: String,
    privacyLabel: String,
    notificationsEnabled: Boolean,
    onNotificationsChange: (Boolean) -> Unit,
    onOpenPrivacy: (() -> Unit)?,
    modifier: Modifier = Modifier,
    canChangeNotifications: Boolean = true,
) {
    Column(modifier = modifier) {
        DkGroupItem(index = 0, count = 2) {
            DkSwitchRow(
                title = notificationsLabel,
                checked = notificationsEnabled,
                onCheckedChange = onNotificationsChange,
                enabled = canChangeNotifications,
            )
        }
        DkGroupItem(index = 1, count = 2) {
            if (onOpenPrivacy != null) {
                DkArrowRow(title = privacyLabel, onClick = onOpenPrivacy)
            } else {
                DkRow(
                    title = privacyLabel,
                    modifier = Modifier
                        .alpha(DkOpacity.Disabled)
                        .semantics(mergeDescendants = true) { disabled() },
                )
            }
        }
    }
}
