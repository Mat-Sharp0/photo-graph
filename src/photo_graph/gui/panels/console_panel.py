from PySide6.QtGui import QColor, QTextCharFormat, QTextCursor
from PySide6.QtWidgets import QPlainTextEdit, QVBoxLayout, QWidget


class ConsolePanel(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.console = QPlainTextEdit()
        self.console.setReadOnly(True)
        self.console.setPlaceholderText("No messages yet...")
        self.console.setMaximumBlockCount(1000)

        layout.addWidget(self.console)

        self.setStyleSheet("""
            QWidget {
                background-color: #D4A36A;
            }

            QPlainTextEdit {
                background-color: #253746;
                color: white;
                border: none;
            }
        """)

    def append_message(self, message: str, color: str = "#FFFFFF") -> None:
        cursor = self.console.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)

        text_format = QTextCharFormat()
        text_format.setForeground(QColor(color))
        cursor.insertText(message + "\n", text_format)

        self.console.setTextCursor(cursor)
        self.console.ensureCursorVisible()

    def clear(self) -> None:
        self.console.clear()
