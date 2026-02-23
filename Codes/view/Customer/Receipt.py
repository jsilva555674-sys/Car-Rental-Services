import sys
import os
from datetime import datetime
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtPrintSupport import QPrinter, QPrintDialog


class Receipt(QDialog):
    finished_receipt = pyqtSignal()

    def __init__(self, rental_data=None, parent=None):
        super().__init__(parent)
        self.setModal(True)
        self.rental_data = rental_data

        # Remove parent dependency for positioning
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)

        self.setup_ui()

        if rental_data:
            self.set_rental_data(rental_data)

        # Center the dialog on screen after setup
        self.center_on_screen()

    def center_on_screen(self):
        """Center the dialog on the screen"""
        screen = QApplication.primaryScreen().geometry()
        size = self.geometry()
        x = (screen.width() - size.width()) // 2
        y = (screen.height() - size.height()) // 2
        self.move(x, y)

    def calculate_tax(self, subtotal):
        """
        Calculate tax on the subtotal.
        Using 12% VAT (common in Philippines)
        """
        TAX_RATE = 0.12  # 12% VAT
        return subtotal * TAX_RATE

    def calculate_height(self):
        """Calculate the required height based on content"""
        base_height = 60  # Top bar + padding

        # Item details section (4 rows)
        details_height = 160  # Item, Price/Day, Days, Subtotal

        # Tax row
        tax_height = 40

        # Line separator
        line_height = 15

        # Total row
        total_height = 40

        # Payment method section (if available)
        payment_height = 0
        if self.rental_data and self.rental_data.get('method'):
            payment_height = 40
            if self.rental_data.get('method') == 'GCash' and self.rental_data.get('gcash_number'):
                payment_height = 80  # Extra space for GCash number

        # Buttons (now 2 buttons)
        button_height = 100

        # Reference number
        ref_height = 35

        # Calculate total
        total = (base_height + details_height + tax_height + line_height +
                 total_height + payment_height + button_height + ref_height)

        return total

    def setup_ui(self):
        # Calculate initial height
        height = self.calculate_height()

        # WINDOW - Dynamic height
        self.setFixedSize(380, height)
        self.setStyleSheet("""
            QDialog {
                background-color: white;
                border-radius: 30px;
            }
        """)

        # TOP GREEN
        self.top_bar = QFrame(self)
        self.top_bar.setGeometry(0, 0, 380, 50)
        self.top_bar.setStyleSheet("""
            background-color: #266F5F;
            border: none;
            border-top-left-radius: 30px;
            border-top-right-radius: 30px;
        """)

        # HEADER TEXT with icon
        self.headertxt = QLabel("🧾  RECEIPT", self.top_bar)
        self.headertxt.setGeometry(15, 0, 200, 50)
        self.headertxt.setStyleSheet("""
            color: white;
            font-size: 16px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # MINIMIZE BUTTON
        self.minimize_btn = QPushButton("", self.top_bar)
        self.minimize_btn.setGeometry(330, 15, 18, 18)
        self.minimize_btn.setStyleSheet("""
            background-color: #f1c40f;
            border: none;
            border-radius: 9px;
        """)
        self.minimize_btn.clicked.connect(self.showMinimized)

        # CLOSE BUTTON
        self.close_btn = QPushButton("", self.top_bar)
        self.close_btn.setGeometry(355, 15, 18, 18)
        self.close_btn.setStyleSheet("""
            background-color: #e74c3c;
            border: none;
            border-radius: 9px;
        """)
        self.close_btn.clicked.connect(self.close)

        # Create scrollable content area for dynamic content
        self.scroll_area = QScrollArea(self)
        self.scroll_area.setGeometry(0, 50, 380, height - 50)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: white;
            }
        """)

        # Content widget
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(20, 15, 20, 15)
        self.content_layout.setSpacing(8)

        self.scroll_area.setWidget(self.content_widget)

        # Create all content rows
        self.create_content_rows()

    def create_content_rows(self):
        """Create all the receipt content rows"""
        # Style for labels
        label_style = """
            color: #555;
            font-size: 14px;
            font-weight: 600;
            font-family: Poppins;
        """
        value_style = """
            color: #2c3e50;
            font-size: 14px;
            font-weight: bold;
            font-family: Poppins;
        """

        # Item/Car row
        self.add_row("Item:", "--", label_style, value_style, "Cartxtsql")

        # Price/Day row
        self.add_row("Price/Day:", "₱0.00", label_style, value_style, "PDtxtsql")

        # Days row
        self.add_row("Days:", "0", label_style, value_style, "daytxtsql")

        # Subtotal row
        self.add_row("Subtotal:", "₱0.00", label_style, value_style, "subtotalsql")

        # Tax row
        self.add_row("Tax (12%):", "₱0.00", label_style, value_style, "taxsql")

        # Add separator line
        separator = QFrame()
        separator.setFixedHeight(3)
        separator.setStyleSheet("""
            background-color: #266F5F;
            border-radius: 1px;
            margin: 5px 0px;
        """)
        self.content_layout.addWidget(separator)

        # Total row (larger font)
        total_style_label = """
            color: #266F5F;
            font-size: 17px;
            font-weight: bold;
            font-family: Poppins;
        """
        total_style_value = """
            color: #266F5F;
            font-size: 18px;
            font-weight: bold;
            font-family: Poppins;
        """
        self.add_row("TOTAL:", "₱0.00", total_style_label, total_style_value, "Totalsql")

        # Payment method section (initially hidden)
        self.payment_frame = QFrame()
        self.payment_layout = QVBoxLayout(self.payment_frame)
        self.payment_layout.setContentsMargins(0, 10, 0, 0)
        self.payment_layout.setSpacing(5)

        # Add subtle separator before payment
        payment_sep = QFrame()
        payment_sep.setFixedHeight(1)
        payment_sep.setStyleSheet("background-color: #e0e0e0; margin: 5px 0px;")
        self.payment_layout.addWidget(payment_sep)

        # Payment method label
        self.payment_method_row = self.create_simple_row("Payment Method:", "--", label_style, value_style)
        self.payment_layout.addWidget(self.payment_method_row)

        # GCash number label (initially hidden)
        self.gcash_row = self.create_simple_row("GCash Number:", "--", label_style, value_style)
        self.payment_layout.addWidget(self.gcash_row)
        self.gcash_row.hide()

        self.payment_frame.hide()
        self.content_layout.addWidget(self.payment_frame)

        # Add stretch to push buttons to bottom
        self.content_layout.addStretch()

        # BUTTONS CONTAINER
        buttons_container = QWidget()
        buttons_layout = QHBoxLayout(buttons_container)
        buttons_layout.setContentsMargins(20, 0, 20, 0)
        buttons_layout.setSpacing(10)

        # Export to PDF BUTTON
        self.export_btn = QPushButton("📄 Export PDF")
        self.export_btn.setFixedHeight(45)
        self.export_btn.setStyleSheet("""
        QPushButton{
            background-color: #3498db;
            border: none;
            font-weight: bold;
            font-family: Poppins;
            font-size: 14px;
            border-radius: 8px;
            color: white;
        }
        QPushButton:hover{
            background-color: #5dade2;
        }
        QPushButton:pressed{
            background-color: #2980b9;
        }
        """)
        self.export_btn.clicked.connect(self.export_to_pdf)
        buttons_layout.addWidget(self.export_btn)

        # Okay BUTTON
        self.paybtn = QPushButton("✓  Okay")
        self.paybtn.setFixedHeight(45)
        self.paybtn.setStyleSheet("""
        QPushButton{
            background-color: #266F5F;
            border: none;
            font-weight: bold;
            font-family: Poppins;
            font-size: 14px;
            border-radius: 8px;
            color: white;
        }
        QPushButton:hover{
            background-color: #52AB97;
        }
        QPushButton:pressed{
            background-color: #5490A7;
        }
        """)
        self.paybtn.clicked.connect(self.accept)
        buttons_layout.addWidget(self.paybtn)

        self.content_layout.addWidget(buttons_container)

        # Reference number at bottom
        self.rand = QLabel("Reference No.: --")
        self.rand.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.rand.setStyleSheet("""
            color: #7f8c8d;
            font-size: 11px;
            font-weight: 600;
            font-family: Poppins;
            background-color: #f8f9fa;
            padding: 8px;
            border-radius: 5px;
            margin: 0px 20px 10px 20px;
        """)
        self.content_layout.addWidget(self.rand)

    def add_row(self, label_text, value_text, label_style, value_style, value_attr_name):
        """Add a row with label and value"""
        row_widget = QWidget()
        row_layout = QHBoxLayout(row_widget)
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(10)

        label = QLabel(label_text)
        label.setStyleSheet(label_style)
        label.setFixedWidth(110)

        value = QLabel(value_text)
        value.setStyleSheet(value_style)
        value.setAlignment(Qt.AlignmentFlag.AlignRight)

        # Store reference to value label
        setattr(self, value_attr_name, value)

        row_layout.addWidget(label)
        row_layout.addWidget(value, 1)

        self.content_layout.addWidget(row_widget)

    def create_simple_row(self, label_text, value_text, label_style, value_style):
        """Create a simple row widget without adding to layout"""
        row_widget = QWidget()
        row_layout = QHBoxLayout(row_widget)
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(10)

        label = QLabel(label_text)
        label.setStyleSheet(label_style)
        label.setFixedWidth(130)

        value = QLabel(value_text)
        value.setStyleSheet(value_style)
        value.setAlignment(Qt.AlignmentFlag.AlignRight)

        # Store reference for later updates
        if "Payment Method" in label_text:
            self.payment_method_value = value
        elif "GCash Number" in label_text:
            self.gcash_number_value = value

        row_layout.addWidget(label)
        row_layout.addWidget(value, 1)

        return row_widget

    def set_rental_data(self, data):
        """Set rental data to display in receipt with tax calculation"""
        # Car brand or service name
        item_name = data.get("car_brand", "N/A")
        self.Cartxtsql.setText(item_name)

        # Price per day
        price = data.get('price_per_day', 0)
        self.PDtxtsql.setText(f"₱{price:.2f}")

        # Days
        days = data.get("days", 0)
        self.daytxtsql.setText(str(days))

        # Subtotal (before tax)
        subtotal = data.get('total_price', 0)
        self.subtotalsql.setText(f"₱{subtotal:.2f}")

        # Calculate tax
        tax = self.calculate_tax(subtotal)
        self.taxsql.setText(f"₱{tax:.2f}")

        # Total (subtotal + tax)
        total_with_tax = subtotal + tax
        self.Totalsql.setText(f"₱{total_with_tax:.2f}")

        # Payment method (if available)
        payment_method = data.get('method')
        if payment_method:
            self.payment_frame.show()
            self.payment_method_value.setText(payment_method)

            # Show GCash number if payment is GCash
            if payment_method == 'GCash':
                gcash_number = data.get('gcash_number', 'N/A')
                self.gcash_number_value.setText(gcash_number)
                self.gcash_row.show()
            else:
                self.gcash_row.hide()

        # Reference number
        rental_id = data.get('rental_id', 0)
        ref_no = f"REF-{rental_id:04d}"
        self.rand.setText(f"📖 Reference No.: {ref_no}")

        # Recalculate and resize window
        new_height = self.calculate_height()
        self.setFixedSize(380, new_height)
        self.scroll_area.setGeometry(0, 50, 380, new_height - 50)

        # Re-center after resize
        self.center_on_screen()

    def export_to_pdf(self):
        """Export receipt to PDF"""
        if not self.rental_data:
            QMessageBox.warning(self, "No Data", "No receipt data to export!")
            return

        # Create receipts directory if it doesn't exist (relative path)
        receipts_dir = os.path.join("receipts")
        os.makedirs(receipts_dir, exist_ok=True)

        # Generate filename with timestamp and reference number
        rental_id = self.rental_data.get('rental_id', 0)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_filename = f"Receipt_REF-{rental_id:04d}_{timestamp}.pdf"

        # Create full path
        default_filepath = os.path.join(receipts_dir, default_filename)

        # Ask user where to save
        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Export Receipt to PDF",
            default_filepath,
            "PDF Files (*.pdf)"
        )

        if filename:
            try:
                # Create printer object
                printer = QPrinter(QPrinter.PrinterMode.HighResolution)
                printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
                printer.setOutputFileName(filename)
                printer.setPageSize(QPageSize(QPageSize.PageSizeId.A4))
                printer.setPageMargins(QMarginsF(15, 15, 15, 15), QPageLayout.Unit.Millimeter)

                # Create painter
                painter = QPainter()
                if not painter.begin(printer):
                    QMessageBox.critical(self, "Error", "Could not start PDF export!")
                    return

                # Generate PDF content
                self.paint_receipt_to_pdf(painter, printer)

                painter.end()

                # Show success message
                QMessageBox.information(
                    self,
                    "Success",
                    f"Receipt exported successfully!\n\nSaved to:\n{filename}"
                )

            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to export PDF:\n{str(e)}")

    def paint_receipt_to_pdf(self, painter, printer):
        """Paint the receipt content to PDF"""
        # Get page dimensions
        page_rect = printer.pageRect(QPrinter.Unit.DevicePixel)
        page_width = page_rect.width()
        page_height = page_rect.height()

        # Starting position
        y = 50
        x_margin = 100

        # --- HEADER ---
        painter.setPen(QColor("#266F5F"))
        painter.setBrush(QColor("#266F5F"))
        painter.drawRect(x_margin, y, page_width - 2 * x_margin, 60)

        # Company name / Title
        painter.setPen(QColor("white"))
        font = QFont("Poppins", 20, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(x_margin + 20, y + 40, "CAR RENTAL RECEIPT")

        y += 80

        # --- Receipt Info ---
        painter.setPen(QColor("#2c3e50"))
        font = QFont("Poppins", 10)
        painter.setFont(font)

        rental_id = self.rental_data.get('rental_id', 0)
        ref_no = f"REF-{rental_id:04d}"
        date_str = datetime.now().strftime("%B %d, %Y  %I:%M %p")

        painter.drawText(x_margin, y, f"Reference No.: {ref_no}")
        y += 25
        painter.drawText(x_margin, y, f"Date: {date_str}")
        y += 40

        # --- Line separator ---
        painter.setPen(QColor("#bdc3c7"))
        painter.drawLine(x_margin, y, page_width - x_margin, y)
        y += 30

        # --- Receipt Details ---
        painter.setPen(QColor("#555"))
        font = QFont("Poppins", 11, QFont.Weight.Bold)
        painter.setFont(font)

        # Item
        painter.drawText(x_margin, y, "Item:")
        painter.setPen(QColor("#2c3e50"))
        font = QFont("Poppins", 11)
        painter.setFont(font)
        item_name = self.rental_data.get("car_brand", "N/A")
        painter.drawText(x_margin + 200, y, item_name)
        y += 30

        # Price per day
        painter.setPen(QColor("#555"))
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(x_margin, y, "Price/Day:")
        painter.setPen(QColor("#2c3e50"))
        font.setBold(False)
        painter.setFont(font)
        price = self.rental_data.get('price_per_day', 0)
        painter.drawText(x_margin + 200, y, f"₱{price:.2f}")
        y += 30

        # Days
        painter.setPen(QColor("#555"))
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(x_margin, y, "Days:")
        painter.setPen(QColor("#2c3e50"))
        font.setBold(False)
        painter.setFont(font)
        days = self.rental_data.get("days", 0)
        painter.drawText(x_margin + 200, y, str(days))
        y += 30

        # Subtotal
        painter.setPen(QColor("#555"))
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(x_margin, y, "Subtotal:")
        painter.setPen(QColor("#2c3e50"))
        font.setBold(False)
        painter.setFont(font)
        subtotal = self.rental_data.get('total_price', 0)
        painter.drawText(x_margin + 200, y, f"₱{subtotal:.2f}")
        y += 30

        # Tax
        painter.setPen(QColor("#555"))
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(x_margin, y, "Tax (12%):")
        painter.setPen(QColor("#2c3e50"))
        font.setBold(False)
        painter.setFont(font)
        tax = self.calculate_tax(subtotal)
        painter.drawText(x_margin + 200, y, f"₱{tax:.2f}")
        y += 40

        # --- Bold line separator ---
        painter.setPen(QPen(QColor("#266F5F"), 3))
        painter.drawLine(x_margin, y, page_width - x_margin, y)
        y += 35

        # --- TOTAL ---
        painter.setPen(QColor("#266F5F"))
        font = QFont("Poppins", 14, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(x_margin, y, "TOTAL:")
        total_with_tax = subtotal + tax
        painter.drawText(x_margin + 200, y, f"₱{total_with_tax:.2f}")
        y += 50

        # --- Payment Method (if available) ---
        payment_method = self.rental_data.get('method')
        if payment_method:
            painter.setPen(QColor("#bdc3c7"))
            painter.drawLine(x_margin, y, page_width - x_margin, y)
            y += 30

            painter.setPen(QColor("#555"))
            font = QFont("Poppins", 11, QFont.Weight.Bold)
            painter.setFont(font)
            painter.drawText(x_margin, y, "Payment Method:")
            painter.setPen(QColor("#2c3e50"))
            font.setBold(False)
            painter.setFont(font)
            painter.drawText(x_margin + 200, y, payment_method)
            y += 30

            # GCash number if applicable
            if payment_method == 'GCash':
                painter.setPen(QColor("#555"))
                font.setBold(True)
                painter.setFont(font)
                painter.drawText(x_margin, y, "GCash Number:")
                painter.setPen(QColor("#2c3e50"))
                font.setBold(False)
                painter.setFont(font)
                gcash_number = self.rental_data.get('gcash_number', 'N/A')
                painter.drawText(x_margin + 200, y, gcash_number)
                y += 40

        # --- Footer ---
        y = page_height - 100
        painter.setPen(QColor("#95a5a6"))
        font = QFont("Poppins", 9)
        painter.setFont(font)
        painter.drawText(x_margin, y, "Thank you for your business!")
        y += 20
        painter.drawText(x_margin, y, "For inquiries, contact us at support@carrental.com")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Test data with payment method
    test_data = {
        'car_brand': 'Honda Civic 2024',
        'price_per_day': 1000.00,
        'days': 3,
        'total_price': 3000.00,
        'rental_id': 42,
        'method': 'GCash',
        'gcash_number': '09123456789'
    }

    window = Receipt(test_data)
    window.show()
    sys.exit(app.exec())