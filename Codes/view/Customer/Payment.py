import sys
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *


class Payment(QDialog):
    payment_confirmed = pyqtSignal(dict)  # send payment data back

    def __init__(self, parent=None):
        super().__init__(parent)

        # Set modal BEFORE setup_ui to prevent issues
        self.setModal(True)

        # Remove parent dependency
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)

        self.setup_ui()
        self.center_on_screen()

    def center_on_screen(self):
        """Center the dialog on the screen"""
        screen = QApplication.primaryScreen().geometry()
        size = self.geometry()
        x = (screen.width() - size.width()) // 2
        y = (screen.height() - size.height()) // 2
        self.move(x, y)

    def calculate_height(self):
        """Calculate required height based on content"""
        base_height = 60  # Top bar + header
        payment_dropdown = 80  # Payment method label + dropdown
        gcash_section = 0

        # Check if GCash is selected
        if hasattr(self, 'PMld') and self.PMld.currentText() == "GCash":
            gcash_section = 90  # Label + input

        button_height = 70  # Button with padding

        return base_height + payment_dropdown + gcash_section + button_height

    def resize_dialog(self):
        """Resize dialog based on content"""
        new_height = self.calculate_height()
        self.setFixedSize(400, new_height)
        self.center_on_screen()

    def setup_ui(self):
        # WINDOW - Start with base size
        initial_height = 210
        self.setFixedSize(400, initial_height)
        self.setStyleSheet("""
            QDialog {
                background-color: white;
                border-radius: 30px;
            }
        """)

        # TOP GREEN
        self.top_bar = QFrame(self)
        self.top_bar.setGeometry(0, 0, 400, 50)
        self.top_bar.setStyleSheet("""
            background-color: #266F5F;
            border: none;
            border-top-left-radius: 30px;
            border-top-right-radius: 30px;
        """)

        # HEADER TEXT with icon
        self.headertxt = QLabel("💳  PAYMENT METHOD", self.top_bar)
        self.headertxt.setGeometry(15, 0, 300, 50)
        self.headertxt.setStyleSheet("""
            color: white;
            font-size: 16px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # MINIMIZE BUTTON
        self.minimize_btn = QPushButton("", self.top_bar)
        self.minimize_btn.setGeometry(350, 15, 18, 18)
        self.minimize_btn.setStyleSheet("""
            background-color: #f1c40f;
            border: none;
            border-radius: 9px;
        """)
        # Don't minimize - just ignore
        self.minimize_btn.clicked.connect(lambda: None)

        # CLOSE BUTTON - Use reject() instead of close()
        self.close_btn = QPushButton("", self.top_bar)
        self.close_btn.setGeometry(375, 15, 18, 18)
        self.close_btn.setStyleSheet("""
            background-color: #e74c3c;
            border: none;
            border-radius: 9px;
        """)
        self.close_btn.clicked.connect(self.reject)

        # Main content area
        self.content_widget = QWidget(self)
        self.content_widget.setGeometry(20, 65, 360, initial_height - 65)

        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(15)

        # Payment Method Label
        self.PMtxt = QLabel("Select Payment Method")
        self.PMtxt.setStyleSheet("""
            color: #2c3e50;
            font-size: 14px;
            font-weight: 600;
            font-family: Poppins;
        """)
        self.content_layout.addWidget(self.PMtxt)

        # Payment Method ComboBox with icons
        self.PMld = QComboBox()
        self.PMld.setFixedHeight(45)
        self.PMld.addItem("💵  Cash")
        self.PMld.addItem("📱  GCash")
        self.PMld.setCurrentIndex(0)
        self.PMld.setStyleSheet("""
        QComboBox {
            color: #2c3e50;
            background-color: #f8f9fa;
            border: 2px solid #71CFBA;
            border-radius: 10px;
            padding: 10px 15px;
            font-size: 15px;
            font-family: Poppins;
            font-weight: 600;
        }
        QComboBox:hover {
            border: 2px solid #266F5F;
            background-color: white;
        }
        QComboBox:focus {
            border: 2px solid #266F5F;
            background-color: white;
        }
        QComboBox::drop-down {
            border: none;
            width: 30px;
        }
        QComboBox::down-arrow {
            image: none;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            border-top: 6px solid #266F5F;
            margin-right: 10px;
        }
        QComboBox QAbstractItemView {
            background-color: white;
            selection-background-color: #71CFBA;
            selection-color: white;
            color: #2c3e50;
            border: 2px solid #71CFBA;
            border-radius: 8px;
            padding: 5px;
            font-size: 15px;
            outline: none;
        }
        QComboBox QAbstractItemView::item {
            padding: 8px;
            border-radius: 5px;
        }
        QComboBox QAbstractItemView::item:hover {
            background-color: #e8f5f3;
        }
        """)
        self.content_layout.addWidget(self.PMld)

        # GCash section (initially hidden)
        self.gcash_frame = QFrame()
        self.gcash_layout = QVBoxLayout(self.gcash_frame)
        self.gcash_layout.setContentsMargins(0, 5, 0, 0)
        self.gcash_layout.setSpacing(8)

        # GCash Number Label
        self.gcash_label = QLabel("📱 GCash Number")
        self.gcash_label.setStyleSheet("""
            font-size: 14px;
            font-family: Poppins;
            font-weight: 600;
            color: #2c3e50;
        """)
        self.gcash_layout.addWidget(self.gcash_label)

        # GCash Number Input
        self.gcash_input = QLineEdit()
        self.gcash_input.setFixedHeight(45)
        self.gcash_input.setPlaceholderText("09XX XXX XXXX")
        self.gcash_input.setMaxLength(11)
        self.gcash_input.setStyleSheet("""
        QLineEdit {
            color: #2c3e50;
            background-color: #f8f9fa;
            border: 2px solid #71CFBA;
            border-radius: 10px;
            padding: 10px 15px;
            font-size: 15px;
            font-family: Poppins;
            font-weight: 600;
        }
        QLineEdit:hover {
            border: 2px solid #266F5F;
            background-color: white;
        }
        QLineEdit:focus {
            border: 2px solid #266F5F;
            background-color: white;
        }
        """)
        self.gcash_layout.addWidget(self.gcash_input)

        self.gcash_frame.hide()
        self.content_layout.addWidget(self.gcash_frame)

        # Connect payment method change
        self.PMld.currentTextChanged.connect(self.payment_method_changed)

        # Add stretch before button
        self.content_layout.addStretch()

        # Confirm Button
        self.paybtn = QPushButton("✓  Confirm Payment")
        self.paybtn.setFixedHeight(50)
        self.paybtn.setStyleSheet("""
        QPushButton{
            background-color: #266F5F;
            border: none;
            font-weight: bold;
            font-family: Poppins;
            font-size: 16px;
            border-radius: 10px;
            color: white;
        }
        QPushButton:hover {
            background-color: #52AB97;
        }
        QPushButton:pressed{
            background-color: #5490A7;
        }
        """)
        self.paybtn.clicked.connect(self.confirm_payment)
        self.content_layout.addWidget(self.paybtn)

    def payment_method_changed(self, method):
        """Show/hide GCash input based on payment method"""
        # Remove emoji from method text
        clean_method = method.replace("💵  ", "").replace("📱  ", "")

        if clean_method == "GCash":
            self.gcash_frame.show()
            # Resize dialog to accommodate GCash input
            self.setFixedSize(400, 300)
            self.content_widget.setGeometry(20, 65, 360, 235)
        else:
            self.gcash_frame.hide()
            self.gcash_input.clear()
            # Resize back to original size
            self.setFixedSize(400, 210)
            self.content_widget.setGeometry(20, 65, 360, 145)

        # Re-center after resize
        self.center_on_screen()

    def confirm_payment(self):
        """Validate and confirm payment"""
        try:
            print("   💳 Confirming payment...")
            method = self.PMld.currentText()

            # Clean method text (remove emojis)
            clean_method = method.replace("💵  ", "").replace("📱  ", "")

            if clean_method == "GCash":
                gcash_number = self.gcash_input.text().strip()

                # Validate GCash number
                if not gcash_number:
                    QMessageBox.warning(
                        self,
                        "Missing Information",
                        "Please enter your GCash number"
                    )
                    self.gcash_input.setFocus()
                    return

                if not gcash_number.startswith("09"):
                    QMessageBox.warning(
                        self,
                        "Invalid GCash Number",
                        "GCash number must start with 09"
                    )
                    self.gcash_input.setFocus()
                    return

                if len(gcash_number) != 11:
                    QMessageBox.warning(
                        self,
                        "Invalid GCash Number",
                        "GCash number must be 11 digits\nFormat: 09XXXXXXXXX"
                    )
                    self.gcash_input.setFocus()
                    return

                if not gcash_number.isdigit():
                    QMessageBox.warning(
                        self,
                        "Invalid GCash Number",
                        "GCash number must contain only numbers"
                    )
                    self.gcash_input.setFocus()
                    return

            payment_data = {
                "method": clean_method,
                "gcash_number": self.gcash_input.text() if clean_method == "GCash" else None
            }

            print(f"   ✅ Payment method: {clean_method}")
            if clean_method == "GCash":
                print(f"   📱 GCash number: {payment_data['gcash_number']}")

            # Close dialog and emit signal
            self.close()
            self.payment_confirmed.emit(payment_data)

        except Exception as e:
            print(f"   💥 Error in confirm_payment: {e}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(
                self,
                "Error",
                f"An error occurred:\n{str(e)}"
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)


    def handle_payment(data):
        print(f"Payment confirmed: {data}")


    window = Payment()
    window.payment_confirmed.connect(handle_payment)
    window.show()
    sys.exit(app.exec())