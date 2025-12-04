from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Header, Footer, Label

from tui_framework.widgets import ComplexDataTable


class TuiApp(App):
    """A Textual application to manage TUI."""

    CSS_PATH = "app.css"
    BINDINGS = [("d", "toggle_dark", "Toggle dark mode"), ("q", "quit", "Quit")]

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Container(ComplexDataTable(), Label("No row selected."))
        yield Footer()

    def on_mount(self) -> None:
        """Event handler called when widget is added to the app."""
        table = self.query_one(ComplexDataTable)
        table.add_row("Name", "test-volume", key="Name")
        table.add_row("Mountpoint", "/mnt/test", key="Mountpoint")
        table.add_row("Size", "10G", key="Size")
        table.add_row("Read-only", "False", key="Read-only")

    def on_complex_data_table_row_selected(
        self, event: ComplexDataTable.RowSelected
    ) -> None:
        """Event handler called when a row is selected in the ComplexDataTable."""
        label = self.query_one(Label)
        row_data = event.table.get_row(event.row_key)
        label.update(f"Selected row: {row_data}")

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.dark = not self.dark

if __name__ == "__main__":
    app = TuiApp()
    app.run()
