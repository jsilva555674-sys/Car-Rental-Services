import sys
import os

from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *

# Import the car model for database operations
try:
    from Codes.model.database import car as car_model

    get_car_details = car_model.get_car_details
except ImportError:
    try:
        from car import get_car_details
    except ImportError:
        import sys

        sys.path.append('D:/Python Codes/Codes/model/database')
        from car import get_car_details

try:
    pass
except ImportError:
    import sys

    sys.path.append('D:/Python Codes/Codes/model/database')
    import rental as rental_model

try:
    from controllers.database import customer as customer_model, rental as rental_model
except ImportError:
    import sys

    sys.path.append('D:/Python Codes/Codes/model/database')
    import customer as customer_model

# Import Payment and Receipt windows - try multiple paths
Payment = None
Receipt = None

try:
    from Codes.view.Customer.Payment import Payment
    from Codes.view.Customer.Receipt import Receipt

    print("✅ Payment and Receipt imported successfully")
except ImportError:
    try:
        # Try without Codes prefix
        sys.path.append('D:/Python Codes/Codes/view/Customer')
        from Payment import Payment
        from Receipt import Receipt

        print("✅ Payment and Receipt imported (alternative path)")
    except ImportError:
        print("⚠️ Could not import Payment or Receipt windows - they must be in the same directory")


