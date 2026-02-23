"""
ReportView.py - Professional UI components for reports
"""
from PyQt6.QtWidgets import (
    QWidget, QFrame, QLabel, QPushButton, QScrollArea, QVBoxLayout,
    QTableWidget, QHeaderView, QTableWidgetItem, QDateEdit, QComboBox, QAbstractSpinBox
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QColor, QPixmap
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import os


class ReportView:
    """View for rendering report UI components"""

    def __init__(self, section_widget):
        self.section = section_widget
        self.setup_ui()

    def setup_ui(self):
        """Setup all UI components with professional layout"""
        # Clear existing widgets
        for child in self.section.findChildren(QWidget):
            if child != self.section:
                child.deleteLater()

        # Create scroll area for the entire report content
        self.scroll_area = QScrollArea(self.section)
        self.scroll_area.setGeometry(0, 0, 900, 720)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.scroll_area.setStyleSheet("""
            QScrollArea {
                background: transparent;
                border: none;
            }
            QScrollBar:vertical {
                border: none;
                background: #f0f0f0;
                width: 10px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #52AB97;
                border-radius: 5px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #449987;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: none;
            }
        """)

        # Create content widget for scroll area
        self.content_widget = QWidget()
        self.content_widget.setStyleSheet("background: transparent;")
        self.scroll_area.setWidget(self.content_widget)

        # Title
        self.title_label = QLabel("REPORTS & ANALYTICS", self.content_widget)
        self.title_label.setGeometry(30, 30, 510, 35)
        self.title_label.setStyleSheet("font-size:28px;font-weight:bold;color:#2c3e50;border:none;")

        # Subtitle
        self.subtitle_label = QLabel("Comprehensive Business Insights & Performance Metrics", self.content_widget)
        self.subtitle_label.setGeometry(30, 60, 500, 20)
        self.subtitle_label.setStyleSheet("font-size:12px;color:#7f8c8d;border:none;")

        # ===== BUTTON STYLES =====
        self.btn_style = """
            QPushButton {
                background:#52AB97;
                color:white;
                border-radius:8px;
                font-weight:bold;
                font-size:15px;
                padding:10px;
                border:none;
            }
            QPushButton:hover { 
                background:#449987;
            }
        """

        self.active_btn_style = """
            QPushButton {
                background:#2c3e50;
                color:white;
                border-radius:8px;
                font-weight:bold;
                font-size:15px;
                padding:10px;
                border:none;
            }
        """

        # ===== FILTER BUTTONS =====
        self.btn_full = QPushButton("Full Report", self.content_widget)
        self.btn_full.setGeometry(20, 115, 140, 42)
        self.btn_full.setStyleSheet(self.active_btn_style)

        self.btn_rental = QPushButton("Car Rental", self.content_widget)
        self.btn_rental.setGeometry(175, 115, 140, 42)
        self.btn_rental.setStyleSheet(self.btn_style)

        self.btn_service = QPushButton("Service", self.content_widget)
        self.btn_service.setGeometry(330, 115, 140, 42)
        self.btn_service.setStyleSheet(self.btn_style)

        # ===== QUICK FILTER DROPDOWN =====
        self.quick_filter_label = QLabel("Quick Filter:", self.content_widget)
        self.quick_filter_label.setGeometry(485, 125, 90, 22)
        self.quick_filter_label.setStyleSheet("font-size:13px;font-weight:bold;color:#2c3e50;")

        self.quick_filter = QComboBox(self.content_widget)
        self.quick_filter.setGeometry(580, 122, 120, 28)
        self.quick_filter.addItems(["Custom Range", "Today", "This Week", "This Month", "Last Month", "Last 3 Months", "Last 6 Months", "This Year"])
        self.quick_filter.setStyleSheet("""
            QComboBox {
                background:white;
                border:2px solid #52AB97;
                border-radius:6px;
                padding:4px 8px;
                font-size:13px;
                color:#2c3e50;
                font-weight:bold;
            }
            QComboBox:hover {
                border:2px solid #449987;
            }
            QComboBox::drop-down {
                border:none;
                width:25px;
            }
            QComboBox::down-arrow {
                width:12px;
                height:12px;
            }
            QComboBox QAbstractItemView {
                background:white;
                color:#2c3e50;
                selection-background-color:#52AB97;
                selection-color:white;
                border:1px solid #52AB97;
            }
        """)

        # ===== EXPORT BUTTON =====
        self.export_btn = QPushButton("Export to PDF", self.content_widget)
        self.export_btn.setGeometry(710, 115, 170, 42)
        self.export_btn.setStyleSheet("""
            QPushButton {
                background:#2c3e50;
                color:white;
                border-radius:8px;
                font-weight:bold;
                font-size:15px;
                border:none;
            }
            QPushButton:hover {
                background:#1a252f;
            }
        """)

        # ===== DATE FILTER SECTION =====
        self.date_filter_frame = QFrame(self.content_widget)
        self.date_filter_frame.setGeometry(20, 172, 790, 42)
        self.date_filter_frame.setStyleSheet("""
            QFrame {
                background:white;
                border:2px solid #52AB97;
                border-radius:8px;
            }
        """)

        # Start Date
        self.start_date_label = QLabel("From:", self.date_filter_frame)
        self.start_date_label.setGeometry(15, 11, 50, 20)
        self.start_date_label.setStyleSheet("font-size:13px;font-weight:bold;color:#2c3e50;border:none;")

        self.start_date = QDateEdit(self.date_filter_frame)
        self.start_date.setGeometry(65, 8, 120, 26)
        self.start_date.setDate(QDate.currentDate().addMonths(-1))
        self.start_date.setCalendarPopup(True)
        self.start_date.setDisplayFormat("yyyy-MM-dd")
        self.start_date.lineEdit().setReadOnly(True)  # Prevent manual typing
        self.start_date.setStyleSheet(self._get_date_edit_style())

        # End Date
        self.end_date_label = QLabel("To:", self.date_filter_frame)
        self.end_date_label.setGeometry(200, 11, 30, 20)
        self.end_date_label.setStyleSheet("font-size:13px;font-weight:bold;color:#2c3e50;border:none;")

        self.end_date = QDateEdit(self.date_filter_frame)
        self.end_date.setGeometry(230, 8, 120, 26)
        self.end_date.setDate(QDate.currentDate())
        self.end_date.setCalendarPopup(True)
        self.end_date.setDisplayFormat("yyyy-MM-dd")
        self.end_date.lineEdit().setReadOnly(True)  # Prevent manual typing
        self.end_date.setStyleSheet(self._get_date_edit_style())

        # Filter Button
        self.filter_btn = QPushButton("Apply Filter", self.date_filter_frame)
        self.filter_btn.setGeometry(365, 8, 100, 26)
        self.filter_btn.setStyleSheet("""
            QPushButton {
                background:#52AB97;
                color:white;
                border-radius:4px;
                font-size:13px;
                font-weight:bold;
                border:none;
            }
            QPushButton:hover {
                background:#449987;
            }
        """)

        # Clear Filter Button
        self.clear_filter_btn = QPushButton("Clear Filter", self.date_filter_frame)
        self.clear_filter_btn.setGeometry(475, 8, 95, 26)
        self.clear_filter_btn.setStyleSheet("""
            QPushButton {
                background:#2c3e50;
                color:white;
                border-radius:4px;
                font-size:13px;
                font-weight:bold;
                border:none;
            }
            QPushButton:hover {
                background:#1a252f;
            }
        """)

        # Date Range Display
        self.date_range_display = QLabel("Date Range: All Records", self.date_filter_frame)
        self.date_range_display.setGeometry(580, 11, 200, 20)
        self.date_range_display.setStyleSheet("font-size:11px;color:#7f8c8d;border:none;font-weight:bold;")

        # ===== SUMMARY SECTION =====
        self.summary_frame = QFrame(self.content_widget)
        self.summary_frame.setGeometry(20, 229, 860, 130)
        self.summary_frame.setStyleSheet("""
            QFrame {
                background:#ffffff;
                border:2px solid #52AB97;
                border-radius:10px;
            }
        """)

        self.summary_title = QLabel("Summary Statistics", self.summary_frame)
        self.summary_title.setGeometry(15, 10, 830, 25)
        self.summary_title.setStyleSheet("font-size:18px;font-weight:bold;color:#2c3e50;border:none;")

        # Summary content frame
        self.summary_content = QFrame(self.summary_frame)
        self.summary_content.setGeometry(15, 45, 830, 75)
        self.summary_content.setStyleSheet("border:none;background:transparent;")

        # Summary labels will be created dynamically
        self.summary_labels = []

        # ===== GRAPH SECTION =====
        self.graph_frame = QFrame(self.content_widget)
        self.graph_frame.setGeometry(20, 374, 860, 350)
        self.graph_frame.setStyleSheet("""
            QFrame {
                background:#ffffff;
                border:2px solid #52AB97;
                border-radius:10px;
            }
        """)

        self.graph_title = QLabel("Monthly Revenue Trend", self.graph_frame)
        self.graph_title.setGeometry(15, 10, 400, 25)
        self.graph_title.setStyleSheet("font-size:16px;font-weight:bold;color:#2c3e50;border:none;")

        # Setup matplotlib figure with better proportions
        self.figure = Figure(figsize=(10, 4), facecolor='white')
        self.canvas = FigureCanvas(self.figure)
        self.canvas.setParent(self.graph_frame)
        self.canvas.setGeometry(15, 45, 830, 295)
        self.canvas.setStyleSheet("border:none;")

        # ===== TABLE SECTION =====
        self.table_label = QLabel("Detailed Transaction Records", self.content_widget)
        self.table_label.setGeometry(20, 739, 400, 25)
        self.table_label.setStyleSheet("font-size:16px;font-weight:bold;color:#2c3e50;")

        self.report_table = QTableWidget(self.content_widget)
        self.report_table.setGeometry(20, 769, 860, 200)
        self.setup_table_style()

        # Set content widget height to enable scrolling
        self.content_widget.setMinimumHeight(1000)

    def _get_date_edit_style(self):
        """Get the stylesheet for date edit widgets"""
        return """
            QDateEdit {
                background:white;
                border:1px solid #52AB97;
                border-radius:4px;
                padding:2px 5px;
                font-size:13px;
                color:#2c3e50;
            }
            QDateEdit:hover {
                border:2px solid #52AB97;
            }
            QDateEdit::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: right center;
                width: 20px;
                border-left: 1px solid #52AB97;
                background: #52AB97;
                border-top-right-radius: 4px;
                border-bottom-right-radius: 4px;
            }
            QDateEdit::drop-down:hover {
                background: #449987;
            }
            QDateEdit::down-arrow {
                image: none;
                width: 0px;
                height: 0px;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid white;
                margin-right: 2px;
            }
            QCalendarWidget QWidget {
                background: white;
                color: #2c3e50;
            }
            QCalendarWidget QToolButton {
                background: #52AB97;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 5px;
                font-weight: bold;
                font-size: 14px;
            }
            QCalendarWidget QToolButton:hover {
                background: #449987;
            }
            QCalendarWidget QToolButton::menu-indicator {
                image: none;
            }
            QCalendarWidget QMenu {
                background: white;
                color: #2c3e50;
            }
            QCalendarWidget QSpinBox {
                background: white;
                color: #2c3e50;
                selection-background-color: #52AB97;
                selection-color: white;
                border: 1px solid #52AB97;
                border-radius: 3px;
            }
            QCalendarWidget QSpinBox::up-button,
            QCalendarWidget QSpinBox::down-button {
                background: #52AB97;
                border: none;
            }
            QCalendarWidget QSpinBox::up-button:hover,
            QCalendarWidget QSpinBox::down-button:hover {
                background: #449987;
            }
            QCalendarWidget QWidget#qt_calendar_navigationbar {
                background: #52AB97;
            }
            QCalendarWidget QAbstractItemView {
                background: white;
                color: #2c3e50;
                selection-background-color: #52AB97;
                selection-color: white;
                border: 1px solid #52AB97;
                outline: none;
            }
            QCalendarWidget QAbstractItemView:enabled {
                color: #2c3e50;
            }
            QCalendarWidget QAbstractItemView:disabled {
                color: #cccccc;
            }
            QCalendarWidget QAbstractItemView:enabled:hover {
                background: #e8f5f1;
            }
            QCalendarWidget QWidget#qt_calendar_calendarview {
                background: white;
            }
            /* Remove red weekend colors */
            QCalendarWidget QTableView {
                background: white;
            }
        """

    def setup_table_style(self):
        """Setup table styling"""
        self.report_table.setShowGrid(True)
        self.report_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.report_table.setShowGrid(True)
        self.report_table.verticalHeader().setVisible(False)
        self.report_table.setAlternatingRowColors(True)
        self.report_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.report_table.horizontalHeader().setStretchLastSection(True)
        self.report_table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        self.report_table.setStyleSheet("""
            QTableWidget {
                background:#ffffff;
                alternate-background-color:#f5f5f5;
                border:2px solid #52AB97;
                border-radius:10px;
                gridline-color:#e0e0e0;
            }
            QHeaderView::section {
                background:#52AB97;
                color:white;
                font-weight:bold;
                padding:10px;
                border:1px solid #449987;
                font-size:14px;
            }
            QTableWidget::item {
                padding:8px;
                color:#2c3e50;
                font-size:13px;
            }
            QTableWidget::item:selected {
                background:#52AB97;
                color:white;
            }
        """)

    def update_button_states(self, active_button):
        """Update button visual states"""
        self.btn_full.setStyleSheet(self.active_btn_style if active_button == "full" else self.btn_style)
        self.btn_rental.setStyleSheet(self.active_btn_style if active_button == "rental" else self.btn_style)
        self.btn_service.setStyleSheet(self.active_btn_style if active_button == "service" else self.btn_style)

    def update_date_range_display(self, start_date, end_date):
        """Update the date range display"""
        if start_date and end_date:
            self.date_range_display.setText(f"Date Range: {start_date} to {end_date}")
        else:
            self.date_range_display.setText("Date Range: All Records")

    def update_summary(self, summary_data):
        """Update summary with professional layout"""
        # Clear existing labels
        for label in self.summary_labels:
            label.deleteLater()
        self.summary_labels.clear()

        # Create summary boxes
        box_width = 193
        box_height = 65
        spacing = 10
        start_x = 15

        for i, (title, value, subtitle) in enumerate(summary_data):
            x_pos = start_x + (i * (box_width + spacing))

            # Create box frame
            box = QFrame(self.summary_content)
            box.setGeometry(x_pos, 5, box_width, box_height)
            box.setStyleSheet("""
                QFrame {
                    background:#f8f9fa;
                    border:1px solid #dee2e6;
                    border-radius:8px;
                }
            """)

            # Title
            title_label = QLabel(title, box)
            title_label.setGeometry(10, 8, box_width - 20, 18)
            title_label.setStyleSheet(
                "font-size:12px;color:#6c757d;border:none;background:transparent;font-weight:bold;")

            # Value
            value_label = QLabel(value, box)
            value_label.setGeometry(10, 26, box_width - 20, 24)
            value_label.setStyleSheet(
                "font-size:20px;color:#2c3e50;border:none;background:transparent;font-weight:bold;")

            # Subtitle
            subtitle_label = QLabel(subtitle, box)
            subtitle_label.setGeometry(10, 48, box_width - 20, 14)
            subtitle_label.setStyleSheet("font-size:10px;color:#868e96;border:none;background:transparent;")

            # IMPORTANT: Show all widgets explicitly
            box.show()
            title_label.show()
            value_label.show()
            subtitle_label.show()

            self.summary_labels.extend([box, title_label, value_label, subtitle_label])

        # Force update the summary content frame
        self.summary_content.update()

    def update_table(self, headers, data):
        """Update table with data"""
        self.report_table.clear()
        self.report_table.setColumnCount(len(headers))
        self.report_table.setHorizontalHeaderLabels(headers)
        self.report_table.setRowCount(len(data))

        for row_idx, row_data in enumerate(data):
            for col_idx, value in enumerate(row_data):
                item = QTableWidgetItem(str(value) if value else "N/A")

                # Color code status column
                if "status" in headers[col_idx].lower():
                    if str(value).lower() == 'completed':
                        item.setForeground(QColor('#52AB97'))
                    elif str(value).lower() in ['active', 'renting', 'confirmed']:
                        item.setForeground(QColor('#2c3e50'))
                    elif str(value).lower() == 'pending':
                        item.setForeground(QColor('#888888'))

                self.report_table.setItem(row_idx, col_idx, item)

        self.report_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        self.report_table.horizontalHeader().setStretchLastSection(True)

    def draw_graph(self, graph_data, graph_type):
        """Draw graph based on data and type"""
        self.figure.clear()
        ax = self.figure.add_subplot(111)

        if graph_type == "rental":
            months, revenue = graph_data
            ax.plot(months, revenue, marker='o', linewidth=3, color='#52AB97', markerfacecolor='#52AB97', markersize=10)
            ax.fill_between(range(len(months)), revenue, alpha=0.15, color='#52AB97')
            title = "Monthly Car Rental Revenue"

        elif graph_type == "service":
            months, revenue = graph_data
            ax.plot(months, revenue, marker='s', linewidth=3, color='#2c3e50', markerfacecolor='#2c3e50', markersize=10)
            ax.fill_between(range(len(months)), revenue, alpha=0.15, color='#2c3e50')
            title = "Monthly Service Revenue"

        elif graph_type == "full":
            months, rental_values, service_values = graph_data
            ax.plot(months, rental_values, marker='o', linewidth=3, color='#52AB97', label='Car Rental', markerfacecolor='#52AB97', markersize=10)
            ax.plot(months, service_values, marker='s', linewidth=3, color='#2c3e50', label='Service', markerfacecolor='#2c3e50', markersize=10)
            ax.legend(loc='upper left', fontsize=12, frameon=True, fancybox=True, shadow=True)
            title = "Monthly Revenue Comparison"

        ax.set_title(title, fontsize=16, fontweight='bold', pad=15, color='#2c3e50')
        ax.set_xlabel('Month', fontsize=13, color='#2c3e50', fontweight='bold')
        ax.set_ylabel('Revenue (₱)', fontsize=13, color='#2c3e50', fontweight='bold')
        ax.grid(True, alpha=0.3, linestyle='--', color='#cccccc', linewidth=0.8)
        ax.tick_params(axis='both', labelsize=11, colors='#2c3e50')

        # Set spine colors
        for spine in ax.spines.values():
            spine.set_edgecolor('#52AB97')
            spine.set_linewidth(2)

        # Format y-axis as currency
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₱{x:,.0f}'))

        # Rotate x-axis labels
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')

        self.figure.tight_layout()
        self.canvas.draw()