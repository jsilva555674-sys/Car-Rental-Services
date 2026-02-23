import sys
import os

from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
class ShowDetailCar(QWidget):
    def __init__(self):
        super().__init__()


    def setup_ui(self):
        # WINDOW
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setFixedSize(1050, 640)
        self.setStyleSheet("""
                           background-color: white;
                           border-radius: 30px;
                           """)

        # TOP GREEN
        self.top_bar = QFrame(self)
        self.top_bar.setGeometry(0, 0, 1050, 40)
        self.top_bar.setStyleSheet("""
            background-color: #266F5F;
            border: none;                       
            border-radius: 0px;
            border-bottom-left-radius: 5px;
            border-bottom-right-radius: 5px;
        """)

        # HEADER TEXT
        self.headertxt = QLabel(self.top_bar)
        self.headertxt.setText("Car Rental Fill Form")
        self.headertxt.setGeometry(10, -7, 200, 55)
        self.headertxt.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-weight: bold;
        """)

        # MINIMIZE BUTTON
        self.minimize_btn = QPushButton("", self.top_bar)
        self.minimize_btn.setGeometry(1000, 12, 14, 14)
        self.minimize_btn.setStyleSheet("""
            background-color: #f1c40f;
            border: none;
            border-radius: 7px;
        """)
        self.minimize_btn.clicked.connect(self.showMinimized)

        # CLOSE BUTTON
        self.close_btn = QPushButton("", self.top_bar)
        self.close_btn.setGeometry(1020, 12, 14, 14)
        self.close_btn.setStyleSheet("""
            background-color: #e74c3c;
            border: none;
            border-radius: 7px;
        """)
        self.close_btn.clicked.connect(self.close)

        # INSERT IMAGE - FRAME
        self.insert_image_frame = QLabel(self)
        self.insert_image_frame.setGeometry(720, 60, 290, 150)
        self.insert_image_frame.setStyleSheet("""
            background-color: #266F5F;
            border: none;                       
            border-radius: 0px;
            border-top-left-radius: 10px;
            border-top-right-radius: 10px;
            border-bottom-left-radius: 10px;
            border-bottom-right-radius: 10px;
        """)
        self.insert_image_frame.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # INSERT IMAGE - FOOTER
        self.insert_image_footer = QFrame(self)
        self.insert_image_footer.setGeometry(720, 190, 290, 40)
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
        self.brandM = QLabel(self.insert_image_footer)
        self.brandM.setText("BRAND MODEL")
        self.brandM.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.brandM.setGeometry(0, 5, 290, 30)
        self.brandM.setStyleSheet("""
        QLabel {
            color: white;          
            background-color: #0d2934;
            font-size: 15px;
            font-weight: bold;
        }
        """)

        # MAIN REGISTER GREEN
        self.main_form_green = QFrame(self)
        self.main_form_green.setGeometry(20, 60, 670, 510)
        self.main_form_green.setStyleSheet("""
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
        self.header_register_green.setGeometry(20, 60, 670, 55)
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
        self.main_cost_green.setGeometry(700, 240, 330, 380)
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
        self.header_cost_green.setGeometry(700, 240, 330, 45)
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
        # Proceed To Payment BUTTON
        self.paybtn = QPushButton("Proceed To Payment", self)
        self.paybtn.clicked.connect(self.open_payment)
        self.paybtn.setGeometry(195, 585, 260, 40)
        self.paybtn.setStyleSheet("""
        QPushButton{
            background-color: #266F5F;
            border: none;
            font-weight: bold;
            font-size: 19px;
            border-radius: 5px;
            color: white;
        }
        QPushButton:hover{
            background-color: #52AB97;
        }
        QPushButton:pressed{
            background-color: #5490A7;
        }
        """)
        # Connect button to the payment flow

        # TXT
        # REGISTER TEXT
        self.regtxt = QLabel("""
        Ready to continue with the rental?
        Kindly complete the form to proceed.""",
                             self.header_register_green)
        self.regtxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.regtxt.setGeometry(0, -25, 670, 80)
        self.regtxt.setStyleSheet("""
            color: white;
            font-size: 15px;
        """)

        # COST TEXT
        self.costxt = QLabel("Car Information", self.header_cost_green)
        self.costxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.costxt.setGeometry(0, 0, 330, 40)
        self.costxt.setStyleSheet("""
            color: white;
            font-size: 19px;
            font-weight: bold;
        """)

        # Fill
        # FULL NAME TEXT
        self.FullName = QLabel("Fullname", self.main_form_green)
        self.FullName.setGeometry(5, 60, 350, 40)
        self.FullName.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # FUEL TEXT
        self.Homeadd = QLabel("Home Address", self.main_form_green)
        self.Homeadd.setGeometry(5, 130, 350, 40)
        self.Homeadd.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # PhoneN TEXT
        self.PhoneN = QLabel("Phone Number", self.main_form_green)
        self.PhoneN.setGeometry(5, 200, 350, 40)
        self.PhoneN.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # Email TEXT
        self.email = QLabel("Email", self.main_form_green)
        self.email.setGeometry(5, 270, 350, 40)
        self.email.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # DL TEXT
        self.dlicense = QLabel("Driver's License No.", self.main_form_green)
        self.dlicense.setGeometry(5, 340, 350, 40)
        self.dlicense.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # PickupD TEXT
        self.pickupd = QLabel("Pick-up Date", self.main_form_green)
        self.pickupd.setGeometry(5, 410, 350, 40)
        self.pickupd.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # DropoffD TEXT
        self.dropoffd = QLabel("Drop-off Date", self.main_form_green)
        self.dropoffd.setGeometry(320, 410, 350, 40)
        self.dropoffd.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # Input
        # Fullname INPUT
        self.nameinput = QLineEdit(self.main_form_green)
        self.nameinput.setGeometry(10, 90, 650, 30)
        self.nameinput.setPlaceholderText("eg. Juan Dela Cruz")
        self.nameinput.setStyleSheet("""
        QLineEdit {
            color: black;
            background-color: white;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 15px;
            font-weight: bold;
        }
        QLineEdit:hover {
            border: 2px solid #266F5F;
        }
        """)

        # Home Input INPUT
        self.homeinput = QLineEdit(self.main_form_green)
        self.homeinput.setGeometry(10, 160, 650, 30)
        self.homeinput.setPlaceholderText("eg. 123 Sample Street, Davao City")
        self.homeinput.setStyleSheet("""
        QLineEdit {
            color: black;
            background-color: white;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 15px;
            font-weight: bold;
        }
        QLineEdit:hover {
            border: 2px solid #266F5F;
        }
        """)

        # Phone INPUT
        self.phoneinput = QLineEdit(self.main_form_green)
        self.phoneinput.setGeometry(10, 230, 650, 30)
        self.phoneinput.setPlaceholderText("eg. 0912 345 8789")
        self.phoneinput.setStyleSheet("""
                QLineEdit {
                    color: black;
                    background-color: white;
                    border-radius: 5px;
                    padding-left: 10px;
                    font-size: 15px;
                    font-weight: bold;
                }
                QLineEdit:hover {
                    border: 2px solid #266F5F;
                }
                """)

        # Email INPUT
        self.emailinput = QLineEdit(self.main_form_green)
        self.emailinput.setGeometry(10, 300, 650, 30)
        self.emailinput.setPlaceholderText("eg. juandelacruz@email.com")
        self.emailinput.setStyleSheet("""
                        QLineEdit {
                            color: black;
                            background-color: white;
                            border-radius: 5px;
                            padding-left: 10px;
                            font-size: 15px;
                            font-weight: bold;
                        }
                        QLineEdit:hover {
                            border: 2px solid #266F5F;
                        }
                        """)

        # DL INPUT
        self.dlicenseinput = QLineEdit(self.main_form_green)
        self.dlicenseinput.setGeometry(10, 370, 650, 30)
        self.dlicenseinput.setPlaceholderText("eg. N01-23-123456")
        self.dlicenseinput.setStyleSheet("""
                                QLineEdit {
                                    color: black;
                                    background-color: white;
                                    border-radius: 5px;
                                    padding-left: 10px;
                                    font-size: 15px;
                                    font-weight: bold;
                                }
                                QLineEdit:hover {
                                    border: 2px solid #266F5F;
                                }
                                """)

        # Pickup Calendar INPUT
        self.calendar_pickup = QDateEdit(self.main_form_green)
        self.calendar_pickup.setGeometry(10, 440, 310, 30)
        self.calendar_pickup.setCalendarPopup(True)
        self.calendar_pickup.setDate(QDate.currentDate())
        self.calendar_pickup.setStyleSheet("""
                QDateEdit {
                    color: black;
                    background-color: white;
                    border-radius: 5px;
                    padding-left: 10px;
                    font-size: 15px;
                    font-weight: bold;
                }
                """)

        # Dropoff Calendar INPUT
        self.calendar_dropoff = QDateEdit(self.main_form_green)
        self.calendar_dropoff.setGeometry(325, 440, 310, 30)
        self.calendar_dropoff.setCalendarPopup(True)
        self.calendar_dropoff.setDate(QDate.currentDate().addDays(1))  # Default next day
        self.calendar_dropoff.setStyleSheet("""
                QDateEdit {
                    color: black;
                    background-color: white;
                    border-radius: 5px;
                    padding-left: 10px;
                    font-size: 15px;
                    font-weight: bold;
                }
                """)

        # Car Info
        # Transmission TEXT
        self.transtxt = QLabel("Transmission:", self.main_cost_green)
        self.transtxt.setGeometry(5, 40, 350, 40)
        self.transtxt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # Gasoline TEXT
        self.gastxt = QLabel("Fuel Type:", self.main_cost_green)
        self.gastxt.setGeometry(5, 90, 350, 40)
        self.gastxt.setStyleSheet("""
                    color: #3b3b3b;
                    font-size: 15px;
                    font-weight: bold;
                """)

        # Seats TEXT
        self.seatstxt = QLabel("Seats:", self.main_cost_green)
        self.seatstxt.setGeometry(5, 140, 350, 40)
        self.seatstxt.setStyleSheet("""
                            color: #3b3b3b;
                            font-size: 15px;
                            font-weight: bold;
                        """)

        # Luggage TEXT
        self.lugtxt = QLabel("Luggage:", self.main_cost_green)
        self.lugtxt.setGeometry(5, 190, 350, 40)
        self.lugtxt.setStyleSheet("""
                                    color: #3b3b3b;
                                    font-size: 15px;
                                    font-weight: bold;
                                """)

        # A/C TEXT
        self.actxt = QLabel("A/C:", self.main_cost_green)
        self.actxt.setGeometry(5, 240, 350, 40)
        self.actxt.setStyleSheet("""
                                    color: #3b3b3b;
                                    font-size: 15px;
                                    font-weight: bold;
                                """)

        # FuelEff TEXT
        self.fuelefftxt = QLabel("Fuel Efficiency:", self.main_cost_green)
        self.fuelefftxt.setGeometry(5, 290, 350, 40)
        self.fuelefftxt.setStyleSheet("""
                                    color: #3b3b3b;
                                    font-size: 15px;
                                    font-weight: bold;
                                """)

        # Text
        # Transmission INPUT
        self.transed = QLineEdit(self.main_cost_green)
        self.transed.setReadOnly(True)
        self.transed.setGeometry(5, 70, 320, 30)
        self.transed.setText("Loading...")
        self.transed.setStyleSheet("""
        QLineEdit {
            color: black;
            background-color: white;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 15px;
            font-weight: bold;
        }
        """)

        # Gasoline INPUT
        self.gased = QLineEdit(self.main_cost_green)
        self.gased.setReadOnly(True)
        self.gased.setGeometry(5, 120, 320, 30)
        self.gased.setText("Loading...")
        self.gased.setStyleSheet("""
                QLineEdit {
                    color: black;
                    background-color: white;
                    border-radius: 5px;
                    padding-left: 10px;
                    font-size: 15px;
                    font-weight: bold;
                }
                """)

        # Seats INPUT
        self.seatsed = QLineEdit(self.main_cost_green)
        self.seatsed.setReadOnly(True)
        self.seatsed.setGeometry(5, 170, 320, 30)
        self.seatsed.setText("Loading...")
        self.seatsed.setStyleSheet("""
                        QLineEdit {
                            color: black;
                            background-color: white;
                            border-radius: 5px;
                            padding-left: 10px;
                            font-size: 15px;
                            font-weight: bold;
                        }
                        """)

        # Luggage INPUT
        self.luged = QLineEdit(self.main_cost_green)
        self.luged.setReadOnly(True)
        self.luged.setGeometry(5, 220, 320, 30)
        self.luged.setText("Loading...")
        self.luged.setStyleSheet("""
                                QLineEdit {
                                    color: black;
                                    background-color: white;
                                    border-radius: 5px;
                                    padding-left: 10px;
                                    font-size: 15px;
                                    font-weight: bold;
                                }
                                """)

        # A/C INPUT
        self.aced = QLineEdit(self.main_cost_green)
        self.aced.setReadOnly(True)
        self.aced.setGeometry(5, 270, 320, 30)
        self.aced.setText("Loading...")
        self.aced.setStyleSheet("""
                                        QLineEdit {
                                            color: black;
                                            background-color: white;
                                            border-radius: 5px;
                                            padding-left: 10px;
                                            font-size: 15px;
                                            font-weight: bold;
                                        }
                                        """)

        # Fueleff INPUT
        self.fueleff = QLineEdit(self.main_cost_green)
        self.fueleff.setReadOnly(True)
        self.fueleff.setGeometry(5, 320, 320, 30)
        self.fueleff.setText("Loading...")
        self.fueleff.setStyleSheet("""
                                                QLineEdit {
                                                    color: black;
                                                    background-color: white;
                                                    border-radius: 5px;
                                                    padding-left: 10px;
                                                    font-size: 15px;
                                                    font-weight: bold;
                                                }
                                                """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ShowDetailCar()
    window.show()
    sys.exit(app.exec())