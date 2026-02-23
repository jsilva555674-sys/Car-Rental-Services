"""
Edit View (Enhanced with Full User Details)
Updates complete user information for better security
"""
import sys
import os
from PyQt6.QtWidgets import QMessageBox, QWidget, QFrame, QLabel, QApplication, QPushButton, QLineEdit, \
    QGraphicsDropShadowEffect, QScrollArea
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap, QColor

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.join(BASE_DIR, "../../..")
ASSETS_PATH = os.path.join(PROJECT_ROOT, "assets")
ICONS_PATH = os.path.join(ASSETS_PATH, "icon")


def add_shadow(widget, blur=20, offset=(0, 4), color=QColor(0, 0, 0, 40)):
    """Add shadow effect to widget"""
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(blur)
    shadow.setOffset(offset[0], offset[1])
    shadow.setColor(color)
    widget.setGraphicsEffect(shadow)


class ModernLineEdit(QLineEdit):
    """Custom line edit with modern styling"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_style()

    def setup_style(self):
        self.setStyleSheet("""
            QLineEdit {
                color: #2C3E50;
                background-color: white;
                border: 2px solid #E8E8E8;
                border-radius: 12px;
                padding: 12px 15px 12px 45px;
                font-size: 14px;
                font-weight: 500;
                font-family: Poppins;
            }
            QLineEdit:focus {
                border: 2px solid #52AB97;
                background-color: #F8FFFE;
            }
            QLineEdit:hover {
                border: 2px solid #71CFBA;
            }
        """)


class EditGui(QWidget):
    account_created = pyqtSignal()

    def __init__(self, role, account_id=None):
        self.role = role
        self.account_id = account_id
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        """Setup the modern user interface with scrollable content"""
        # Window
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setFixedSize(600, 800)
        self.setStyleSheet("background-color: white; border-radius: 25px;")

        # Main container
        self.container = QFrame(self)
        self.container.setGeometry(10, 10, 580, 780)
        self.container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 25px;
            }
        """)

        # TOP GRADIENT BAR
        self.top_bar = QFrame(self.container)
        self.top_bar.setGeometry(0, 0, 580, 140)
        self.top_bar.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #5490A7, stop:0.5 #74B5CD, stop:1 #52AB97);
                border: none;
                border-top-left-radius: 25px;
                border-top-right-radius: 25px;
            }
        """)

        # LOGO
        self.logo = QLabel(self.top_bar)
        self.logo.setGeometry(195, 5, 190, 125)
        logo_path = os.path.join(ASSETS_PATH, "misc", "LOGO_BLACK.png")
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            self.logo.setPixmap(pixmap)
            self.logo.setScaledContents(True)

        # WINDOW CONTROL BUTTONS
        self.minimize_btn = QPushButton("", self.top_bar)
        self.minimize_btn.setGeometry(520, 12, 24, 24)
        self.minimize_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #F9D423, stop:1 #F39C12);
                border: none;
                border-radius: 12px;
            }
            QPushButton:hover {
                background: #F39C12;
            }
        """)
        self.minimize_btn.clicked.connect(self.showMinimized)
        add_shadow(self.minimize_btn, blur=8, offset=(0, 2))

        self.close_btn = QPushButton("", self.top_bar)
        self.close_btn.setGeometry(550, 12, 24, 24)
        self.close_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #E74C3C, stop:1 #C0392B);
                border: none;
                border-radius: 12px;
            }
            QPushButton:hover {
                background: #C0392B;
            }
        """)
        self.close_btn.clicked.connect(self.close)
        add_shadow(self.close_btn, blur=8, offset=(0, 2))

        # SCROLL AREA for form fields
        self.scroll = QScrollArea(self.container)
        self.scroll.setGeometry(0, 140, 580, 590)
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: white;
            }
            QScrollBar:vertical {
                border: none;
                background: #F0F0F0;
                width: 10px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #52AB97;
                border-radius: 5px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #3D8B7A;
            }
        """)

        # Content widget inside scroll area
        self.scroll_content = QWidget()
        self.scroll_content.setStyleSheet("background-color: white;")
        self.scroll.setWidget(self.scroll_content)

        # TITLE
        self.title = QLabel("Update Account", self.scroll_content)
        self.title.setGeometry(0, 20, 580, 40)
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setStyleSheet("""
            color: #2C3E50;
            font-size: 32px;
            font-weight: 800;
            font-family: Poppins;
            background: transparent;
        """)

        # Subtitle
        subtitle = QLabel(f"Update {self.role.lower()} information", self.scroll_content)
        subtitle.setGeometry(0, 65, 580, 25)
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            color: #7F8C8D;
            font-size: 13px;
            font-weight: 500;
            font-family: Poppins;
            background: transparent;
        """)

        y_pos = 110

        # ========== PERSONAL INFORMATION SECTION ==========
        section_label = QLabel("PERSONAL INFORMATION", self.scroll_content)
        section_label.setGeometry(40, y_pos, 500, 25)
        section_label.setStyleSheet("""
            color: #5490A7;
            font-size: 14px;
            font-weight: 700;
            font-family: Poppins;
            background: transparent;
        """)
        y_pos += 35

        # FULL NAME
        self.fullname_label = QLabel("Full Name", self.scroll_content)
        self.fullname_label.setGeometry(40, y_pos, 500, 25)
        self.fullname_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.fullname_input = ModernLineEdit(self.scroll_content)
        self.fullname_input.setGeometry(40, y_pos, 500, 45)
        self.fullname_input.setPlaceholderText("Enter full name")
        add_shadow(self.fullname_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 60

        # EMAIL
        self.email_label = QLabel("Email Address", self.scroll_content)
        self.email_label.setGeometry(40, y_pos, 500, 25)
        self.email_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.email_input = ModernLineEdit(self.scroll_content)
        self.email_input.setGeometry(40, y_pos, 500, 45)
        self.email_input.setPlaceholderText("example@email.com")
        add_shadow(self.email_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 60

        # PHONE NUMBER
        self.phone_label = QLabel("Phone Number", self.scroll_content)
        self.phone_label.setGeometry(40, y_pos, 500, 25)
        self.phone_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.phone_input = ModernLineEdit(self.scroll_content)
        self.phone_input.setGeometry(40, y_pos, 500, 45)
        self.phone_input.setPlaceholderText("+63 XXX XXX XXXX")
        add_shadow(self.phone_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 60

        # ADDRESS
        self.address_label = QLabel("Complete Address", self.scroll_content)
        self.address_label.setGeometry(40, y_pos, 500, 25)
        self.address_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.address_input = ModernLineEdit(self.scroll_content)
        self.address_input.setGeometry(40, y_pos, 500, 45)
        self.address_input.setPlaceholderText("Street, Barangay, City, Province")
        add_shadow(self.address_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 60

        # EMERGENCY CONTACT
        self.emergency_label = QLabel("Emergency Contact Name", self.scroll_content)
        self.emergency_label.setGeometry(40, y_pos, 500, 25)
        self.emergency_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.emergency_contact_input = ModernLineEdit(self.scroll_content)
        self.emergency_contact_input.setGeometry(40, y_pos, 500, 45)
        self.emergency_contact_input.setPlaceholderText("Emergency contact person")
        add_shadow(self.emergency_contact_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 60

        # EMERGENCY PHONE
        self.emergency_phone_label = QLabel("Emergency Contact Number", self.scroll_content)
        self.emergency_phone_label.setGeometry(40, y_pos, 500, 25)
        self.emergency_phone_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.emergency_phone_input = ModernLineEdit(self.scroll_content)
        self.emergency_phone_input.setGeometry(40, y_pos, 500, 45)
        self.emergency_phone_input.setPlaceholderText("+63 XXX XXX XXXX")
        add_shadow(self.emergency_phone_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 75

        # ========== ACCOUNT CREDENTIALS SECTION ==========
        section_label2 = QLabel("ACCOUNT CREDENTIALS", self.scroll_content)
        section_label2.setGeometry(40, y_pos, 500, 25)
        section_label2.setStyleSheet("""
            color: #5490A7;
            font-size: 14px;
            font-weight: 700;
            font-family: Poppins;
            background: transparent;
        """)
        y_pos += 35

        # USERNAME
        self.username_label = QLabel(f"{self.role} Username", self.scroll_content)
        self.username_label.setGeometry(40, y_pos, 500, 25)
        self.username_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.username_input = ModernLineEdit(self.scroll_content)
        self.username_input.setGeometry(40, y_pos, 500, 45)
        self.username_input.setPlaceholderText("Enter username")
        add_shadow(self.username_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 60

        # PASSWORD (Optional - leave blank to keep current)
        password_note = QLabel("Password (leave blank to keep current)", self.scroll_content)
        password_note.setGeometry(40, y_pos, 500, 25)
        password_note.setStyleSheet(
            "color: #7F8C8D; font-size: 12px; font-weight: 500; font-family: Poppins; background: transparent; font-style: italic;")
        y_pos += 25

        self.password_label = QLabel("New Password", self.scroll_content)
        self.password_label.setGeometry(40, y_pos, 500, 25)
        self.password_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.password_input = ModernLineEdit(self.scroll_content)
        self.password_input.setGeometry(40, y_pos, 500, 45)
        self.password_input.setPlaceholderText("Enter new password (optional)")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.textChanged.connect(self.update_password_requirements)
        add_shadow(self.password_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 60

        # PASSWORD REQUIREMENTS (only show when typing)
        self.req_frame = QFrame(self.scroll_content)
        self.req_frame.setGeometry(40, y_pos, 500, 85)
        self.req_frame.setStyleSheet("""
            QFrame {
                background-color: #F8F9FA;
                border: 1px solid #E8E8E8;
                border-radius: 10px;
            }
        """)
        self.req_frame.setVisible(False)  # Hidden by default

        req_title = QLabel("Password Requirements:", self.req_frame)
        req_title.setGeometry(15, 8, 470, 20)
        req_title.setStyleSheet(
            "color: #5D6D7E; font-size: 11px; font-weight: 600; font-family: Poppins; background: transparent;")

        self.req_length = QLabel("✗ At least 8 characters", self.req_frame)
        self.req_length.setGeometry(15, 30, 470, 18)
        self.req_length.setStyleSheet(self.get_req_style(False))

        self.req_upper = QLabel("✗ Contains uppercase letter", self.req_frame)
        self.req_upper.setGeometry(15, 48, 470, 18)
        self.req_upper.setStyleSheet(self.get_req_style(False))

        self.req_number = QLabel("✗ Contains number", self.req_frame)
        self.req_number.setGeometry(15, 66, 470, 18)
        self.req_number.setStyleSheet(self.get_req_style(False))
        y_pos += 100

        # CONFIRM PASSWORD
        self.confirm_label = QLabel("Confirm New Password", self.scroll_content)
        self.confirm_label.setGeometry(40, y_pos, 500, 25)
        self.confirm_label.setStyleSheet(
            "color: #2C3E50; font-size: 13px; font-weight: 600; font-family: Poppins; background: transparent;")
        y_pos += 25

        self.confirm_password_input = ModernLineEdit(self.scroll_content)
        self.confirm_password_input.setGeometry(40, y_pos, 500, 45)
        self.confirm_password_input.setPlaceholderText("Confirm new password")
        self.confirm_password_input.setEchoMode(QLineEdit.EchoMode.Password)
        add_shadow(self.confirm_password_input, blur=10, offset=(0, 3), color=QColor(0, 0, 0, 20))
        y_pos += 70

        # UPDATE BUTTON
        self.regbtn = QPushButton("Update Account", self.scroll_content)
        self.regbtn.setGeometry(40, y_pos, 500, 50)
        self.regbtn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #5490A7, stop:1 #74B5CD);
                color: white;
                border: none;
                font-weight: 700;
                font-family: Poppins;
                font-size: 16px;
                border-radius: 12px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #74B5CD, stop:1 #52AB97);
            }
            QPushButton:pressed {
                background: #52AB97;
            }
        """)
        add_shadow(self.regbtn, blur=15, offset=(0, 5), color=QColor(84, 144, 167, 80))
        y_pos += 80

        # Set scroll content height
        self.scroll_content.setFixedHeight(y_pos)

    # ============ PASSWORD VALIDATION METHODS ============

    def get_req_style(self, met):
        """Get style for requirement label based on whether it's met"""
        if met:
            return "color: #27AE60; font-size: 10px; font-weight: 500; font-family: Poppins; background: transparent;"
        else:
            return "color: #95A5A6; font-size: 10px; font-weight: 500; font-family: Poppins; background: transparent;"

    def update_password_requirements(self, password):
        """Update requirement indicators in real-time"""
        # Show/hide requirements frame based on password input
        self.req_frame.setVisible(len(password) > 0)

        if len(password) > 0:
            has_length = len(password) >= 8
            self.req_length.setText(f"{'✓' if has_length else '✗'} At least 8 characters")
            self.req_length.setStyleSheet(self.get_req_style(has_length))

            has_upper = any(c.isupper() for c in password)
            self.req_upper.setText(f"{'✓' if has_upper else '✗'} Contains uppercase letter")
            self.req_upper.setStyleSheet(self.get_req_style(has_upper))

            has_number = any(c.isdigit() for c in password)
            self.req_number.setText(f"{'✓' if has_number else '✗'} Contains number")
            self.req_number.setStyleSheet(self.get_req_style(has_number))

    def validate_password(self, password):
        """Validate password meets all requirements"""
        errors = []
        if len(password) < 8:
            errors.append("• Password must be at least 8 characters")
        if not any(c.isupper() for c in password):
            errors.append("• Password must contain at least one uppercase letter")
        if not any(c.isdigit() for c in password):
            errors.append("• Password must contain at least one number")
        return errors

    # ============ VIEW INTERFACE METHODS ============

    def get_fullname(self):
        return self.fullname_input.text().strip()

    def get_email(self):
        return self.email_input.text().strip()

    def get_phone(self):
        return self.phone_input.text().strip()

    def get_address(self):
        return self.address_input.text().strip()

    def get_emergency_contact(self):
        return self.emergency_contact_input.text().strip()

    def get_emergency_phone(self):
        return self.emergency_phone_input.text().strip()

    def get_username(self):
        return self.username_input.text().strip()

    def get_password(self):
        return self.password_input.text().strip()

    def get_confirm_password(self):
        return self.confirm_password_input.text().strip()

    def set_data(self, fullname, email, phone, address, emergency_contact, emergency_phone, username):
        """Pre-fill form with existing data"""
        self.fullname_input.setText(fullname or "")
        self.email_input.setText(email or "")
        self.phone_input.setText(phone or "")
        self.address_input.setText(address or "")
        self.emergency_contact_input.setText(emergency_contact or "")
        self.emergency_phone_input.setText(emergency_phone or "")
        self.username_input.setText(username or "")

    def clear_password_fields(self):
        """Clear only password fields"""
        self.password_input.setText("")
        self.confirm_password_input.setText("")

    def show_error(self, message):
        """Show error message to user"""
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Icon.Critical)
        msg.setWindowTitle("Error")
        msg.setText(message)
        msg.setStyleSheet("""
            QMessageBox {
                background-color: white;
            }
            QLabel {
                color: #2C3E50;
                font-size: 13px;
                font-family: Poppins;
            }
            QPushButton {
                background-color: #E74C3C;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 20px;
                font-weight: 600;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #C0392B;
            }
        """)
        msg.exec()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EditGui(role="Admin", account_id=1)

    # Example: Pre-fill with existing data
    window.set_data(
        fullname="John Doe",
        email="john.doe@example.com",
        phone="+63 912 345 6789",
        address="123 Main St, Brgy. Sample, Davao City",
        emergency_contact="Jane Doe",
        emergency_phone="+63 923 456 7890",
        username="johndoe"
    )

    window.show()
    sys.exit(app.exec())