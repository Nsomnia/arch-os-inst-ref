from textual.widgets import DataTable
from textual.message import Message


class ComplexDataTable(DataTable):
    """A widget to display and interact with complex data structures."""

    class RowSelected(Message):
        """Event sent when a row is selected."""

        def __init__(self, table: "ComplexDataTable", row_key: str) -> None:
            self.table = table
            self.row_key = row_key
            super().__init__()

    def on_mount(self) -> None:
        """Event handler called when widget is added to the app."""
        self.add_column("Key")
        self.add_column("Value")
        self.cursor_type = "row"

    def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
        """Event handler called when a row is selected."""
        self.post_message(self.RowSelected(self, event.row_key))
