import sys
import shutil
import os
from PyQt6.QtWidgets import (
    QWidget, QFrame, QLabel, QApplication, QPushButton, QLineEdit, QFileDialog
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap


class RegisterCarGui(QWidget):
    car_registered = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        # WINDOW
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )

        self.setFixedSize(836, 485)  # 1050, 640 for fill form(prev Size)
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
        self.headertxt.setText("Register Car")
        self.headertxt.setGeometry(10, -7, 200, 55)
        self.headertxt.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # INSERT IMAGE - FRAME
        self.insert_image_frame = QLabel(self)
        self.insert_image_frame.setGeometry(430, 200, 360, 200)
        self.insert_image_frame.setStyleSheet("""
            background-color: #266F5F;
            border: none;                       
            border-radius: 0px;
            border-top-left-radius: 10px;
            border-top-right-radius: 10px;
            border-bottom-left-radius: 10px;
            border-bottom-right-radius: 10px;
        """)

        # INSERT IMAGE - FOOTER
        self.insert_image_footer = QFrame(self)
        self.insert_image_footer.setGeometry(430, 365, 360, 40)
        self.insert_image_footer.setStyleSheet("""
            background-color: #0D2934;
            border: none;                       
            border-radius: 0px;
            border-top-left-radius: 0px;
            border-top-right-radius: 0px;
            border-bottom-left-radius: 10px;
            border-bottom-right-radius: 10px;
        """)

        # BRAND MODEL INPUT
        self.brandM = QLineEdit(self.insert_image_footer)
        self.brandM.setPlaceholderText("BRAND MODEL")
        self.brandM.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.brandM.setGeometry(75, 5, 210, 30)
        self.brandM.setStyleSheet("""
        QLineEdit {
            color: white;          
            background-color: #0D2934;
            font-size: 20px;
            font-weight: bold;
            font-family: Poppins;
        }
        """)

        # MAIN REGISTER GREEN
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

        # MAIN COST GREEN
        self.main_cost_green = QFrame(self)
        self.main_cost_green.setGeometry(420, 45, 380, 140)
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

        # BUTTON
        # REGISTER CAR BUTTON
        self.regcarbtn = QPushButton("Register Car", self)
        self.regcarbtn.setGeometry(480, 420, 260, 40)
        self.regcarbtn.setStyleSheet("""
        QPushButton{
            background-color: #266F5F;
            border: none;
            font-weight: bold;
            font-family: Poppins;


            font-size: 19px;
            border-radius: 5px;
        }
        QPushButton:pressed{
            background-color: #5490A7;
        }
        """)

        # NO .clicked.connect() - Controller handles it

        # TXT
        # REGISTER TEXT
        self.regtxt = QLabel("Register Car", self.header_register_green)
        self.regtxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.regtxt.setGeometry(0, 0, 140, 40)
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

        # COST TEXT
        self.costxt = QLabel("Cost", self.header_cost_green)
        self.costxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.costxt.setGeometry(0, 0, 140, 40)
        self.costxt.setGeometry(
            0, 0, self.header_register_green.width(),
            self.header_register_green.height()
        )
        self.costxt.setStyleSheet("""
            color: white;
            font-size: 19px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # REGISTER

        # TRANSMISSION TEXT
        self.transtxt = QLabel("Transmission:", self.main_register_green)
        self.transtxt.setGeometry(5, 100, 350, 40)
        self.transtxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;

        """)

        # FUEL TEXT
        self.fueltxt = QLabel("Fuel:", self.main_register_green)
        self.fueltxt.setGeometry(5, 150, 350, 40)
        self.fueltxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;

        """)

        # SEATS TEXT
        self.seatstxt = QLabel("Seats:", self.main_register_green)
        self.seatstxt.setGeometry(5, 200, 350, 40)
        self.seatstxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;

        """)

        # LUGGAGE TEXT
        self.lugtxt = QLabel("Luggage:", self.main_register_green)
        self.lugtxt.setGeometry(5, 250, 350, 40)
        self.lugtxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;

        """)

        # A/C TEXT
        self.actxt = QLabel("A/C:", self.main_register_green)
        self.actxt.setGeometry(5, 300, 350, 40)
        self.actxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;

        """)

        # FUEL EFFICIENCY TEXT
        self.fueleff = QLabel("Fuel Efficiency:", self.main_register_green)
        self.fueleff.setGeometry(5, 350, 350, 40)
        self.fueleff.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;

        """)

        # TEXT INPUT
        # TRANSMISSION INPUT
        self.input_trans = QLineEdit(self.main_register_green)
        self.input_trans.setGeometry(5, 130, 370, 30)
        self.input_trans.setPlaceholderText("e.g Automatic/Manual")
        self.input_trans.setStyleSheet("""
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

        # FUEL INPUT
        self.input_fuel = QLineEdit(self.main_register_green)
        self.input_fuel.setGeometry(5, 180, 370, 30)
        self.input_fuel.setPlaceholderText("e.g Gasoline")
        self.input_fuel.setStyleSheet("""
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

        # SEATS INPUT
        self.input_seats = QLineEdit(self.main_register_green)
        self.input_seats.setGeometry(5, 230, 370, 30)
        self.input_seats.setPlaceholderText("e.g 4 Seats")
        self.input_seats.setStyleSheet("""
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

        # LUGGAGE INPUT
        self.input_luggage = QLineEdit(self.main_register_green)
        self.input_luggage.setGeometry(5, 280, 370, 30)
        self.input_luggage.setPlaceholderText("e.g 2 bags")
        self.input_luggage.setStyleSheet("""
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

        # A/C INPUT
        from PyQt6.QtWidgets import QWidget, QRadioButton, QButtonGroup
        self.radio_yes = QRadioButton("Yes", self.main_register_green)
        self.radio_no = QRadioButton("No", self.main_register_green)
        self.radio_yes.setChecked(True)
        self.radio_yes.setStyleSheet("""
            QRadioButton {
                font-size: 14px;
                font-weight: bold;
                font-family: Poppins;
                color: #3b3b3b;
            }

            QRadioButton::indicator {
                width: 10px;                 
                height: 10px;
                border-radius: 5px;         
                border: 2px solid #52AB97;   
                background-color: white;      
            }

            QRadioButton::indicator:checked {
                border: 2px solid #52AB97;
                background-color: #266F5F;
            }
            """)
        self.radio_no.setStyleSheet("""
            QRadioButton {
                font-size: 14px;
                font-weight: bold;
                font-family: Poppins;
                color: #3b3b3b;
            }

            QRadioButton::indicator {
                width: 10px;                 
                height: 10px;
                border-radius: 5px;         
                border: 2px solid #52AB97;   
                background-color: white;      
            }

            QRadioButton::indicator:checked {
                border: 2px solid #52AB97;
                background-color: #266F5F;
            }
            """)
        self.radio_yes.setGeometry(5, 330, 60, 30)
        self.radio_no.setGeometry(70, 330, 60, 30)
        self.radio_group = QButtonGroup(self.main_register_green)
        self.radio_group.addButton(self.radio_yes)
        self.radio_group.addButton(self.radio_no)

        # FUEL EFFICIENCY INPUT
        self.input_eff = QLineEdit(self.main_register_green)
        self.input_eff.setGeometry(5, 380, 370, 30)
        self.input_eff.setPlaceholderText("e.g 16-18 km/L")
        self.input_eff.setStyleSheet("""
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

        # COST
        # COST TEXT
        self.costxt = QLabel("Cost(PHP):", self.main_cost_green)
        self.costxt.setGeometry(5, 48, 350, 40)
        self.costxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
            font-family: Poppins;

        """)

        # COST INPUT
        self.input_cost = QLineEdit(self.main_cost_green)
        self.input_cost.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.input_cost.setGeometry(5, 80, 370, 50)
        self.input_cost.setPlaceholderText("₱")
        self.input_cost.setStyleSheet("""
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

        # Initialize image filename
        self.image_filename = None

        # UPLOAD IMAGE BUTTON
        self.upload_img_btn = QPushButton("Upload Image", self)
        self.upload_img_btn.setGeometry(480, 275, 260, 40)
        self.upload_img_btn.setStyleSheet("""
        QPushButton {
            background-color: #266F5F;
            color: white;
            font-weight: bold;
            font-size: 16px;
            border-radius: 5px;
        }
        QPushButton:pressed {
            background-color: #5490A7;
        }
        """)
        self.upload_img_btn.clicked.connect(self.upload_image)



    def upload_image(self):
        """Open file dialog, copy image to assets, show preview"""
        file_dialog = QFileDialog()
        file_path, _ = file_dialog.getOpenFileName(
            self, "Select Car Image", "", "Images (*.png *.jpg *.jpeg *.bmp)"
        )
        if file_path:
            # Copy image to assets folder
            dest_dir = r"C:\Users\NCGC\PycharmProjects\PythonCodes\assets\car"
            os.makedirs(dest_dir, exist_ok=True)
            file_name = os.path.basename(file_path)
            dest_path = os.path.join(dest_dir, file_name)

            try:
                shutil.copy(file_path, dest_path)
                self.image_filename = file_name  # save filename for DB insertion

                # Display preview in insert_image_frame
                pixmap = QPixmap(dest_path).scaled(
                    self.insert_image_frame.width(),
                    self.insert_image_frame.height(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
                self.insert_image_frame.setStyleSheet("background-color: white; border-radius: 10px;")
                self.insert_image_frame.setPixmap(pixmap)
                self.insert_image_frame.setScaledContents(True)
            except Exception as e:
                self.show_error(f"Failed to upload image:\n{e}")

    # ============ VIEW INTERFACE METHODS ============
    # Methods for controller to interact with view

    def get_car_data(self):
        """Get all car data from inputs as a dictionary"""
        if self.radio_yes.isChecked():
            ac = "Yes"
        else:
            ac = "No"

        return {
            "brand": self.brandM.text().strip(),
            "transmission": self.input_trans.text().strip(),
            "fuel": self.input_fuel.text().strip(),
            "seats": self.input_seats.text().strip(),
            "luggage": self.input_luggage.text().strip(),
            "fuel_efficiency": self.input_eff.text().strip(),
            "cost": self.input_cost.text().strip(),
            "ac": ac,
            "image": self.image_filename  # <-- add this
        }

    def highlight_missing_fields(self, missing_fields):
        """
        Highlight fields that are missing with red border
        :param missing_fields: List of field names to highlight
        """
        field_map = {
            "Brand": self.brandM,
            "Transmission": self.input_trans,
            "Fuel": self.input_fuel,
            "Seats": self.input_seats,
            "Luggage": self.input_luggage,
            "Fuel Efficiency": self.input_eff,
            "Cost": self.input_cost
        }

        red_style = """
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

        for field_name in missing_fields:
            if field_name in field_map:
                field_map[field_name].setStyleSheet(red_style)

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

        self.input_trans.setStyleSheet(normal_style)
        self.input_fuel.setStyleSheet(normal_style)
        self.input_seats.setStyleSheet(normal_style)
        self.input_luggage.setStyleSheet(normal_style)
        self.input_eff.setStyleSheet(normal_style)

        # Cost has different style (bigger font)
        cost_style = """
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
        self.input_cost.setStyleSheet(cost_style)

        # Brand has different style (white on dark)
        brand_style = """
            QLineEdit {
                color: white;          
                background-color: #0D2934;
                font-size: 20px;
                font-weight: bold;
                font-family: Poppins;
            }
        """
        self.brandM.setStyleSheet(brand_style)

    def clear_inputs(self):
        """Clear all input fields"""
        self.brandM.setText("")
        self.input_trans.setText("")
        self.input_fuel.setText("")
        self.input_seats.setText("")
        self.input_luggage.setText("")
        self.input_eff.setText("")
        self.input_cost.setText("")
        self.radio_yes.setChecked(True)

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
    window = RegisterCarGui()
    window.show()
    sys.exit(app.exec())