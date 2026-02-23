"""
Edit Service GUI - For editing existing services
Similar structure to EditCarGui but for services
"""
import sys
from PyQt6.QtWidgets import (
    QWidget, QFrame, QLabel, QApplication, QPushButton, QLineEdit, QTextEdit
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap


class EditServiceGui(QWidget):
    service_updated = pyqtSignal()  # Signal emitted when service is updated

    def __init__(self, service_id):
        super().__init__()
        self.service_id = service_id
        self.setup_ui()

    def setup_ui(self):
        # WINDOW
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )

        self.setFixedSize(836, 485)
        self.setStyleSheet("""
                           background-color: white;
                           border-radius: 30px;
                           """)

        # TOP GREEN
        self.top_bar = QFrame(self)
        self.top_bar.setGeometry(0, 0, 836, 40)
        self.top_bar.setStyleSheet("""
            background-color: #266F5F;
            border: none;                       
            border-radius: 0px;
            border-bottom-left-radius: 5px;
            border-bottom-right-radius: 5px;
        """)

        # HEADER TEXT
        self.headertxt = QLabel(self.top_bar)
        self.headertxt.setText(f"Edit Service (ID: {self.service_id})")
        self.headertxt.setGeometry(10, -7, 300, 55)
        self.headertxt.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # MAIN REGISTER GREEN (Service Name and Description)
        self.main_register_green = QFrame(self)
        self.main_register_green.setGeometry(20, 45, 380, 430)
        self.main_register_green.setStyleSheet("""
            background-color: #71CFBA;
            border: none;                       
            border-radius: 0px;
            border-top-left-radius: 5px;
            border-top-right-radius: 5px;
            border-bottom-left-radius: 5px;
            border-bottom-right-radius: 5px;
        """)

        # HEADER REGISTER GREEN
        self.header_register_green = QFrame(self)
        self.header_register_green.setGeometry(20, 45, 380, 55)
        self.header_register_green.setStyleSheet("""
            background-color: #52AB97;
            border: none;                       
            border-radius: 0px;
            border-top-left-radius: 5px;
            border-top-right-radius: 5px;
            border-bottom-left-radius: 5px;
            border-bottom-right-radius: 5px;
        """)

        # MAIN COST GREEN (Price)
        self.main_cost_green = QFrame(self)
        self.main_cost_green.setGeometry(420, 45, 380, 290)
        self.main_cost_green.setStyleSheet("""
            background-color: #71CFBA;
            border: none;                       
            border-radius: 0px;
            border-top-left-radius: 5px;
            border-top-right-radius: 5px;
            border-bottom-left-radius: 5px;
            border-bottom-right-radius: 5px;
        """)

        # HEADER COST GREEN
        self.header_cost_green = QFrame(self)
        self.header_cost_green.setGeometry(420, 45, 380, 55)
        self.header_cost_green.setStyleSheet("""
            background-color: #52AB97;
            border: none;                       
            border-radius: 0px;
            border-top-left-radius: 5px;
            border-top-right-radius: 5px;
            border-bottom-left-radius: 5px;
            border-bottom-right-radius: 5px;
        """)

        # UPDATE SERVICE BUTTON
        self.updateservbtn = QPushButton("Update Service", self)
        self.updateservbtn.setGeometry(480, 420, 260, 40)
        self.updateservbtn.setStyleSheet("""
        QPushButton{
            background-color: #266F5F;
            border: none;
            color: white;
            font-weight: bold;
            font-family: Poppins;
            font-size: 19px;
            border-radius: 5px;
        }
        QPushButton:pressed{
            background-color: #5490A7;
        }
        """)

        # TXT
        # REGISTER TEXT
        self.regtxt = QLabel("Service Details", self.header_register_green)
        self.regtxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.regtxt.setGeometry(
            0, 0, self.header_register_green.width(),
            self.header_register_green.height()
        )
        self.regtxt.setStyleSheet("""
            color: white;
            font-size: 19px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # PRICING TEXT
        self.pricetxt = QLabel("Pricing", self.header_cost_green)
        self.pricetxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.pricetxt.setGeometry(
            0, 0, self.header_cost_green.width(),
            self.header_cost_green.height()
        )
        self.pricetxt.setStyleSheet("""
            color: white;
            font-size: 19px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # SERVICE NAME TEXT
        self.nametxt = QLabel("Service Name:", self.main_register_green)
        self.nametxt.setGeometry(5, 50, 350, 40)
        self.nametxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # SERVICE NAME INPUT
        self.input_name = QLineEdit(self.main_register_green)
        self.input_name.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.input_name.setGeometry(5, 80, 370, 50)
        self.input_name.setPlaceholderText("e.g., Oil Change, Tire Rotation")
        self.input_name.setStyleSheet("""
        QLineEdit {
            color: black;          
            background-color: white;                    
            border: 2px solid #52AB97;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 14px;
            font-weight: bold;
            font-family: Poppins;
        }
        QLineEdit:focus {
            border: 2px solid #266F5F;
        }
        """)

        # DESCRIPTION TEXT
        self.desctxt = QLabel("Description:", self.main_register_green)
        self.desctxt.setGeometry(5, 140, 350, 40)
        self.desctxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # DESCRIPTION INPUT (QTextEdit for multiline)
        self.input_desc = QTextEdit(self.main_register_green)
        self.input_desc.setGeometry(5, 170, 370, 250)
        self.input_desc.setPlaceholderText("Enter service description...")
        self.input_desc.setStyleSheet("""
        QTextEdit {
            color: black;          
            background-color: white;                    
            border: 2px solid #52AB97;
            border-radius: 5px;
            padding: 10px;
            font-size: 13px;
            font-family: Poppins;
        }
        QTextEdit:focus {
            border: 2px solid #266F5F;
        }
        """)

        # PRICE TEXT
        self.pricetxt = QLabel("Price (PHP):", self.main_cost_green)
        self.pricetxt.setGeometry(5, 48, 350, 40)
        self.pricetxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # PRICE INPUT
        self.input_price = QLineEdit(self.main_cost_green)
        self.input_price.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.input_price.setGeometry(5, 80, 370, 50)
        self.input_price.setPlaceholderText("₱")
        self.input_price.setStyleSheet("""
        QLineEdit {
            color: black;          
            background-color: white;                    
            border: 2px solid #52AB97;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 30px;
            font-weight: bold;
            font-family: Poppins;
        }
        QLineEdit:focus {
            border: 2px solid #266F5F;
        }
        """)

        # DURATION TEXT
        self.durationtxt = QLabel("Estimated Duration:", self.main_cost_green)
        self.durationtxt.setGeometry(5, 140, 350, 40)
        self.durationtxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # DURATION INPUT
        self.input_duration = QLineEdit(self.main_cost_green)
        self.input_duration.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.input_duration.setGeometry(5, 170, 370, 50)
        self.input_duration.setPlaceholderText("e.g., 1 hour, 30 minutes")
        self.input_duration.setStyleSheet("""
        QLineEdit {
            color: black;          
            background-color: white;                    
            border: 2px solid #52AB97;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 14px;
            font-weight: bold;
            font-family: Poppins;
        }
        QLineEdit:focus {
            border: 2px solid #266F5F;
        }
        """)

    # ============ VIEW INTERFACE METHODS ============
    def load_service_data(self, service_data):
        """Load existing service data into the form"""
        if service_data:
            self.input_name.setText(service_data.get('ServiceType', ''))
            self.input_desc.setText(service_data.get('Description', ''))
            self.input_price.setText(str(service_data.get('Cost', '')))
            # Duration is not stored in DB, so we leave it empty

    def get_service_data(self):
        """Get all service data from inputs as a dictionary"""
        return {
            "service_name": self.input_name.text().strip(),
            "description": self.input_desc.toPlainText().strip(),
            "price": self.input_price.text().strip(),
            "duration": self.input_duration.text().strip()
        }

    def highlight_missing_fields(self, missing_fields):
        """Highlight fields that are missing with red border"""
        field_map = {
            "Service Name": self.input_name,
            "Description": self.input_desc,
            "Price": self.input_price,
            "Duration": self.input_duration
        }

        red_style_line = """
            QLineEdit {
                background-color: white;
                border: 2px solid red;
                border-radius: 5px;
                padding-left: 10px;
                font-size: 14px;
                font-weight: bold;
                font-family: Poppins;
                color: black;
            }
        """

        red_style_text = """
            QTextEdit {
                background-color: white;
                border: 2px solid red;
                border-radius: 5px;
                padding: 10px;
                font-size: 13px;
                font-family: Poppins;
                color: black;
            }
        """

        for field_name in missing_fields:
            if field_name in field_map:
                if field_name == "Description":
                    field_map[field_name].setStyleSheet(red_style_text)
                else:
                    field_map[field_name].setStyleSheet(red_style_line)

    def reset_field_styles(self):
        """Reset all field styles to normal"""
        normal_style = """
            QLineEdit {
                color: black;          
                background-color: white;                    
                border: 2px solid #52AB97;
                border-radius: 5px;
                padding-left: 10px;
                font-size: 14px;
                font-weight: bold;
                font-family: Poppins;
            }
            QLineEdit:focus {
                border: 2px solid #266F5F;
            }
        """

        text_style = """
            QTextEdit {
                color: black;          
                background-color: white;                    
                border: 2px solid #52AB97;
                border-radius: 5px;
                padding: 10px;
                font-size: 13px;
                font-family: Poppins;
            }
            QTextEdit:focus {
                border: 2px solid #266F5F;
            }
        """

        self.input_name.setStyleSheet(normal_style)
        self.input_duration.setStyleSheet(normal_style)
        self.input_desc.setStyleSheet(text_style)

        # Price has different style (bigger font)
        price_style = """
            QLineEdit {
                color: black;          
                background-color: white;                    
                border: 2px solid #52AB97;
                border-radius: 5px;
                padding-left: 10px;
                font-size: 30px;
                font-weight: bold;
                font-family: Poppins;
            }
            QLineEdit:focus {
                border: 2px solid #266F5F;
            }
        """
        self.input_price.setStyleSheet(price_style)

    def clear_inputs(self):
        """Clear all input fields"""
        self.input_name.setText("")
        self.input_desc.setText("")
        self.input_price.setText("")
        self.input_duration.setText("")

    def show_error(self, message):
        """Show error message"""
        from PyQt6.QtWidgets import QMessageBox
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Icon.Critical)
        msg.setWindowTitle("Error")
        msg.setText(message)
        msg.setStyleSheet("QLabel{ color: black; font-size: 14px; } QPushButton{ width: 80px; }")
        msg.exec()

    def show_success(self, message):
        """Show success message"""
        from PyQt6.QtWidgets import QMessageBox
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setWindowTitle("Success")
        msg.setText(message)
        msg.setStyleSheet("QLabel{ color: black; font-size: 14px; } QPushButton{ width: 80px; }")
        msg.exec()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EditServiceGui(service_id=1)
    window.show()
    sys.exit(app.exec())
