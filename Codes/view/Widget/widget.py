import sys
from PyQt6.QtWidgets import (
    QDialog, QFrame, QLabel, QApplication, QPushButton
)
from PyQt6.QtCore import Qt


class msgWidget(QDialog):
    def __init__(self, msg):
        super().__init__()
        self.msg = msg
        self.setup_ui()

    def setup_ui(self):
        # Window settings
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog)
        self.setModal(True)  # Important! Makes it block input
        self.setFixedSize(400, 250)
        self.setStyleSheet("""
            background-color: #F5F5F5;
            border-radius: 30px;
        """)

        # Bottom bar
        self.bottom_bar = QFrame(self)
        self.bottom_bar.setGeometry(0, 150, 400, 100)
        self.bottom_bar.setStyleSheet("""
            background-color: #52AB97;
            border-radius: 0;
        """)

        # Message Text
        self.msgtxt = QLabel(self.msg, self)
        self.msgtxt.setGeometry(20, 20, 360, 120)
        self.msgtxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.msgtxt.setWordWrap(True)
        self.msgtxt.setStyleSheet("""
            color: black;
            font-size: 20px;
            font-family: Poppins;
        """)

        # Buttons
        self.OK = QPushButton("Ok", self.bottom_bar)
        self.OK.setGeometry(67, 25, 266, 50)
        self.OK.setStyleSheet(self.button_style("#0B352C", "#266F5F", "#52AB97"))
        self.OK.clicked.connect(self.accept)  # Accept = return True

        self.Confirm = QPushButton("Confirm", self.bottom_bar)
        self.Confirm.setGeometry(30, 25, 150, 50)
        self.Confirm.setStyleSheet(self.button_style("#0B352C", "#266F5F", "#52AB97"))
        self.Confirm.clicked.connect(self.accept)

        self.Cancel = QPushButton("Cancel", self.bottom_bar)
        self.Cancel.setGeometry(220, 25, 150, 50)
        self.Cancel.setStyleSheet(
            self.button_style("white", "#266F5F", "#52AB97",
                              text_color="black", border=True)
        )
        self.Cancel.clicked.connect(self.reject)  # Reject = return False

    # Style builder
    def button_style(self, bg, hover, pressed, text_color="white", border=False):
        if border:
            return f"""
                QPushButton {{
                    color: {text_color};
                    background-color: {bg};
                    border: 3px solid #0B352C;
                    font-weight: bold;
                    font-family: Poppins;
                    font-size: 19px;
                    border-radius: 10px;
                    color: black;
                }}
                QPushButton:hover {{
                    border: 2px solid {hover};
                }}
                QPushButton:pressed {{
                    border: 2px solid {pressed};
                }}
            """
        else:
            return f"""
                QPushButton {{
                    background-color: {bg};
                    border: none;
                    font-weight: bold;
                    font-family: Poppins;
                    font-size: 19px;
                    border-radius: 10px;
                    color: white;
                }}
                QPushButton:hover {{
                    background-color: {hover};
                }}
                QPushButton:pressed {{
                    background-color: {pressed};
                }}
            """

    # --- STATIC METHODS ---
    @classmethod
    def showerror(cls, msg):
        dialog = cls(msg)
        dialog.OK.show()
        dialog.Confirm.hide()
        dialog.Cancel.hide()
        return dialog.exec() == QDialog.DialogCode.Accepted

    @classmethod
    def showconfirm(cls, msg):
        dialog = cls(msg)
        dialog.OK.hide()
        dialog.Confirm.show()
        dialog.Cancel.show()
        return dialog.exec() == QDialog.DialogCode.Accepted


# Test (Only runs when standalone)
if __name__ == "__main__":
    app = QApplication(sys.argv)

    if msgWidget.showerror("This is an error message!"):
        print("OK clicked")

    if msgWidget.showconfirm("Are you sure?"):
        print("Confirmed")
    else:
        print("Cancelled")

    sys.exit(app.exec())
