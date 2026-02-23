"""
Pagination Widget for Tables
A reusable component for adding pagination to QTableWidget
"""
from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QPushButton, QLabel,
                              QComboBox, QSpacerItem, QSizePolicy)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont


class PaginationWidget(QWidget):
    """
    Reusable pagination widget for tables

    Signals:
        page_changed: Emitted when page changes (new_page, rows_per_page)
    """
    page_changed = pyqtSignal(int, int)  # (page_number, rows_per_page)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_page = 1
        self.total_pages = 1
        self.rows_per_page = 10
        self.total_rows = 0

        self.setup_ui()

    def setup_ui(self):
        """Setup the pagination UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(10)

        # Font for labels
        font = QFont("Poppins", 10)

        # Rows per page selector
        self.rows_label = QLabel("Rows per page:")
        self.rows_label.setFont(font)
        layout.addWidget(self.rows_label)

        self.rows_combo = QComboBox()
        self.rows_combo.addItems(["10", "25", "50", "100"])
        self.rows_combo.setCurrentText("10")
        self.rows_combo.setFixedWidth(80)
        self.rows_combo.setStyleSheet("""
            QComboBox {
                border: 2px solid #71CFBA;
                border-radius: 5px;
                padding: 5px;
                font-family: Poppins;
                font-size: 10px;
                background-color: white;
            }
            QComboBox:hover {
                border: 2px solid #52AB97;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox QAbstractItemView {
                border: 2px solid #71CFBA;
                selection-background-color: #52AB97;
                background-color: white;
            }
        """)
        self.rows_combo.currentTextChanged.connect(self.on_rows_per_page_changed)
        layout.addWidget(self.rows_combo)

        # Spacer
        layout.addItem(QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum))

        # Page info label
        self.page_info_label = QLabel("Page 1 of 1 (0 rows)")
        self.page_info_label.setFont(font)
        self.page_info_label.setStyleSheet("color: #555555;")
        layout.addWidget(self.page_info_label)

        # Spacer
        layout.addItem(QSpacerItem(20, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum))

        # First page button
        self.first_btn = QPushButton("⏮")
        self.first_btn.setFixedSize(35, 30)
        self.first_btn.clicked.connect(self.go_to_first_page)
        layout.addWidget(self.first_btn)

        # Previous page button
        self.prev_btn = QPushButton("◀")
        self.prev_btn.setFixedSize(35, 30)
        self.prev_btn.clicked.connect(self.go_to_previous_page)
        layout.addWidget(self.prev_btn)

        # Current page label
        self.current_page_label = QLabel("1")
        self.current_page_label.setFont(QFont("Poppins", 11, QFont.Weight.Bold))
        self.current_page_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.current_page_label.setFixedWidth(40)
        self.current_page_label.setStyleSheet("""
            background-color: #52AB97;
            color: white;
            border-radius: 5px;
            padding: 5px;
        """)
        layout.addWidget(self.current_page_label)

        # Next page button
        self.next_btn = QPushButton("▶")
        self.next_btn.setFixedSize(35, 30)
        self.next_btn.clicked.connect(self.go_to_next_page)
        layout.addWidget(self.next_btn)

        # Last page button
        self.last_btn = QPushButton("⏭")
        self.last_btn.setFixedSize(35, 30)
        self.last_btn.clicked.connect(self.go_to_last_page)
        layout.addWidget(self.last_btn)

        # Apply button styling
        button_style = """
            QPushButton {
                background-color: #71CFBA;
                border: none;
                border-radius: 5px;
                color: white;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #52AB97;
            }
            QPushButton:pressed {
                background-color: #266F5F;
            }
            QPushButton:disabled {
                background-color: #CCCCCC;
                color: #888888;
            }
        """
        self.first_btn.setStyleSheet(button_style)
        self.prev_btn.setStyleSheet(button_style)
        self.next_btn.setStyleSheet(button_style)
        self.last_btn.setStyleSheet(button_style)

        self.update_buttons_state()

    def set_total_rows(self, total_rows):
        """
        Set the total number of rows and update pagination

        Args:
            total_rows: Total number of rows in the dataset
        """
        self.total_rows = total_rows
        self.total_pages = max(1, (total_rows + self.rows_per_page - 1) // self.rows_per_page)

        # Reset to page 1 if current page is out of bounds
        if self.current_page > self.total_pages:
            self.current_page = 1

        self.update_ui()

    def update_ui(self):
        """Update all UI elements"""
        self.current_page_label.setText(str(self.current_page))

        # Calculate visible range
        start_row = (self.current_page - 1) * self.rows_per_page + 1
        end_row = min(self.current_page * self.rows_per_page, self.total_rows)

        if self.total_rows == 0:
            self.page_info_label.setText("No data")
        else:
            self.page_info_label.setText(
                f"Showing {start_row}-{end_row} of {self.total_rows} rows"
            )

        self.update_buttons_state()

    def update_buttons_state(self):
        """Enable/disable buttons based on current page"""
        self.first_btn.setEnabled(self.current_page > 1)
        self.prev_btn.setEnabled(self.current_page > 1)
        self.next_btn.setEnabled(self.current_page < self.total_pages)
        self.last_btn.setEnabled(self.current_page < self.total_pages)

    def go_to_first_page(self):
        """Go to first page"""
        if self.current_page != 1:
            self.current_page = 1
            self.update_ui()
            self.page_changed.emit(self.current_page, self.rows_per_page)

    def go_to_previous_page(self):
        """Go to previous page"""
        if self.current_page > 1:
            self.current_page -= 1
            self.update_ui()
            self.page_changed.emit(self.current_page, self.rows_per_page)

    def go_to_next_page(self):
        """Go to next page"""
        if self.current_page < self.total_pages:
            self.current_page += 1
            self.update_ui()
            self.page_changed.emit(self.current_page, self.rows_per_page)

    def go_to_last_page(self):
        """Go to last page"""
        if self.current_page != self.total_pages:
            self.current_page = self.total_pages
            self.update_ui()
            self.page_changed.emit(self.current_page, self.rows_per_page)

    def on_rows_per_page_changed(self, text):
        """Handle rows per page change"""
        self.rows_per_page = int(text)
        self.current_page = 1  # Reset to first page
        self.total_pages = max(1, (self.total_rows + self.rows_per_page - 1) // self.rows_per_page)
        self.update_ui()
        self.page_changed.emit(self.current_page, self.rows_per_page)

    def get_current_page(self):
        """Get current page number"""
        return self.current_page

    def get_rows_per_page(self):
        """Get rows per page"""
        return self.rows_per_page

    def get_offset(self):
        """Get offset for database queries (for SQL LIMIT/OFFSET)"""
        return (self.current_page - 1) * self.rows_per_page