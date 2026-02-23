"""
ViewServiceDetails.py - View detailed service booking information
Similar to ViewRentalDetails but for service bookings
"""
import sys
import os
from pathlib import Path

from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *


class ViewServiceDetails(QWidget):
    def __init__(self, booking_id=None):
        super().__init__()
        self.booking_id = booking_id
        self.booking_data = None
        self.customer_data = None
        self.service_data = None
        self.setup_ui()

        # Load service booking data if booking_id is provided
        if self.booking_id:
            self.load_booking_data()

    def load_booking_data(self):
        """Fetch service booking, customer, and service data from database"""
        if not self.booking_id:
            print("❌ No booking ID provided")
            return

        try:
            # Import here to avoid circular imports
            from controllers.database import service_booking as booking_model
            from controllers.database import customer as customer_model
            from controllers.database import service as service_model

            # Fetch service booking details
            self.booking_data = booking_model.get_service_booking_by_id(self.booking_id)

            if not self.booking_data:
                print(f"❌ Failed to load service booking with ID: {self.booking_id}")
                QMessageBox.warning(self, "Error", f"Could not load service booking details for ID: {self.booking_id}")
                return

            # Fetch customer details
            customer_id = self.booking_data.get('CustomerID')
            self.customer_data = customer_model.get_customer_by_id(customer_id)

            # Fetch service details
            service_id = self.booking_data.get('ServiceID')
            self.service_data = service_model.get_service_by_id(service_id)

            print(f"✅ Loaded booking data: {self.booking_data}")
            print(f"✅ Loaded customer data: {self.customer_data}")
            print(f"✅ Loaded service data: {self.service_data}")

            # Populate the UI
            self.populate_booking_info()

        except Exception as e:
            print(f"❌ Error loading service booking data: {e}")
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "Error", f"Failed to load service booking details:\n{str(e)}")

    def populate_booking_info(self):
        """Populate the UI with service booking, customer, and service data"""
        if not all([self.booking_data, self.customer_data, self.service_data]):
            return

        # ===== DEBUGGING =====
        print("\n" + "=" * 70)
        print("🔍 DEBUGGING SERVICE BOOKING DATA")
        print("=" * 70)
        print(f"📦 booking_data type: {type(self.booking_data)}")
        print(f"📦 booking_data: {self.booking_data}")
        print("\n📋 ALL KEYS AND VALUES:")
        for key, value in self.booking_data.items():
            print(f"  '{key}': {value} (type: {type(value).__name__})")
        print("=" * 70 + "\n")

        # Populate customer information
        self.nameinput.setText(self.customer_data.get('FullName', 'N/A'))
        self.homeinput.setText(self.customer_data.get('Address', 'N/A'))
        self.phoneinput.setText(self.customer_data.get('PhoneNumber', 'N/A'))
        self.emailinput.setText(self.customer_data.get('Email', 'N/A'))
        self.dlicenseinput.setText(self.customer_data.get('LicenseNumber', 'N/A'))

        # ===== SERVICE DATE HANDLING =====
        service_date = None
        
        # Possible key names for ServiceDate
        for key in ['ServiceDate', 'service_date', 'serviceDate', 'Service_Date', 'SERVICEDATE']:
            if key in self.booking_data:
                service_date = self.booking_data[key]
                print(f"✅ Found ServiceDate using key: '{key}' = {service_date}")
                break

        # Set ServiceDate
        if service_date is not None and service_date != 'N/A':
            try:
                print(f"\n🔧 Processing ServiceDate: {service_date} (type: {type(service_date).__name__})")

                # If it's a datetime object, convert to QDate
                if hasattr(service_date, 'year'):  # It's a datetime/date object
                    print(f"   → Detected as datetime object: year={service_date.year}, month={service_date.month}, day={service_date.day}")
                    self.service_date.setDate(QDate(service_date.year, service_date.month, service_date.day))
                    print(f"   ✅ ServiceDate set successfully!")
                else:  # It's a string
                    print(f"   → Detected as string, trying multiple formats...")
                    date_str = str(service_date).split()[0]  # Remove time portion if present
                    success = False
                    for fmt in ["yyyy-MM-dd", "dd/MM/yyyy", "MM/dd/yyyy"]:
                        qdate = QDate.fromString(date_str, fmt)
                        if qdate.isValid():
                            self.service_date.setDate(qdate)
                            print(f"   ✅ ServiceDate set successfully using format: {fmt}")
                            success = True
                            break
                    if not success:
                        print(f"   ❌ Could not parse date string: '{date_str}'")
            except Exception as e:
                print(f"❌ ERROR setting ServiceDate: {e}")
                import traceback
                traceback.print_exc()
        else:
            print(f"⚠️ ServiceDate is None or 'N/A', skipping...")

        print("\n" + "=" * 70 + "\n")

        # Populate service information
        service_type = self.service_data.get('ServiceType', 'N/A')
        self.serviceTypeLabel.setText(service_type.upper())

        description = self.service_data.get('Description', 'N/A')
        self.descriptionText.setText(description)

        # Update cost information
        total_cost = self.booking_data.get('TotalCost', 0)
        self.costlb.setText(f"₱{float(total_cost):.2f}")

        # Update status
        status = self.booking_data.get('Status', 'N/A')
        self.status_label.setText(f"Status: {status.upper()}")

    def setup_ui(self):
        # WINDOW SETTINGS
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setFixedSize(1190, 668)
        self.setStyleSheet("background-color: white; border-radius: 30px;")

        # TOP BAR
        self.top_bar = QFrame(self)
        self.top_bar.setGeometry(0, 0, 1190, 40)
        self.top_bar.setStyleSheet("""
            background-color: #266F5F;
            border-top-left-radius: 30px;
            border-top-right-radius: 30px;
        """)

        # HEADER TEXT
        self.headertxt = QLabel("View Service Booking Details", self.top_bar)
        self.headertxt.setGeometry(10, -7, 350, 55)
        self.headertxt.setStyleSheet("""
            color: white;
            font-size: 16px;
            font-weight: bold;
            font-family: Poppins;
        """)

        # CLOSE BUTTON
        self.closebtn = QPushButton("✕", self.top_bar)
        self.closebtn.setGeometry(1150, 5, 30, 30)
        self.closebtn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: white;
                border: none;
                font-size: 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.2);
                border-radius: 5px;
            }
        """)
        self.closebtn.clicked.connect(self.close)

        # ================= MAIN CONTENT AREA =================
        self.main_frame = QFrame(self)
        self.main_frame.setGeometry(20, 60, 1150, 588)
        self.main_frame.setStyleSheet("background-color: transparent;")

        # ================= LEFT COLUMN - CUSTOMER INFO =================
        self.customer_section = QFrame(self.main_frame)
        self.customer_section.setGeometry(0, 0, 370, 588)
        self.customer_section.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border-radius: 15px;
            }
        """)

        # Customer Section Title
        self.customer_title = QLabel("CUSTOMER INFORMATION", self.customer_section)
        self.customer_title.setGeometry(20, 20, 330, 30)
        self.customer_title.setStyleSheet("""
            font-size: 14px;
            font-weight: bold;
            color: #266F5F;
            font-family: Poppins;
        """)

        # Input field style
        input_style = """
            QLineEdit {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 10px;
                font-size: 13px;
                color: #2c3e50;
                font-family: Poppins;
            }
            QLineEdit:focus {
                border: 2px solid #52AB97;
            }
        """

        # Name
        self.namelb = QLabel("Full Name:", self.customer_section)
        self.namelb.setGeometry(20, 65, 330, 20)
        self.namelb.setStyleSheet("font-size: 12px; color: #7f8c8d; font-weight: bold;")
        
        self.nameinput = QLineEdit(self.customer_section)
        self.nameinput.setGeometry(20, 90, 330, 40)
        self.nameinput.setStyleSheet(input_style)
        self.nameinput.setReadOnly(True)

        # Address
        self.homelb = QLabel("Address:", self.customer_section)
        self.homelb.setGeometry(20, 145, 330, 20)
        self.homelb.setStyleSheet("font-size: 12px; color: #7f8c8d; font-weight: bold;")
        
        self.homeinput = QLineEdit(self.customer_section)
        self.homeinput.setGeometry(20, 170, 330, 40)
        self.homeinput.setStyleSheet(input_style)
        self.homeinput.setReadOnly(True)

        # Phone
        self.phonelb = QLabel("Phone Number:", self.customer_section)
        self.phonelb.setGeometry(20, 225, 330, 20)
        self.phonelb.setStyleSheet("font-size: 12px; color: #7f8c8d; font-weight: bold;")
        
        self.phoneinput = QLineEdit(self.customer_section)
        self.phoneinput.setGeometry(20, 250, 330, 40)
        self.phoneinput.setStyleSheet(input_style)
        self.phoneinput.setReadOnly(True)

        # Email
        self.emaillb = QLabel("Email Address:", self.customer_section)
        self.emaillb.setGeometry(20, 305, 330, 20)
        self.emaillb.setStyleSheet("font-size: 12px; color: #7f8c8d; font-weight: bold;")
        
        self.emailinput = QLineEdit(self.customer_section)
        self.emailinput.setGeometry(20, 330, 330, 40)
        self.emailinput.setStyleSheet(input_style)
        self.emailinput.setReadOnly(True)

        # Driver License
        self.dlicenselb = QLabel("Driver's License:", self.customer_section)
        self.dlicenselb.setGeometry(20, 385, 330, 20)
        self.dlicenselb.setStyleSheet("font-size: 12px; color: #7f8c8d; font-weight: bold;")
        
        self.dlicenseinput = QLineEdit(self.customer_section)
        self.dlicenseinput.setGeometry(20, 410, 330, 40)
        self.dlicenseinput.setStyleSheet(input_style)
        self.dlicenseinput.setReadOnly(True)

        # ================= RIGHT COLUMN - SERVICE INFO =================
        self.service_section = QFrame(self.main_frame)
        self.service_section.setGeometry(390, 0, 760, 588)
        self.service_section.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border-radius: 15px;
            }
        """)

        # Service Section Title
        self.service_title = QLabel("SERVICE BOOKING DETAILS", self.service_section)
        self.service_title.setGeometry(20, 20, 720, 30)
        self.service_title.setStyleSheet("""
            font-size: 14px;
            font-weight: bold;
            color: #266F5F;
            font-family: Poppins;
        """)

        # Service Icon/Emoji Frame
        self.service_icon_frame = QFrame(self.service_section)
        self.service_icon_frame.setGeometry(20, 65, 720, 140)
        self.service_icon_frame.setStyleSheet("""
            QFrame {
                background-color: #266F5F;
                border-radius: 15px;
            }
        """)

        # Service Type Label (Large)
        self.serviceTypeLabel = QLabel("SERVICE TYPE", self.service_icon_frame)
        self.serviceTypeLabel.setGeometry(0, 35, 720, 50)
        self.serviceTypeLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.serviceTypeLabel.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: white;
            font-family: Poppins;
        """)

        # Service Icon
        self.service_icon_label = QLabel("🔧", self.service_icon_frame)
        self.service_icon_label.setGeometry(0, 80, 720, 50)
        self.service_icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.service_icon_label.setStyleSheet("""
            font-size: 40px;
        """)

        # Service Description Section
        self.desc_label = QLabel("Service Description:", self.service_section)
        self.desc_label.setGeometry(20, 220, 720, 20)
        self.desc_label.setStyleSheet("font-size: 12px; color: #7f8c8d; font-weight: bold;")

        self.descriptionText = QTextEdit(self.service_section)
        self.descriptionText.setGeometry(20, 245, 720, 120)
        self.descriptionText.setStyleSheet("""
            QTextEdit {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 10px;
                font-size: 13px;
                color: #2c3e50;
                font-family: Poppins;
            }
        """)
        self.descriptionText.setReadOnly(True)

        # Service Date
        self.datelb = QLabel("Service Date:", self.service_section)
        self.datelb.setGeometry(20, 380, 340, 20)
        self.datelb.setStyleSheet("font-size: 12px; color: #7f8c8d; font-weight: bold;")

        self.service_date = QDateEdit(self.service_section)
        self.service_date.setGeometry(20, 405, 340, 45)
        self.service_date.setCalendarPopup(True)
        self.service_date.setDisplayFormat("yyyy-MM-dd")
        self.service_date.setReadOnly(True)
        self.service_date.setStyleSheet("""
            QDateEdit {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
                color: #2c3e50;
                font-weight: bold;
                font-family: Poppins;
            }
        """)

        # Total Cost
        self.costframe = QFrame(self.service_section)
        self.costframe.setGeometry(390, 380, 350, 70)
        self.costframe.setStyleSheet("""
            QFrame {
                background-color: #52AB97;
                border-radius: 12px;
            }
        """)

        self.costlabel = QLabel("Total Cost", self.costframe)
        self.costlabel.setGeometry(0, 10, 350, 25)
        self.costlabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.costlabel.setStyleSheet("""
            font-size: 13px;
            font-weight: bold;
            color: white;
            font-family: Poppins;
        """)

        self.costlb = QLabel("₱0.00", self.costframe)
        self.costlb.setGeometry(0, 35, 350, 30)
        self.costlb.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.costlb.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
            color: white;
            font-family: Poppins;
        """)

        # Status Label
        self.status_label = QLabel("Status: PENDING", self.service_section)
        self.status_label.setGeometry(20, 465, 720, 35)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("""
            background-color: #74B5CD;
            color: white;
            font-size: 14px;
            font-weight: bold;
            border-radius: 10px;
            padding: 8px;
            font-family: Poppins;
        """)

        # Close Button at Bottom
        self.close_bottom_btn = QPushButton("Close", self.service_section)
        self.close_bottom_btn.setGeometry(270, 520, 220, 45)
        self.close_bottom_btn.setStyleSheet("""
            QPushButton {
                background-color: #266F5F;
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 15px;
                font-weight: bold;
                font-family: Poppins;
            }
            QPushButton:hover {
                background-color: #1a4d40;
            }
        """)
        self.close_bottom_btn.clicked.connect(self.close)


# ================= RUN APP =================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Test with a sample booking ID
    window = ViewServiceDetails(booking_id=1)
    window.show()
    
    sys.exit(app.exec())
