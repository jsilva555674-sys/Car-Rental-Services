import sys

from PyQt6.QtWidgets import *
from PyQt6.QtCore import *

# Import the service model for database operations
try:
    from controllers.database import service as service_model, customer as customer_model, \
        service_booking as booking_model

    get_service_details = service_model.get_service_details
except ImportError:
    import sys
    sys.path.append('D:/Python Codes/Codes/model/database')
    from controllers.database.service import get_service_details

try:
    pass
except ImportError:
    import sys
    sys.path.append('D:/Python Codes/Codes/model/database')
    import service_booking as booking_model

try:
    pass
except ImportError:
    import sys
    sys.path.append('D:/Python Codes/Codes/model/database')
    import customer as customer_model

# Import Payment and Receipt windows
Payment = None
Receipt = None

try:
    from Codes.view.Customer.Payment import Payment
    from Codes.view.Customer.Receipt import Receipt
    print("✅ Payment and Receipt imported successfully")
except ImportError:
    try:
        sys.path.append('D:/Python Codes/Codes/view/Customer')
        from Payment import Payment
        from Receipt import Receipt
        print("✅ Payment and Receipt imported (alternative path)")
    except ImportError:
        print("⚠️ Could not import Payment or Receipt windows")


class FillFormService(QWidget):
    def __init__(self, service_id=None):
        super().__init__()
        self.service_id = service_id
        self.service_data = None
        self.customer_id = None
        self.booking_id = None
        self.payment_dialog = None
        self.setup_ui()

        # Load service data if service_id is provided
        if self.service_id:
            self.load_service_data()

    def load_service_data(self):
        """Fetch service data from database and populate fields"""
        if not self.service_id:
            print("❌ No service ID provided")
            return

        # Fetch service details from database
        self.service_data = get_service_details(self.service_id)

        if self.service_data:
            print(f"✅ Loaded service data: {self.service_data}")
            self.populate_service_info()
        else:
            print(f"❌ Failed to load service with ID: {self.service_id}")
            self._show_message("Error", f"Could not load service details for ID: {self.service_id}")

    def populate_service_info(self):
        """Populate the UI with service data from database"""
        if not self.service_data:
            return

        # Update Service Type label
        service_type = self.service_data.get('ServiceType', 'N/A')
        self.service_name.setText(service_type.upper())

        # Update Description
        description = self.service_data.get('Description', 'N/A')
        self.desc_display.setPlainText(description)

        # Update Cost
        cost = self.service_data.get('Cost', 'N/A')
        self.cost_display.setText(f"₱{cost}")

    def save_customer_and_booking(self):
        """Save customer data and create service booking in database"""
        print("\n🔄 Starting save_customer_and_booking...")

        # Validate form first
        errors = self.validate_form()

        if errors:
            error_message = "Please fix the following errors:\n\n" + "\n".join(f"• {error}" for error in errors)
            self._show_message("Validation Error", error_message)
            return False

        # Get input values
        full_name = self.nameinput.text().strip()
        address = self.homeinput.text().strip()
        phone = self.phoneinput.text().strip()
        email = self.emailinput.text().strip()
        license = self.dlicenseinput.text().strip()

        try:
            print("🔍 Checking if customer exists...")
            # Check if customer already exists by license number
            existing_customer = customer_model.customer_exists(license_number=license)

            if existing_customer["exists"]:
                customer_info = existing_customer["customer"]
                self.customer_id = customer_info['CustomerID']
                print(f"✅ Using existing customer ID: {self.customer_id}")
            else:
                print("📝 Registering new customer...")
                # Check if email already exists
                existing_email = customer_model.customer_exists(email=email)
                if existing_email["exists"]:
                    self._show_message("Email Already Exists",
                        f"This email is already registered to: {existing_email['customer']['FullName']}")
                    return False

                # Register new customer
                self.customer_id = customer_model.register_customer(
                    full_name=full_name,
                    address=address,
                    phone_number=phone,
                    email=email,
                    license_number=license
                )

                if not self.customer_id:
                    self._show_message("Registration Failed", "Failed to register customer. Please try again.")
                    return False

                print(f"✅ New customer registered with ID: {self.customer_id}")

            # Create service booking
            print("📝 Creating service booking...")
            service_date = self.calendar_service.date()

            # Get cost
            cost = self.service_data.get('Cost', 0)
            cost = float(cost)

            print(f"   Service Date: {service_date.toString('yyyy-MM-dd')}")
            print(f"   Cost: ₱{cost:.2f}")

            # Create booking
            self.booking_id = booking_model.create_service_booking(
                customer_id=self.customer_id,
                service_id=self.service_id,
                service_date=service_date.toString("yyyy-MM-dd"),
                total_cost=cost
            )

            if not self.booking_id:
                self._show_message("Booking Failed", "Failed to create service booking. Please try again.")
                return False

            print(f"✅ Service booking created with ID: {self.booking_id}")
            print(f"   Customer ID: {self.customer_id}")
            print(f"   Service ID: {self.service_id}")
            print(f"   Date: {service_date.toString('yyyy-MM-dd')}")
            print(f"   Total Cost: ₱{cost:.2f}")

            # Store booking info for later
            self.booking_info = {
                'customer_id': self.customer_id,
                'service_id': self.service_id,
                'booking_id': self.booking_id,
                'service_type': self.service_data.get('ServiceType', 'N/A'),
                'total_price': cost
            }

            return True

        except Exception as e:
            print(f"❌ Error saving customer/booking data: {e}")
            import traceback
            traceback.print_exc()
            self._show_message("Error", f"An error occurred while saving data:\n{str(e)}")
            return False

    def setup_ui(self):
        # WINDOW
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )

        self.setFixedSize(950, 640)
        self.setStyleSheet("""
                           background-color: white;
                           border-radius: 30px;
                           """)

        # TOP GREEN
        self.top_bar = QFrame(self)
        self.top_bar.setGeometry(0, 0, 950, 40)
        self.top_bar.setStyleSheet("""
            background-color: #266F5F;
            border: none;                       
            border-radius: 0px;
            border-bottom-left-radius: 5px;
            border-bottom-right-radius: 5px;
        """)

        # HEADER TEXT
        self.headertxt = QLabel(self.top_bar)
        self.headertxt.setText("Service Booking Form")
        self.headertxt.setGeometry(10, -7, 200, 55)
        self.headertxt.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-weight: bold;
        """)

        # MAIN REGISTER GREEN
        self.main_form_green = QFrame(self)
        self.main_form_green.setGeometry(20, 60, 580, 510)
        self.main_form_green.setStyleSheet("""
            background-color: #71CFBA;
            border: none;                       
            border-radius: 5px;
        """)

        # HEADER REGISTER GREEN
        self.header_register_green = QFrame(self)
        self.header_register_green.setGeometry(20, 60, 580, 55)
        self.header_register_green.setStyleSheet("""
            background-color: #52AB97;
            border: none;                       
            border-radius: 5px;
        """)

        # MAIN SERVICE INFO GREEN
        self.main_service_green = QFrame(self)
        self.main_service_green.setGeometry(620, 60, 310, 560)
        self.main_service_green.setStyleSheet("""
            background-color: #71CFBA;
            border: none;                       
            border-radius: 5px;
        """)

        # HEADER SERVICE INFO GREEN
        self.header_service_green = QFrame(self)
        self.header_service_green.setGeometry(620, 60, 310, 45)
        self.header_service_green.setStyleSheet("""
            background-color: #52AB97;
            border: none;                       
            border-radius: 5px;
        """)

        # SERVICE NAME FOOTER
        self.service_footer = QFrame(self.main_service_green)
        self.service_footer.setGeometry(0, 520, 310, 40)
        self.service_footer.setStyleSheet("""
            background-color: #0D2934;
            border: none;
            border-radius: 5px;
        """)

        # SERVICE NAME
        self.service_name = QLabel(self.service_footer)
        self.service_name.setText("SERVICE NAME")
        self.service_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.service_name.setGeometry(0, 5, 310, 30)
        self.service_name.setStyleSheet("""
        QLabel {
            color: white;          
            background-color: #0d2934;
            font-size: 15px;
            font-weight: bold;
        }
        """)

        # BUTTON - Proceed To Payment
        self.paybtn = QPushButton("Proceed To Payment", self)
        self.paybtn.clicked.connect(self.open_payment)
        self.paybtn.setGeometry(125, 585, 260, 40)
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

        # REGISTER TEXT
        self.regtxt = QLabel("""
        Ready to book this service?
        Kindly complete the form to proceed.""",
                             self.header_register_green)
        self.regtxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.regtxt.setGeometry(0, -25, 580, 80)
        self.regtxt.setStyleSheet("""
            color: white;
            font-size: 15px;
        """)

        # SERVICE INFO TEXT
        self.servicetxt = QLabel("Service Information", self.header_service_green)
        self.servicetxt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.servicetxt.setGeometry(0, 0, 310, 40)
        self.servicetxt.setStyleSheet("""
            color: white;
            font-size: 19px;
            font-weight: bold;
        """)

        # FULL NAME TEXT
        self.FullName = QLabel("Fullname", self.main_form_green)
        self.FullName.setGeometry(5, 60, 350, 40)
        self.FullName.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # HOME ADDRESS TEXT
        self.Homeadd = QLabel("Home Address", self.main_form_green)
        self.Homeadd.setGeometry(5, 130, 350, 40)
        self.Homeadd.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # PHONE NUMBER TEXT
        self.PhoneN = QLabel("Phone Number", self.main_form_green)
        self.PhoneN.setGeometry(5, 200, 350, 40)
        self.PhoneN.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # EMAIL TEXT
        self.email = QLabel("Email", self.main_form_green)
        self.email.setGeometry(5, 270, 350, 40)
        self.email.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # DRIVER'S LICENSE TEXT
        self.dlicense = QLabel("Driver's License No.", self.main_form_green)
        self.dlicense.setGeometry(5, 340, 350, 40)
        self.dlicense.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # SERVICE DATE TEXT
        self.service_date = QLabel("Service Date", self.main_form_green)
        self.service_date.setGeometry(5, 410, 350, 40)
        self.service_date.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # FULLNAME INPUT
        self.nameinput = QLineEdit(self.main_form_green)
        self.nameinput.setGeometry(10, 90, 560, 30)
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

        # HOME ADDRESS INPUT
        self.homeinput = QLineEdit(self.main_form_green)
        self.homeinput.setGeometry(10, 160, 560, 30)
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

        # PHONE INPUT
        self.phoneinput = QLineEdit(self.main_form_green)
        self.phoneinput.setGeometry(10, 230, 560, 30)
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

        # EMAIL INPUT
        self.emailinput = QLineEdit(self.main_form_green)
        self.emailinput.setGeometry(10, 300, 560, 30)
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

        # DRIVER'S LICENSE INPUT
        self.dlicenseinput = QLineEdit(self.main_form_green)
        self.dlicenseinput.setGeometry(10, 370, 560, 30)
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

        # SERVICE DATE CALENDAR
        self.calendar_service = QDateEdit(self.main_form_green)
        self.calendar_service.setGeometry(10, 440, 560, 30)
        self.calendar_service.setCalendarPopup(True)
        self.calendar_service.setDate(QDate.currentDate().addDays(1))
        self.calendar_service.setStyleSheet("""
        QDateEdit {
            color: black;
            background-color: white;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 15px;
            font-weight: bold;
        }
        """)

        # SERVICE INFORMATION LABELS
        # DESCRIPTION TEXT
        self.desc_txt = QLabel("Description:", self.main_service_green)
        self.desc_txt.setGeometry(5, 40, 300, 40)
        self.desc_txt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 18px;
            font-weight: bold;
        """)

        # DESCRIPTION DISPLAY
        self.desc_display = QTextEdit(self.main_service_green)
        self.desc_display.setReadOnly(True)
        self.desc_display.setGeometry(5, 70, 300, 350)
        self.desc_display.setPlaceholderText("Service description...")
        self.desc_display.setStyleSheet("""
        QTextEdit {
            color: black;
            background-color: white;
            border-radius: 5px;
            padding: 10px;
            font-size: 14px;
        }
        """)

        # COST TEXT
        self.cost_txt = QLabel("Cost:", self.main_service_green)
        self.cost_txt.setGeometry(5, 430, 300, 40)
        self.cost_txt.setStyleSheet("""
            color: #3b3b3b;
            font-size: 15px;
            font-weight: bold;
        """)

        # COST DISPLAY
        self.cost_display = QLineEdit(self.main_service_green)
        self.cost_display.setReadOnly(True)
        self.cost_display.setGeometry(5, 460, 300, 40)
        self.cost_display.setText("₱0.00")
        self.cost_display.setStyleSheet("""
        QLineEdit {
            color: black;
            background-color: white;
            border-radius: 5px;
            padding-left: 10px;
            font-size: 18px;
            font-weight: bold;
        }
        """)

    def open_payment(self):
        print("➡️ Proceed to payment")

        # Save customer and booking first
        success = self.save_customer_and_booking()
        if not success:
            return

        # Open payment dialog
        self.payment_dialog = Payment(self)
        self.payment_dialog.payment_confirmed.connect(self.handle_payment_confirmed)
        self.payment_dialog.exec()

    def handle_payment_confirmed(self, payment_data):
        print("✅ Payment confirmed:", payment_data)

        receipt_data = {
            **self.booking_info,
            **payment_data,
            'car_brand': self.booking_info['service_type'],  # Use service_type as display name
            'price_per_day': self.booking_info['total_price'],
            'days': 1,  # Services are one-time
            'rental_id': self.booking_info['booking_id']
        }

        self.open_receipt(receipt_data)

    def open_receipt(self, receipt_data):
        if Receipt is None:
            self._show_message("Error", "Receipt window not found.")
            return

        receipt_dialog = Receipt(receipt_data, self)
        receipt_dialog.exec()


    def _show_message(self, title, text):
        """Custom message dialog — title on top, text below, no icon"""
        from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton
        dlg = QDialog(self)
        dlg.setWindowTitle(title)
        dlg.setFixedWidth(380)
        dlg.setStyleSheet("""
            QDialog {
                background-color: #f9f9f9;
            }
        """)

        layout = QVBoxLayout(dlg)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(14)

        title_label = QLabel(title)
        title_label.setStyleSheet("""
            color: #1a1a1a;
            font-size: 15px;
            font-weight: bold;
        """)
        title_label.setWordWrap(True)

        text_label = QLabel(text)
        text_label.setStyleSheet("""
            color: #333333;
            font-size: 13px;
        """)
        text_label.setWordWrap(True)

        ok_btn = QPushButton("OK")
        ok_btn.setFixedHeight(36)
        ok_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #266F5F;
            }
        """)
        ok_btn.clicked.connect(dlg.accept)

        layout.addWidget(title_label)
        layout.addWidget(text_label)
        layout.addWidget(ok_btn)

        dlg.exec()

    def validate_form(self):
        errors = []

        if not self.nameinput.text().strip():
            errors.append("Full name is required.")
        if not self.homeinput.text().strip():
            errors.append("Home address is required.")
        if not self.phoneinput.text().strip():
            errors.append("Phone number is required.")
        if not self.emailinput.text().strip():
            errors.append("Email address is required.")
        if not self.dlicenseinput.text().strip():
            errors.append("Driver's license number is required.")

        service_date = self.calendar_service.date()

        if service_date < QDate.currentDate():
            errors.append("Service date cannot be in the past.")

        return errors


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FillFormService(service_id=1)
    window.show()
    sys.exit(app.exec())