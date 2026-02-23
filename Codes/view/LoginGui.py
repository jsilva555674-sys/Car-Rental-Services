"""
Login View with Show/Hide Password Toggle
"""
import sys
import os
from PyQt6.QtWidgets import (QWidget, QFrame, QLabel, QApplication,
                             QPushButton, QLineEdit
                             )
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon

from Codes.view.Widget.widget import msgWidget

# Fix asset paths - get absolute path to project root
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.join(BASE_DIR, "../..")  # Go up to project root
ASSETS_PATH = os.path.join(PROJECT_ROOT, "assets")


class LoginGui(QWidget):
    def __init__(self):
        super().__init__()
        self.password_visible = False  # Track password visibility state
        self.setup_ui()

    def setup_ui(self):
        """Setup the user interface"""
        # Window
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )
        self.setWindowTitle("Login - Silva CRS")
        self.setFixedSize(486, 670)
        self.setStyleSheet("""background-color: white;
                           border-radius: 30px;
                           """)

        # Top Green Bar
        self.top_bar = QFrame(self)
        self.top_bar.setGeometry(0, 0, 486, 225)
        self.top_bar.setStyleSheet("""
            background-color: #52AB97;
            border: none;                       
            border-radius: 0px;
            border-bottom-left-radius: 10px;
            border-bottom-right-radius: 10px;
        """)

        # LOGO IMAGE - Fixed path
        self.logo = QLabel(self.top_bar)
        self.logo.setGeometry(90, 5, 320, 215)
        logo_path = os.path.join(ASSETS_PATH, "misc", "LOGO_BLACK.png")
        self.pixmap1 = QPixmap(logo_path)
        self.logo.setPixmap(self.pixmap1)
        self.logo.setScaledContents(True)

        # LOGIN TEXT
        self.logintxt = QLabel("LOGIN", self)
        self.logintxt.setGeometry(170, 255, 140, 40)
        self.logintxt.setStyleSheet("""
            color: black;
            font-size: 40.5px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # USERNAME TEXT
        self.usertxt = QLabel("Username", self)
        self.usertxt.setGeometry(70, 330, 140, 40)
        self.usertxt.setStyleSheet("""
            color: black;
            font-size: 21.5px;
            font-family: Poppins;
        """)

        # USERNAME INPUT
        self.username_input = QLineEdit(self)
        self.username_input.setTextMargins(20, 0, 0, 0)
        self.username_input.setGeometry(70, 370, 346, 40)
        self.username_input.setPlaceholderText("Username")
        self.username_input.setStyleSheet("""
        QLineEdit {
            color: black;                              
            border: 2px solid #71CFBA;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 14px;
            font-family: Poppins;
        }
        QLineEdit:focus {
            border: 2px solid #266F5F;
        }
        """)

        # USERNAME ICON - Fixed path
        self.UICON = QLabel(self)
        self.UICON.setGeometry(80, 380, 20, 20)
        user_icon_path = os.path.join(ASSETS_PATH, "icon", "user.png")
        self.pixmap2 = QPixmap(user_icon_path)
        self.UICON.setPixmap(self.pixmap2)
        self.UICON.setScaledContents(True)

        # PASSWORD TEXT
        self.pastxt = QLabel("Password", self)
        self.pastxt.setGeometry(70, 440, 140, 40)
        self.pastxt.setStyleSheet("""
            color: black;
            font-size: 21.5px;
            font-family: Poppins;
        """)

        # PASSWORD INPUT (with extra padding on right for toggle button)
        self.password_input = QLineEdit(self)
        self.password_input.setTextMargins(20, 0, 40, 0)  # Extra right padding for eye icon
        self.password_input.setGeometry(70, 480, 346, 40)
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setStyleSheet("""
        QLineEdit {
            color: black;
            border: 2px solid #71CFBA;
            border-radius: 5px;
            padding-left: 10px;
            padding-right: 40px;
            font-size: 14px;
            font-family: Poppins;  
        }
        QLineEdit:focus {
            border: 2px solid #266F5F;
        }
        """)

        # PASSWORD ICON - Fixed path
        self.PICON = QLabel(self)
        self.PICON.setGeometry(80, 490, 20, 20)
        lock_icon_path = os.path.join(ASSETS_PATH, "icon", "lock.png")
        self.pixmap3 = QPixmap(lock_icon_path)
        self.PICON.setPixmap(self.pixmap3)
        self.PICON.setScaledContents(True)

        # ✨ SHOW/HIDE PASSWORD TOGGLE BUTTON
        self.toggle_password_btn = QPushButton("◉", self)
        self.toggle_password_btn.setGeometry(380, 485, 30, 30)
        self.toggle_password_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
                color: #52AB97;
                font-size: 35px;
            }
            QPushButton:hover {
                color: #266F5F;
            }
            QPushButton:pressed {
                color: #0B352C;
            }
        """)
        self.toggle_password_btn.clicked.connect(self.toggle_password_visibility)
        self.toggle_password_btn.setCursor(Qt.CursorShape.PointingHandCursor)

        # LOGIN BUTTON
        self.loginbtn = QPushButton("Login", self)
        self.loginbtn.setGeometry(110, 580, 266, 50)
        self.loginbtn.setStyleSheet("""
        QPushButton{
            background-color: #0B352C;
            border: none;
            font-weight: bold;
            font-family: Poppins;
            font-size: 19px;
            border-radius: 10px;
            color: white;
        }
        QPushButton:hover {
            background-color: #266F5F;
        }
        QPushButton:pressed{
            background-color: #52AB97;
        }
        """)

    # ============ PASSWORD VISIBILITY TOGGLE ============
    def toggle_password_visibility(self):
        """Toggle between showing and hiding password"""
        if self.password_visible:
            # Hide password
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_password_btn.setText("◉")  # Open eye
            self.password_visible = False
        else:
            # Show password
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_password_btn.setText("⊙")  # Closed eye / monkey
            self.password_visible = True

    # ============ VIEW INTERFACE METHODS ============
    def get_username(self):
        """Get username from input field"""
        return self.username_input.text().strip()

    def get_password(self):
        """Get password from input field"""
        return self.password_input.text().strip()

    def clear_inputs(self):
        """Clear both input fields"""
        self.username_input.setText("")
        self.password_input.setText("")
        # Reset password visibility
        if self.password_visible:
            self.toggle_password_visibility()

    def show_error(self, message):
        """Show error message to user"""
        msgWidget.showerror(message)

    def show_confirm(self, message):
        """Show confirmation dialog"""
        return msgWidget.showconfirm(message)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginGui()
    window.show()
    sys.exit(app.exec())