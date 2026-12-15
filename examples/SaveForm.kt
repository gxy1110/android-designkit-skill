package designkit.examples

import androidx.compose.foundation.layout.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import dev.daji.designkit.ui.*

/** Content slot for a route that already supplies DkTheme, DkScreen and back handling. */
@Composable
fun SaveForm(
    label: String, text: String, onChange: (String) -> Unit, validationError: String?,
    busy: Boolean, failure: String?, submitLabel: String, retryLabel: String, onSubmit: () -> Unit,
) {
    DkCard {
        DkFormField(label, text, onChange, errorText = validationError, readOnly = busy)
        if (failure != null) DkWarningCard(failure, Modifier.padding(top = DkSpacing.md))
        Spacer(Modifier.height(DkSpacing.lg))
        if (busy) DkLoadingIndicator() else DkButton(
            text = if (failure == null) submitLabel else retryLabel,
            onClick = onSubmit, enabled = text.isNotBlank() && validationError == null,
            modifier = Modifier.fillMaxWidth(),
        )
    }
}
