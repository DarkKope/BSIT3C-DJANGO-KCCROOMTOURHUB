from django.forms.widgets import ClearableFileInput


class KccClearableFileInput(ClearableFileInput):
    """Compact file widget used by the tour scene inline."""

    template_name = "widgets/kcc_clearable_file.html"
    show_filename = True
    clear_checkbox_label = "Remove"
