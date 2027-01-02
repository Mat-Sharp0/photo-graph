from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QLabel, QMainWindow, QSplitter, QVBoxLayout, QWidget

from photo_graph.gui.panels import ConsolePanel, EditorPanel, OutputPanel


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PhotoGraph")
        self.resize(1200, 800)

        self._setup_ui()
        self._create_actions()
        self._create_menu_bar()
        self._create_status_bar()

    def _setup_ui(self) -> None:
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        main_splitter = QSplitter(Qt.Orientation.Horizontal)

        self.editor = EditorPanel()

        right_splitter = QSplitter(Qt.Orientation.Vertical)

        self.output = OutputPanel()
        self.console = ConsolePanel()

        right_splitter.addWidget(self.output)
        right_splitter.addWidget(self.console)

        main_splitter.addWidget(self.editor)
        main_splitter.addWidget(right_splitter)

        main_splitter.setSizes([840, 360])
        right_splitter.setSizes([400, 400])

        main_splitter.setHandleWidth(5)
        right_splitter.setHandleWidth(5)

        main_splitter.setChildrenCollapsible(False)
        right_splitter.setChildrenCollapsible(False)

        main_layout.addWidget(main_splitter)

    def _create_actions(self) -> None:
        self.open_action = QAction("Open", self)
        self.open_action.setShortcut(QKeySequence.StandardKey.Open)

        self.save_action = QAction("Save", self)
        self.save_action.setShortcut(QKeySequence.StandardKey.Save)

        self.exit_action = QAction("Exit", self)
        self.exit_action.setShortcut(QKeySequence.StandardKey.Quit)

        self.new_node_action = QAction("New node", self)
        self.new_node_action.setShortcut(QKeySequence(Qt.Key.Key_Space))
        self.new_node_action.setShortcutContext(
            Qt.ShortcutContext.WidgetWithChildrenShortcut
        )

        self.run_action = QAction("Run", self)
        self.run_action.setShortcut(Qt.Key.Key_F5)

        self.exit_action.triggered.connect(self.close)  # type: ignore
        self.new_node_action.triggered.connect(self.editor.graph.toggle_node_search)  # type: ignore

        self.editor.addAction(self.new_node_action)



    def _create_menu_bar(self) -> None:
        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")
        file_menu.addAction(self.open_action)
        file_menu.addAction(self.save_action)

        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)

        edit_menu = menu_bar.addMenu("Edit")  # noqa: F841
        view_menu = menu_bar.addMenu("View")  # noqa: F841
        run_menu = menu_bar.addMenu("Run")
        run_menu.addAction(self.run_action)
        terminal_menu = menu_bar.addMenu("Terminal")  # noqa: F841
        help_menu = menu_bar.addMenu("Help")  # noqa: F841

    def _create_status_bar(self) -> None:
        status_bar = self.statusBar()

        self.error_label = QLabel("🛑 0")
        self.warning_label = QLabel("⚠️ 0")
        self.info_label = QLabel("ⓘ 0")
        self.execution_label = QLabel("Ready")

        status_bar.addWidget(self.error_label)
        status_bar.addWidget(self.warning_label)
        status_bar.addWidget(self.info_label)

        status_bar.addPermanentWidget(self.execution_label)

    def set_error_count(self, count: int) -> None:
        self.error_label.setText(f"🛑 {count}")

    def set_warning_count(self, count: int) -> None:
        self.warning_label.setText(f"⚠️ {count}")

    def set_info_count(self, count: int) -> None:
        self.info_label.setText(f"ⓘ {count}")

    def set_execution_status(self, status: str) -> None:
        self.execution_label.setText(status)