class FillFormCar(QWidget):
    def __init__(self, car_id=None):
        super().__init__()
        self.car_id = car_id
        self.car_data = None
        self.customer_id = None  # Store customer ID after registration
        self.rental_id = None  # Store rental ID after creation
        self.payment_dialog = None
        self.setup_ui()

        # Load car data if car_id is provided
        if self.car_id:
            self.load_car_data()

    def load_car_data(self):
        """Fetch car data from database and populate fields"""
        if not self.car_id:
            print("❌ No car ID provided")
            return

        # Fetch car details from database
        self.car_data = get_car_details(self.car_id)

        if self.car_data:
            print(f"✅ Loaded car data: {self.car_data}")
            self.populate_car_info()
        else:
            print(f"❌ Failed to load car with ID: {self.car_id}")
            self._show_message("Error", f"Could not load car details for ID: {self.car_id}")

    def populate_car_info(self):
        """Populate the UI with car data from database"""
        if not self.car_data:
            return

        # Update Brand/Model label
        brand = self.car_data.get('Brand', 'N/A')
        self.brandM.setText(brand.upper())

        # Update Transmission
        transmission = self.car_data.get('Transmission', 'N/A')
        self.transed.setText(transmission)

        # Update Fuel Type
        fuel_type = self.car_data.get('FuelType', 'N/A')
        self.gased.setText(fuel_type)

        # Update Seats
        seats = self.car_data.get('Seats', 'N/A')
        self.seatsed.setText(str(seats))

        # Update Luggage
        luggage = self.car_data.get('Luggage', 'N/A')
        self.luged.setText(str(luggage))

        # Update A/C (convert 1/0 to Yes/No)
        ac = self.car_data.get('AC', 0)
        ac_text = "Yes" if ac == 1 else "No"
        self.aced.setText(ac_text)

        # Update Fuel Efficiency
        fuel_efficiency = self.car_data.get('FuelEfficiency', 'N/A')
        self.fueleff.setText(fuel_efficiency)

        # Update image if available
        image_path = self.car_data.get('Image')
        if image_path:
            self.load_car_image(image_path)

    def load_car_image(self, image_filename):
        """Load car image from file"""
        # Try multiple possible image locations
        possible_paths = [
            os.path.join('D:', 'Python Codes', 'assets', 'car', image_filename),
            os.path.join('assets', 'car', image_filename),
            os.path.join('images', 'cars', image_filename),
        ]

        image_loaded = False
        for image_path in possible_paths:
            if os.path.exists(image_path):
                pixmap = QPixmap(image_path)
                if not pixmap.isNull():
                    # Scale the image to fit the frame
                    scaled_pixmap = pixmap.scaled(
                        290, 150,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                    self.insert_image_frame.setPixmap(scaled_pixmap)
                    self.insert_image_frame.setScaledContents(False)
                    print(f"✅ Image loaded from: {image_path}")
                    image_loaded = True
                    break

        if not image_loaded:
            print(f"❌ Image not found in any location: {image_filename}")
            # Set placeholder text
            self.insert_image_frame.setText("🚗")
            self.insert_image_frame.setStyleSheet("""
                QLabel {
                    background-color: #266F5F;
                    color: white;
                    font-size: 60px;
                    border-radius: 10px;
                }
            """)

    def save_customer_and_rental(self):
        """Save customer data and create rental in database"""
        print("\n🔄 Starting save_customer_and_rental...")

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

            # ============================================================
            # FIXED: Check if customer already exists by license number
            # ============================================================
            existing_customer = customer_model.customer_exists(license_number=license)

            # Handle both return types: bool or dict
            if isinstance(existing_customer, bool):
                # If it returns a boolean
                if existing_customer:
                    self._show_message("Customer Found", "This license is already registered. Please use a different license number or contact support.")
                    return False
                else:
                    # Customer doesn't exist, will register below
                    self.customer_id = None
            elif isinstance(existing_customer, dict):
                # If it returns a dictionary (expected format)
                if existing_customer.get("exists", False):
                    customer_info = existing_customer.get("customer", {})
                    self.customer_id = customer_info.get('CustomerID')
                    print(f"✅ Using existing customer ID: {self.customer_id}")
                else:
                    # Customer doesn't exist, will register below
                    self.customer_id = None
            else:
                print(f"⚠️ Unexpected return type from customer_exists: {type(existing_customer)}")
                self.customer_id = None

            # ============================================================
            # Register new customer if needed
            # ============================================================
            if not self.customer_id:
                print("📝 Registering new customer...")

                # Check if email already exists
                existing_email = customer_model.customer_exists(email=email)

                # Handle both return types for email check
                email_exists = False
                if isinstance(existing_email, bool):
                    email_exists = existing_email
                elif isinstance(existing_email, dict):
                    email_exists = existing_email.get("exists", False)
                    if email_exists:
                        customer_info = existing_email.get("customer", {})
                        customer_name = customer_info.get('FullName', 'Unknown')
                        self._show_message("Email Already Exists", f"This email is already registered to: {customer_name}")
                        return False

                if email_exists and isinstance(existing_email, bool):
                    self._show_message("Email Already Exists", "This email is already registered.")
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

            # ============================================================
            # Create rental record
            # ============================================================
            print("📝 Creating rental record...")
            pickup_date = self.calendar_pickup.date()
            dropoff_date = self.calendar_dropoff.date()

            # Calculate total price
            days = pickup_date.daysTo(dropoff_date)
            price_per_day = self.car_data.get('PricePerDay', 0)
            # Convert Decimal to float
            price_per_day = float(price_per_day)
            total_price = days * price_per_day

            print(f"   Days: {days}")
            print(f"   Price/Day: ₱{price_per_day:.2f}")
            print(f"   Total: ₱{total_price:.2f}")

            # Create rental
            self.rental_id = rental_model.create_rental(
                customer_id=self.customer_id,
                car_id=self.car_id,
                date_rented=pickup_date.toString("yyyy-MM-dd"),
                due_date=dropoff_date.toString("yyyy-MM-dd"),
                total_price=total_price
            )

            if not self.rental_id:
                self._show_message("Rental Creation Failed", "Failed to create rental record. Please try again.")
                return False

            print(f"✅ Rental created with ID: {self.rental_id}")
            print(f"   Customer ID: {self.customer_id}")
            print(f"   Car ID: {self.car_id}")
            print(f"   Dates: {pickup_date.toString('yyyy-MM-dd')} to {dropoff_date.toString('yyyy-MM-dd')}")
            print(f"   Days: {days}")
            print(f"   Total Price: ₱{total_price:.2f}")

            # Store rental info for later
            self.rental_info = {
                'customer_id': self.customer_id,
                'car_id': self.car_id,
                'rental_id': self.rental_id,
                'car_brand': self.car_data.get('Brand', 'N/A'),
                'price_per_day': price_per_day,
                'days': days,
                'total_price': total_price
            }

            return True

        except Exception as e:
            print(f"❌ Error saving customer/rental data: {e}")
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

    def open_payment(self):
        print("➡️ Proceed to payment")

        # Save customer and rental first
        success = self.save_customer_and_rental()
        if not success:
            return

        # Open payment dialog
        self.payment_dialog = Payment(self)
        self.payment_dialog.payment_confirmed.connect(self.handle_payment_confirmed)
        self.payment_dialog.exec()

    def handle_payment_confirmed(self, payment_data):
        print("✅ Payment confirmed:", payment_data)

        receipt_data = {
            **self.rental_info,
            **payment_data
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

        pickup = self.calendar_pickup.date()
        dropoff = self.calendar_dropoff.date()

        if dropoff <= pickup:
            errors.append("Drop-off date must be after pick-up date.")

        return errors




if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FillFormCar(car_id=1)
    window.show()
    sys.exit(app.exec())