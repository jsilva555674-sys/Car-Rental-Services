"""
Admin View (Complete Working Version with MVC Report System + Enhanced Dashboard)
COPY THIS ENTIRE FILE AND REPLACE YOUR AdminGui.py
"""
import sys
import os
import mysql.connector
from PyQt6.QtWidgets import (
    QApplication, QWidget, QFrame, QLabel, QPushButton,
    QTableWidget, QHeaderView, QScrollArea, QVBoxLayout, QTableWidgetItem
)
from PyQt6.QtCore import Qt, QSize, pyqtSignal
from PyQt6.QtGui import QPixmap, QIcon, QColor

# Import the MVC Report System
from Codes.model.ReportModel import ReportModel
from Codes.view.Admin.ReportView import ReportView
from controllers.ReportController import ReportController

# Staff functionality imports
from controllers.database.car import get_all_cars, get_maint_cars, set_car_to_maintenance, set_car_to_available, delete_car
from controllers.database.rental import get_rentconf_cars, get_renting_cars, accept_rental, reject_rental, complete_rental
from controllers.database.service_booking import (
    get_pending_service_bookings, get_confirmed_service_bookings,
    accept_service_booking, reject_service_booking, complete_service_booking
)
from controllers.database.service import get_all_services, delete_service

# Fix asset paths for Admin subfolder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.join(BASE_DIR, "../../..")
ASSETS_PATH = os.path.join(PROJECT_ROOT, "assets")
ICONS_PATH = os.path.join(ASSETS_PATH, "icon")


def make_colored_icon(filename, color, size=None):
    """Create a colored icon from a file"""
    try:
        full_path = os.path.join(ICONS_PATH, filename)
        orig = QPixmap(full_path)
        mask = orig.createMaskFromColor(QColor(0, 0, 0, 0), mode=Qt.MaskMode.MaskInColor)
        colored = QPixmap(orig.size())
        colored.fill(color)
        colored.setMask(mask)
        return QIcon(colored)
    except:
        return QIcon()

class AdminGui(QWidget):
    """Main Admin GUI with integrated MVC report system"""
    account_created = pyqtSignal()

    def setup_ui(self):
        """Setup the user interface"""
        # ================= WINDOW =================
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )
        self.setFixedSize(1250, 790)
        self.setStyleSheet("background-color: white; border-radius: 30px;")

        # ================= LEFT BAR =================
        self.left_bar = QFrame(self)
        self.left_bar.setGeometry(5, 5, 320, 780)
        self.left_bar.setStyleSheet("background-color: #52AB97; border-radius: 10px;")

        # LOGO
        self.logo = QLabel(self.left_bar)
        self.logo.setGeometry(30, 20, 250, 165)
        logo_path = os.path.join(ASSETS_PATH, "misc", "LOGO_BLACK.png")
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            self.logo.setPixmap(pixmap)
            self.logo.setScaledContents(True)

        # ================= SIDEBAR BUTTONS =================
        self.button_style = """
            QPushButton {
                background-color: #71CFBA;
                border: none;
                font-size: 19px;
                font-family: Poppins;
                border-radius: 10px;
                color: white;
            }
            QPushButton:hover {
                background-color: #74B5CD;
            }
        """

        self.active_button_style = """
            QPushButton {
                background-color: #5490A7;
                border: none;
                font-size: 19px;
                font-family: Poppins;
                border-radius: 10px;
                color: white;
            }
        """

        self.dashbtn = QPushButton("Dashboard", self.left_bar)
        self.dashbtn.setGeometry(10, 200, 300, 45)
        self.dashbtn.setStyleSheet(self.button_style)
        self.dashbtn.clicked.connect(lambda: self.navigate_section("dashboard"))

        self.rentcon = QPushButton("Manage Account", self.left_bar)
        self.rentcon.setGeometry(10, 260, 300, 45)
        self.rentcon.setStyleSheet(self.button_style)
        self.rentcon.clicked.connect(lambda: self.navigate_section("manacc"))

        self.maint = QPushButton("Report", self.left_bar)
        self.maint.setGeometry(10, 320, 300, 45)
        self.maint.setStyleSheet(self.button_style)
        self.maint.clicked.connect(lambda: self.navigate_section("report"))

        # ================= DIVIDER LINE =================
        self.divider = QFrame(self.left_bar)
        self.divider.setGeometry(10, 385, 300, 2)
        self.divider.setStyleSheet("background-color: rgba(255, 255, 255, 0.4); border-radius: 1px;")

        # ================= STAFF SECTION BUTTONS =================
        self.rentcon_btn = QPushButton("Rental Confirmation", self.left_bar)
        self.rentcon_btn.setGeometry(10, 418, 300, 42)
        self.rentcon_btn.setStyleSheet(self.button_style)
        self.rentcon_btn.clicked.connect(lambda: self.navigate_section("rental"))

        self.manage_car_btn = QPushButton("Manage Car", self.left_bar)
        self.manage_car_btn.setGeometry(10, 466, 300, 42)
        self.manage_car_btn.setStyleSheet(self.button_style)
        self.manage_car_btn.clicked.connect(lambda: self.navigate_section("manage_car"))

        self.servcon_btn = QPushButton("Service Confirmation", self.left_bar)
        self.servcon_btn.setGeometry(10, 514, 300, 42)
        self.servcon_btn.setStyleSheet(self.button_style)
        self.servcon_btn.clicked.connect(lambda: self.navigate_section("service"))

        self.manage_serv_btn = QPushButton("Manage Services", self.left_bar)
        self.manage_serv_btn.setGeometry(10, 562, 300, 42)
        self.manage_serv_btn.setStyleSheet(self.button_style)
        self.manage_serv_btn.clicked.connect(lambda: self.navigate_section("manage_services"))

        self.register_car_btn = QPushButton("Register Car", self.left_bar)
        self.register_car_btn.setGeometry(10, 622, 300, 42)
        self.register_car_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97;
                border: 2px solid #71CFBA;
                font-family: Poppins;
                font-size: 17px;
                border-radius: 10px;
                color: white;
            }
            QPushButton:hover { background-color: #74B5CD; }
        """)
        self.register_car_btn.clicked.connect(self.open_register_car)

        self.add_service_btn = QPushButton("Add Service", self.left_bar)
        self.add_service_btn.setGeometry(10, 670, 300, 42)
        self.add_service_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97;
                border: 2px solid #71CFBA;
                font-family: Poppins;
                font-size: 17px;
                border-radius: 10px;
                color: white;
            }
            QPushButton:hover { background-color: #74B5CD; }
        """)
        self.add_service_btn.clicked.connect(self.open_register_service)

        # ================= SCROLL AREA =================
        self.scroll = QScrollArea(self)
        self.scroll.setGeometry(330, 35, 915, 740)
        self.scroll.setWidgetResizable(True)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")


        self.scroll.wheelEvent = lambda event: None

        self.content = QWidget()
        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setSpacing(30)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.scroll.setWidget(self.content)

        # ================= SECTIONS =================
        self.section_dashboard = self._create_section("DASHBOARD", "#a4dfd6", 733)
        self.section_manacc = self._create_section("MANAGE ACCOUNT", "#a4dfd6", 733)
        self.section_report = self._create_section("REPORT", "#a4dfd6", 2000)

        # Staff sections (mirrored from StaffGui)
        self.section_rental        = self._create_section("RENTAL CONFIRMATION",  "#bde7e3", 730)
        self.section_manage_car    = self._create_section("MANAGE CAR",            "#a4dfd6", 730)
        self.section_service       = self._create_section("SERVICE CONFIRMATION",  "#bde7e3", 730)
        self.section_manage_services = self._create_section("MANAGE SERVICES",     "#a4dfd6", 730)

        self.content_layout.addWidget(self.section_dashboard)
        self.content_layout.addWidget(self.section_manacc)
        self.content_layout.addWidget(self.section_report)
        self.content_layout.addWidget(self.section_rental)
        self.content_layout.addWidget(self.section_manage_car)
        self.content_layout.addWidget(self.section_service)
        self.content_layout.addWidget(self.section_manage_services)

        # ================= ADMIN TABLE LABEL =================
        self.admin_table_label = QLabel("Admin Accounts", self.section_manacc)
        self.admin_table_label.setGeometry(20, 55, 300, 30)
        self.admin_table_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        # ================= ADMIN TABLE =================
        self.admintable = QTableWidget(self.section_manacc)
        self.admintable.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.admintable.setGeometry(20, 90, 860, 240)
        self._setup_table(self.admintable, ["Admin ID", "Admin Username", "Role"])

        # ================= STAFF TABLE LABEL =================
        self.staff_table_label = QLabel("Staff Accounts", self.section_manacc)
        self.staff_table_label.setGeometry(20, 370, 300, 30)
        self.staff_table_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        # ================= STAFF TABLE =================
        self.stafftable = QTableWidget(self.section_manacc)
        self.stafftable.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.stafftable.setGeometry(20, 405, 860, 240)
        self._setup_table(self.stafftable, ["Staff ID", "Staff Username", "Role"])

        # ================= TOP BAR LOGOUT BUTTON =================
        self.logout_btn = QPushButton("Logout", self)
        self.logout_btn.setGeometry(1150, 2, 85, 30)
        self.logout_btn.setStyleSheet("""
                                    QPushButton {
                                        background-color: #e74c3c;
                                        color: white;
                                        border: none;
                                        border-radius: 8px;
                                        font-size: 13px;
                                        font-weight: bold;
                                        font-family: Poppins;
                                    }
                                    QPushButton:hover {
                                        background-color: #c0392b;
                                    }
                                    QPushButton:pressed {
                                        background-color: #a93226;
                                    }
                                """)
        self.logout_btn.raise_()
        # ================= ACTION BUTTONS =================
        button_style = """
            QPushButton {
                background-color: #52AB97;
                color: white;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                padding: 5px;
                color: white;
            }
            QPushButton:hover {
                background-color: #74B5CD;
            }
        """
        self.buttonicon = """
                            QPushButton {
                                background-color: transparent;
                                border: none;
                            }
                            QPushButton:hover {
                                background-color: rgba(116, 181, 205, 0.3);
                                border-radius: 5px;
                            }
                        """

        editicon = make_colored_icon("user-pen.png", QColor("#28596c"), size=(32, 32))
        delicon = make_colored_icon("delete-user.png", QColor("#28596c"), size=(32, 32))
        addicn = make_colored_icon("user-add.png", QColor("#28596c"), size=(32, 32))

        # Admin section buttons
        self.addacc = QPushButton(self.section_manacc)
        self.addacc.setIcon(addicn)
        self.addacc.setIconSize(QSize(25, 25))
        self.addacc.setGeometry(790, 55, 35, 35)
        self.addacc.setStyleSheet(self.buttonicon)

        self.editaacc = QPushButton(self.section_manacc)
        self.editaacc.setIcon(editicon)
        self.editaacc.setIconSize(QSize(25, 25))
        self.editaacc.setGeometry(850, 55, 35, 35)
        self.editaacc.setStyleSheet(self.buttonicon)

        self.remaacc = QPushButton(self.section_manacc)
        self.remaacc.setIcon(delicon)
        self.remaacc.setIconSize(QSize(25, 25))
        self.remaacc.setGeometry(820, 55, 35, 35)
        self.remaacc.setStyleSheet(self.buttonicon.replace("#52AB97", "#e74c3c").replace("#74B5CD", "#c0392b"))

        # Staff section buttons
        self.addstaff = QPushButton(self.section_manacc)
        self.addstaff.setIcon(addicn)
        self.addstaff.setIconSize(QSize(25, 25))
        self.addstaff.setGeometry(790, 370, 35, 35)
        self.addstaff.setStyleSheet(self.buttonicon)

        self.editacc = QPushButton(self.section_manacc)
        self.editacc.setIcon(editicon)
        self.editacc.setIconSize(QSize(25, 25))
        self.editacc.setGeometry(850, 370, 35, 35)
        self.editacc.setStyleSheet(self.buttonicon)

        self.remacc = QPushButton(self.section_manacc)
        self.remacc.setIcon(delicon)
        self.remacc.setIconSize(QSize(25, 25))
        self.remacc.setGeometry(820, 370, 35, 35)
        self.remacc.setStyleSheet(self.buttonicon.replace("#52AB97", "#e74c3c").replace("#74B5CD", "#c0392b"))
        self.set_active_button("dashboard")

    # ================= ✅ NEW DASHBOARD SETUP =================
    def setup_dashboard(self):
        """Setup the enhanced dashboard section"""

        # ================= DASHBOARD COUNT BOXES (4 boxes in 2x2 grid) =================
        box_width = 420
        box_height = 120
        spacing = 20

        # Row 1
        self.total_rentals_box = QFrame(self.section_dashboard)
        self.total_rentals_box.setGeometry(20, 60, box_width, box_height)
        self.total_rentals_box.setStyleSheet("QFrame{ background-color: #52ab97; border-radius: 10px; }")

        self.total_revenue_box = QFrame(self.section_dashboard)
        self.total_revenue_box.setGeometry(20 + box_width + spacing, 60, box_width, box_height)
        self.total_revenue_box.setStyleSheet("QFrame{ background-color: #71CFBA; border-radius: 10px; }")

        # Row 2
        self.total_users_box = QFrame(self.section_dashboard)
        self.total_users_box.setGeometry(20, 60 + box_height + spacing, box_width, box_height)
        self.total_users_box.setStyleSheet("QFrame{ background-color: #74B5CD; border-radius: 10px; }")

        self.total_cars_box = QFrame(self.section_dashboard)
        self.total_cars_box.setGeometry(20 + box_width + spacing, 60 + box_height + spacing, box_width, box_height)
        self.total_cars_box.setStyleSheet("QFrame{ background-color: #5490A7; border-radius: 10px; }")

        # ================= COUNT LABELS WITH ICONS =================
        self.rentals_count_label = self.setup_dashboard_count_box(
            self.total_rentals_box,
            "TOTAL RENTALS",
            "0",
            subtitle="Active & Completed"
        )

        self.revenue_count_label = self.setup_dashboard_count_box(
            self.total_revenue_box,
            "TOTAL REVENUE",
            "₱0.00",
            subtitle="All Time"
        )

        self.users_count_label = self.setup_dashboard_count_box(
            self.total_users_box,
            "TOTAL USERS",
            "0",
            subtitle="Admins + Staff + Customers"
        )

        self.cars_count_label = self.setup_dashboard_count_box(
            self.total_cars_box,
            "TOTAL CARS",
            "0",
            subtitle="All Vehicles"
        )

        # ================= RECENT ACTIVITY SECTION =================
        recent_activity_y = 60 + (box_height + spacing) * 2 + 20

        # Recent Activity Label
        self.recent_label = QLabel("RECENT ACTIVITY", self.section_dashboard)
        self.recent_label.setGeometry(20, recent_activity_y, 300, 30)
        self.recent_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #2c3e50;")

        # Recent Activity Table (shows last 5 rentals/activities)
        self.recent_activity_table = QTableWidget(self.section_dashboard)
        self.recent_activity_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.recent_activity_table.setGeometry(20, recent_activity_y + 40, 860, 250)
        self._setup_table(self.recent_activity_table, ["Date", "Activity Type", "Customer", "Details", "Status"])

    def setup_dashboard_count_box(self, box, title_text, count_text="0", subtitle=""):
        """Create a styled count box with title, count, and subtitle"""
        layout = QVBoxLayout(box)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(10)

        # Title
        title = QLabel(title_text)
        title.setStyleSheet("""
            color: white; 
            font-size: 16px; 
            font-family: Poppins;
            font-weight: bold;
        """)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Count (big number)
        count = QLabel(count_text)
        count.setStyleSheet("""
            color: white; 
            font-size: 32px; 
            font-family: Poppins;
            font-weight: bold;
        """)
        count.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Subtitle
        if subtitle:
            sub = QLabel(subtitle)
            sub.setStyleSheet("""
                color: rgba(255, 255, 255, 0.8); 
                font-size: 12px;
                font-family: Poppins;
            """)
            sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(title)
            layout.addWidget(count)
            layout.addWidget(sub)
        else:
            layout.addWidget(title)
            layout.addWidget(count)

        return count

    def load_dashboard_data(self):
        """Load dashboard statistics from database"""
        if not self.db:
            print("❌ No database connection available")
            return

        try:
            cursor = self.db.cursor()

            # 1. Total Rentals
            cursor.execute("SELECT COUNT(*) FROM rental")
            total_rentals = cursor.fetchone()[0]
            self.rentals_count_label.setText(str(total_rentals))

            # 2. Total Revenue
            cursor.execute("SELECT SUM(TotalPrice) FROM rental WHERE Status = 'completed'")
            result = cursor.fetchone()[0]
            total_revenue = result if result else 0
            self.revenue_count_label.setText(f"₱{total_revenue:,.2f}")

            # 3. Total Users (Admins + Staff + Customers)
            cursor.execute("""
                SELECT 
                    (SELECT COUNT(*) FROM accounts WHERE Role = 'Admin') +
                    (SELECT COUNT(*) FROM accounts WHERE Role = 'Staff') +
                    (SELECT COUNT(*) FROM customer)
                AS total_users
            """)
            total_users = cursor.fetchone()[0]
            self.users_count_label.setText(str(total_users))

            # 4. Total Cars
            cursor.execute("SELECT COUNT(*) FROM cartable")
            total_cars = cursor.fetchone()[0]
            self.cars_count_label.setText(str(total_cars))

            # 5. Recent Activity (last 10 activities)
            cursor.execute("""
                SELECT 
                    DATE_FORMAT(r.DateRented, '%%Y-%%m-%%d') as activity_date,
                    'Rental' as activity_type,
                    c.FullName as customer,
                    CONCAT(ct.Brand, ' (', ct.Transmission, ')') as details,
                    r.Status
                FROM rental r
                JOIN customer c ON r.CustomerID = c.CustomerID
                JOIN cartable ct ON r.CarID = ct.CarID
                ORDER BY r.DateRented DESC
                LIMIT 10
            """)
            recent_activities = cursor.fetchall()
            self.populate_recent_activity_table(recent_activities)

            cursor.close()
            print("✅ Dashboard data loaded successfully")

        except Exception as e:
            print(f"❌ Error loading dashboard data: {e}")
            import traceback
            traceback.print_exc()

    def populate_recent_activity_table(self, data):
        """Populate the recent activity table"""
        self.recent_activity_table.setRowCount(0)
        for row_number, row_data in enumerate(data):
            self.recent_activity_table.insertRow(row_number)
            for column_number, value in enumerate(row_data):
                item = QTableWidgetItem(str(value))

                # Color code status column
                if column_number == 4:  # Status column
                    if value == 'completed':
                        item.setForeground(QColor('#27ae60'))  # Green
                    elif value == 'renting':
                        item.setForeground(QColor('#3498db'))  # Blue
                    elif value == 'pending':
                        item.setForeground(QColor('#f39c12'))  # Orange
                    elif value == 'rejected':
                        item.setForeground(QColor('#e74c3c'))  # Red

                if column_number == 0:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.recent_activity_table.setItem(row_number, column_number, item)

    # ================= END OF NEW DASHBOARD SETUP =================

    def _create_section(self, text, color, height):
        """Create a section frame"""
        frame = QFrame()
        frame.setFixedHeight(height)
        frame.setStyleSheet(f"background-color:{color}; border-radius:15px;color:#2c3e50")

        label = QLabel(text, frame)
        label.move(20, 20)
        label.setStyleSheet("font-size:22px;font-weight:bold;")

        return frame

    def _setup_table(self, table, headers):
        """Setup a table widget with common styling"""
        table.setShowGrid(True)
        table.setShowGrid(True)  # Changed to True to match report style
        table.verticalHeader().setVisible(False)
        table.setAlternatingRowColors(True)
        table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        table.setRowCount(0)
        table.setColumnCount(len(headers))
        table.setHorizontalHeaderLabels(headers)
        table.horizontalHeader().setStretchLastSection(True)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        # Set scrollbar policies
        table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        # Updated styling to match report tables
        table.setStyleSheet("""
            QTableWidget {
                background:#ffffff; 
                alternate-background-color:#f5f5f5;
                border:2px solid #52AB97;
                border-radius:10px;
                gridline-color:#e0e0e0;
            }
            QHeaderView::section {
                background:#52AB97;
                color:white;
                font-weight:bold;
                padding:10px;
                border:1px solid #449987;
                font-size:14px;
            }
            QTableWidget::item {
                border:none;
                padding:8px;
                color:#2c3e50;
                font-size:13px;
            }
            QTableWidget::item:selected {
                background:#52AB97;
                color:white;
                border:none;
            }
            QScrollBar:vertical {
                border: none;
                background: #f0f0f0;
                width: 10px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #52AB97;
                border-radius: 5px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background: #449987;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: none;
            }
        """)


    def load_initial_data(self):
        """Load initial data for tables"""
        # Sample data for demonstration
        sample_admins = [
            (1, "admin", "Admin"),
            (2, "admin2", "Admin"),
        ]
        self.populate_admin_table(sample_admins)

        sample_staff = [
            (1, "staff1", "Staff"),
            (2, "staff2", "Staff"),
        ]
        self.populate_staff_table(sample_staff)

    # ============ VIEW INTERFACE METHODS ============
    def populate_admin_table(self, data):
        """Populate admin table with data"""
        self.admintable.setRowCount(0)
        for row_number, row_data in enumerate(data):
            self.admintable.insertRow(row_number)
            if isinstance(row_data, dict):
                values = [
                    row_data.get('AccountID', ''),
                    row_data.get('Username', ''),
                    row_data.get('Role', ''),
                ]
            else:
                values = list(row_data)
            for column_number, value in enumerate(values):
                item = QTableWidgetItem(str(value))
                if column_number == 0:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.admintable.setItem(row_number, column_number, item)

    def populate_staff_table(self, data):
        """Populate staff table with data"""
        self.stafftable.setRowCount(0)
        for row_number, row_data in enumerate(data):
            self.stafftable.insertRow(row_number)
            if isinstance(row_data, dict):
                values = [
                    row_data.get('AccountID', ''),
                    row_data.get('Username', ''),
                    row_data.get('Role', ''),
                ]
            else:
                values = list(row_data)
            for column_number, value in enumerate(values):
                item = QTableWidgetItem(str(value))
                if column_number == 0:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.stafftable.setItem(row_number, column_number, item)

    def navigate_section(self, section):
        """Navigate to a specific section"""
        if section == "dashboard":
            section_y = self.section_dashboard.y()
            self.scroll.verticalScrollBar().setValue(section_y)
            self.set_active_button("dashboard")
            self.load_dashboard_data()

        elif section == "manacc":
            section_y = self.section_manacc.y()
            self.scroll.verticalScrollBar().setValue(section_y)
            self.set_active_button("manacc")

        elif section == "report":
            section_y = self.section_report.y()
            self.scroll.verticalScrollBar().setValue(section_y)
            self.set_active_button("report")
            if self.report_controller:
                try:
                    self.report_controller.load_report(self.report_controller.current_report_type)
                except Exception as e:
                    print(f"Error loading report data: {e}")
                    import traceback
                    traceback.print_exc()

        elif section == "rental":
            self.scroll.verticalScrollBar().setValue(self.section_rental.y())
            self.set_active_button("rental")
            self._load_rental_data()

        elif section == "manage_car":
            self.scroll.verticalScrollBar().setValue(self.section_manage_car.y())
            self.set_active_button("manage_car")
            self._load_manage_car_data()

        elif section == "service":
            self.scroll.verticalScrollBar().setValue(self.section_service.y())
            self.set_active_button("service")
            self._load_service_data()

        elif section == "manage_services":
            self.scroll.verticalScrollBar().setValue(self.section_manage_services.y())
            self.set_active_button("manage_services")
            self._load_manage_services_data()

        elif section == "manacc":
            # Center the manage account section
            section_y = self.section_manacc.y()
            section_height = self.section_manacc.height()
            viewport_height = self.scroll.viewport().height()

            center_pos = section_y - (viewport_height - section_height) // 2

            # DEBUG: Print values
            print(
                f"ManAcc - section_y: {section_y}, section_height: {section_height}, viewport_height: {viewport_height}, center_pos: {center_pos}")

            self.scroll.verticalScrollBar().setValue(max(0, center_pos))

            # DEBUG: Check actual scroll value after setting
            print(f"ManAcc - Actual scroll value: {self.scroll.verticalScrollBar().value()}")

            self.set_active_button("manacc")

        elif section == "report":
            # Center the report section
            section_y = self.section_report.y()
            section_height = self.section_report.height()
            viewport_height = self.scroll.viewport().height()

            center_pos = section_y - (viewport_height - section_height) // 2

            # DEBUG: Print values
            print(
                f"Report - section_y: {section_y}, section_height: {section_height}, viewport_height: {viewport_height}, center_pos: {center_pos}")

            self.scroll.verticalScrollBar().setValue(max(0, center_pos))

            # DEBUG: Check actual scroll value after setting
            print(f"Report - Actual scroll value: {self.scroll.verticalScrollBar().value()}")

            self.set_active_button("report")
            if self.report_controller:
                try:
                    self.report_controller.load_report(self.report_controller.current_report_type)
                except Exception as e:
                    print(f"Error loading report data: {e}")
                    import traceback
                    traceback.print_exc()

    def __init__(self, db_connection=None, current_user=None):
        super().__init__()

        # Store current user information
        self.current_user = current_user if current_user else "Admin"

        # ✅ CRITICAL: Ensure database connection exists
        if db_connection:
            self.db = db_connection
            self.should_close_db = False
            print("✅ AdminGui: Using provided database connection")
        else:
            # Create new database connection
            try:
                self.db = self._create_db_connection()
                self.should_close_db = True
                print("✅ AdminGui: Created new database connection")
            except Exception as e:
                print(f"❌ AdminGui: Failed to create database connection: {e}")
                self.db = None
                self.should_close_db = False

        self.report_controller = None
        # Pagination state for each table
        self._page_size = 10
        self._pag = {
            'cr':   {'data': [], 'page': 0},  # confirmrent
            're':   {'data': [], 'page': 0},  # renteds
            'tbl':  {'data': [], 'page': 0},  # all cars
            'maint':{'data': [], 'page': 0},  # maint cars
            'sp':   {'data': [], 'page': 0},  # svc pending
            'sc':   {'data': [], 'page': 0},  # svc confirmed
            'sv':   {'data': [], 'page': 0},  # services
        }
        self.setup_ui()
        self.load_initial_data()

        # Initialize the MVC Report System
        self.initialize_report_system()

        # Build staff section widgets
        self._setup_staff_sections()

        # ✅ Setup and load dashboard
        self.setup_dashboard()
        self.load_dashboard_data()

    def _create_db_connection(self):
        """Create a new MySQL database connection"""
        try:
            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",  # Change this to your MySQL password
                database="silvacrs"  # Change this to your database name
            )
            print("✅ Database connection established successfully")
            return connection
        except mysql.connector.Error as e:
            print(f"❌ Error connecting to database: {e}")
            raise

    def closeEvent(self, event):
        """Handle window close event"""
        # Close database connection if we created it
        if self.should_close_db and self.db:
            try:
                self.db.close()
                print("✅ Database connection closed")
            except:
                pass
        event.accept()

    def initialize_report_system(self):
        """Initialize the MVC Report System with database connection"""
        try:
            # ✅ Pass the database connection AND current user to ReportController
            report_model = ReportModel(self.db)
            report_view = ReportView(self.section_report)
            self.report_controller = ReportController(
                report_model,
                report_view,
                self,
                current_user=self.current_user  # Pass the logged-in username
            )
            print("✅ Report system initialized successfully!")
        except Exception as e:
            print(f"❌ Error initializing report system: {e}")
            import traceback
            traceback.print_exc()

    def set_active_button(self, button_name):
        """Set which navigation button is active"""
        # Reset all buttons
        for btn in [self.dashbtn, self.rentcon, self.maint,
                    self.rentcon_btn, self.manage_car_btn, self.servcon_btn,
                    self.manage_serv_btn]:
            btn.setStyleSheet(self.button_style)

        outline_style = """
            QPushButton {
                background-color: #52AB97;
                border: 2px solid #71CFBA;
                font-family: Poppins;
                font-size: 17px;
                border-radius: 10px;
                color: white;
            }
            QPushButton:hover { background-color: #74B5CD; }
        """
        for btn in [self.register_car_btn, self.add_service_btn]:
            btn.setStyleSheet(outline_style)

        if button_name == "dashboard":
            self.dashbtn.setStyleSheet(self.active_button_style)
        elif button_name == "manacc":
            self.rentcon.setStyleSheet(self.active_button_style)
        elif button_name == "report":
            self.maint.setStyleSheet(self.active_button_style)
        elif button_name == "rental":
            self.rentcon_btn.setStyleSheet(self.active_button_style)
        elif button_name == "manage_car":
            self.manage_car_btn.setStyleSheet(self.active_button_style)
        elif button_name == "service":
            self.servcon_btn.setStyleSheet(self.active_button_style)
        elif button_name == "manage_services":
            self.manage_serv_btn.setStyleSheet(self.active_button_style)


    # ================= STAFF DATA LOADERS =================

    def _load_rental_data(self):
        self.refresh_rental_tables()

    def _load_manage_car_data(self):
        self.refresh_car_tables()

    def _load_service_data(self):
        self.refresh_service_tables()

    def _load_manage_services_data(self):
        self.refresh_services_table()

    # ── Pagination engine ──
    def _render_page(self, key):
        """Render one page of data for the given table key"""
        cfg = {
            'cr':    (self.admin_confirmrent,   self.cr_page_lbl,    self.cr_prev_btn,    self.cr_next_btn),
            're':    (self.admin_renteds,        self.re_page_lbl,    self.re_prev_btn,    self.re_next_btn),
            'tbl':   (self.admin_all_cars_table, self.tbl_page_lbl,   self.tbl_prev_btn,   self.tbl_next_btn),
            'maint': (self.admin_maint_table,    self.maint_page_lbl, self.maint_prev_btn, self.maint_next_btn),
            'sp':    (self.admin_svc_pending,    self.sp_page_lbl,    self.sp_prev_btn,    self.sp_next_btn),
            'sc':    (self.admin_svc_confirmed,  self.sc_page_lbl,    self.sc_prev_btn,    self.sc_next_btn),
            'sv':    (self.admin_services_table, self.sv_page_lbl,    self.sv_prev_btn,    self.sv_next_btn),
        }
        table, lbl, prev_btn, next_btn = cfg[key]
        data  = self._pag[key]['data']
        page  = self._pag[key]['page']
        ps    = self._page_size
        start = page * ps
        end   = min(start + ps, len(data))
        total = (len(data) + ps - 1) // ps or 1

        table.setRowCount(0)
        for row_num, row in enumerate(data[start:end]):
            table.insertRow(row_num)
            for col, val in enumerate(row):
                table.setItem(row_num, col, QTableWidgetItem(str(val)))

        lbl.setText(f"Page {page + 1} / {total}")
        prev_btn.setEnabled(page > 0)
        next_btn.setEnabled(end < len(data))

    def _admin_change_page(self, key, delta):
        """Handle prev/next click for any paginated table"""
        p = self._pag[key]
        new_page = p['page'] + delta
        max_page = max(0, (len(p['data']) - 1) // self._page_size)
        p['page'] = max(0, min(new_page, max_page))
        self._render_page(key)

    def _populate_table(self, table, data, row_fn):
        """Generic table populator"""
        table.setRowCount(0)
        for row_data in data:
            row_number = table.rowCount()
            table.insertRow(row_number)
            values = row_fn(row_data)
            for col, val in enumerate(values):
                table.setItem(row_number, col, QTableWidgetItem(str(val)))

    # ================= STAFF SECTION SETUP =================

    def _setup_staff_sections(self):
        """Build the UI widgets inside the staff sections"""
        icon_style = """
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(116, 181, 205, 0.3);
                border-radius: 5px;
            }
        """
        btn_style = """
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 13px; font-family: Poppins;
                font-weight: bold; padding: 5px;
            }
            QPushButton:hover { background-color: #74B5CD; }
        """
        checkbox = make_colored_icon("checkbox.png", QColor("#28596c"))
        squarex  = make_colored_icon("square-x.png",  QColor("#8B0000"))

        # ── RENTAL CONFIRMATION SECTION ──
        QLabel("Pending Rental Confirmations", self.section_rental).setGeometry(20, 55, 450, 30)
        self.section_rental.findChildren(QLabel)[1].setStyleSheet(
            "font-size:16px;font-weight:bold;color:#2c3e50;font-family:Poppins;")

        self.admin_confirmrent = QTableWidget(self.section_rental)
        self.admin_confirmrent.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.admin_confirmrent.setGeometry(20, 90, 860, 235)
        self._setup_table(self.admin_confirmrent, ["Rental ID", "Car Brand", "Customer", "Status"])

        self.admin_acc_btn = QPushButton(self.section_rental)
        self.admin_acc_btn.setIcon(checkbox); self.admin_acc_btn.setIconSize(QSize(25,25))
        self.admin_acc_btn.setGeometry(820, 55, 35, 35); self.admin_acc_btn.setStyleSheet(icon_style)
        self.admin_acc_btn.clicked.connect(self._admin_accept_rental)

        self.admin_rej_btn = QPushButton(self.section_rental)
        self.admin_rej_btn.setIcon(squarex); self.admin_rej_btn.setIconSize(QSize(25,25))
        self.admin_rej_btn.setGeometry(855, 55, 35, 35); self.admin_rej_btn.setStyleSheet(icon_style)
        self.admin_rej_btn.clicked.connect(self._admin_reject_rental)

        self.cr_prev_btn = QPushButton("◀ Prev", self.section_rental)
        self.cr_prev_btn.setGeometry(20, 333, 70, 24)
        self.cr_prev_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.cr_prev_btn.clicked.connect(lambda: self._admin_change_page('cr', -1))

        self.cr_page_lbl = QLabel("Page 1 / 1", self.section_rental)
        self.cr_page_lbl.setGeometry(100, 333, 90, 24)
        self.cr_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cr_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.cr_next_btn = QPushButton("Next ▶", self.section_rental)
        self.cr_next_btn.setGeometry(200, 333, 70, 24)
        self.cr_next_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.cr_next_btn.clicked.connect(lambda: self._admin_change_page('cr', 1))

        lbl_active = QLabel("Active Rentals", self.section_rental)
        lbl_active.setGeometry(20, 370, 300, 30)
        lbl_active.setStyleSheet("font-size:16px;font-weight:bold;color:#2c3e50;font-family:Poppins;")

        self.admin_renteds = QTableWidget(self.section_rental)
        self.admin_renteds.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.admin_renteds.setGeometry(20, 405, 860, 235)
        self._setup_table(self.admin_renteds, ["Rental ID", "Car Brand", "Customer", "Status"])

        self.admin_comp_btn = QPushButton(self.section_rental)
        self.admin_comp_btn.setIcon(checkbox); self.admin_comp_btn.setIconSize(QSize(25,25))
        self.admin_comp_btn.setGeometry(820, 370, 35, 35); self.admin_comp_btn.setStyleSheet(icon_style)
        self.admin_comp_btn.clicked.connect(self._admin_complete_rental)

        self.re_prev_btn = QPushButton("◀ Prev", self.section_rental)
        self.re_prev_btn.setGeometry(20, 648, 70, 24)
        self.re_prev_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.re_prev_btn.clicked.connect(lambda: self._admin_change_page('re', -1))

        self.re_page_lbl = QLabel("Page 1 / 1", self.section_rental)
        self.re_page_lbl.setGeometry(100, 648, 90, 24)
        self.re_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.re_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.re_next_btn = QPushButton("Next ▶", self.section_rental)
        self.re_next_btn.setGeometry(200, 648, 70, 24)
        self.re_next_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.re_next_btn.clicked.connect(lambda: self._admin_change_page('re', 1))

        # ── MANAGE CAR SECTION ──
        lbl_all = QLabel("All Cars", self.section_manage_car)
        lbl_all.setGeometry(20, 55, 300, 30)
        lbl_all.setStyleSheet("font-size:16px;font-weight:bold;color:#2c3e50;font-family:Poppins;")

        self.admin_all_cars_table = QTableWidget(self.section_manage_car)
        self.admin_all_cars_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.admin_all_cars_table.setGeometry(20, 90, 860, 235)
        self._setup_table(self.admin_all_cars_table, ["Car ID", "Car Brand", "Status"])

        self.admin_edit_car_btn = QPushButton("Edit", self.section_manage_car)
        self.admin_edit_car_btn.setGeometry(570, 40, 70, 30)
        self.admin_edit_car_btn.setStyleSheet(btn_style)
        self.admin_edit_car_btn.clicked.connect(self._admin_edit_car)

        self.admin_delete_car_btn = QPushButton("Delete", self.section_manage_car)
        self.admin_delete_car_btn.setGeometry(650, 40, 70, 30)
        self.admin_delete_car_btn.setStyleSheet(btn_style.replace("#52AB97","#e74c3c").replace("#74B5CD","#c0392b"))
        self.admin_delete_car_btn.clicked.connect(self._admin_delete_car)

        self.admin_tomaintenance_btn = QPushButton("Set to Maintenance", self.section_manage_car)
        self.admin_tomaintenance_btn.setGeometry(730, 40, 150, 30)
        self.admin_tomaintenance_btn.setStyleSheet(btn_style)
        self.admin_tomaintenance_btn.clicked.connect(self._admin_set_to_maintenance)

        self.tbl_prev_btn = QPushButton("◀ Prev", self.section_manage_car)
        self.tbl_prev_btn.setGeometry(20, 333, 70, 24)
        self.tbl_prev_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.tbl_prev_btn.clicked.connect(lambda: self._admin_change_page('tbl', -1))

        self.tbl_page_lbl = QLabel("Page 1 / 1", self.section_manage_car)
        self.tbl_page_lbl.setGeometry(100, 333, 90, 24)
        self.tbl_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tbl_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.tbl_next_btn = QPushButton("Next ▶", self.section_manage_car)
        self.tbl_next_btn.setGeometry(200, 333, 70, 24)
        self.tbl_next_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.tbl_next_btn.clicked.connect(lambda: self._admin_change_page('tbl', 1))

        self.admin_toavailable_btn = QPushButton("Set to Available", self.section_manage_car)
        self.admin_toavailable_btn.setGeometry(730, 370, 150, 30)
        self.admin_toavailable_btn.setStyleSheet(btn_style)
        self.admin_toavailable_btn.clicked.connect(self._admin_set_to_available)

        lbl_maint = QLabel("Maintenance Cars", self.section_manage_car)
        lbl_maint.setGeometry(20, 370, 300, 30)
        lbl_maint.setStyleSheet("font-size:16px;font-weight:bold;color:#2c3e50;font-family:Poppins;")

        self.admin_maint_table = QTableWidget(self.section_manage_car)
        self.admin_maint_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.admin_maint_table.setGeometry(20, 405, 860, 235)
        self._setup_table(self.admin_maint_table, ["Car ID", "Car Brand", "Status"])

        self.maint_prev_btn = QPushButton("◀ Prev", self.section_manage_car)
        self.maint_prev_btn.setGeometry(20, 648, 70, 24)
        self.maint_prev_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.maint_prev_btn.clicked.connect(lambda: self._admin_change_page('maint', -1))

        self.maint_page_lbl = QLabel("Page 1 / 1", self.section_manage_car)
        self.maint_page_lbl.setGeometry(100, 648, 90, 24)
        self.maint_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.maint_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.maint_next_btn = QPushButton("Next ▶", self.section_manage_car)
        self.maint_next_btn.setGeometry(200, 648, 70, 24)
        self.maint_next_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.maint_next_btn.clicked.connect(lambda: self._admin_change_page('maint', 1))

        # ── SERVICE CONFIRMATION SECTION ──
        lbl_svc_pend = QLabel("Pending Service Bookings", self.section_service)
        lbl_svc_pend.setGeometry(20, 55, 450, 30)
        lbl_svc_pend.setStyleSheet("font-size:16px;font-weight:bold;color:#2c3e50;font-family:Poppins;")

        self.admin_svc_pending = QTableWidget(self.section_service)
        self.admin_svc_pending.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.admin_svc_pending.setGeometry(20, 90, 860, 235)
        self._setup_table(self.admin_svc_pending, ["Booking ID", "Service Type", "Customer", "Status"])

        self.admin_svc_acc_btn = QPushButton(self.section_service)
        self.admin_svc_acc_btn.setIcon(checkbox); self.admin_svc_acc_btn.setIconSize(QSize(25,25))
        self.admin_svc_acc_btn.setGeometry(820, 55, 35, 35); self.admin_svc_acc_btn.setStyleSheet(icon_style)
        self.admin_svc_acc_btn.clicked.connect(self._admin_accept_service)

        self.admin_svc_rej_btn = QPushButton(self.section_service)
        self.admin_svc_rej_btn.setIcon(squarex); self.admin_svc_rej_btn.setIconSize(QSize(25,25))
        self.admin_svc_rej_btn.setGeometry(855, 55, 35, 35); self.admin_svc_rej_btn.setStyleSheet(icon_style)
        self.admin_svc_rej_btn.clicked.connect(self._admin_reject_service)

        self.sp_prev_btn = QPushButton("◀ Prev", self.section_service)
        self.sp_prev_btn.setGeometry(20, 333, 70, 24)
        self.sp_prev_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.sp_prev_btn.clicked.connect(lambda: self._admin_change_page('sp', -1))

        self.sp_page_lbl = QLabel("Page 1 / 1", self.section_service)
        self.sp_page_lbl.setGeometry(100, 333, 90, 24)
        self.sp_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sp_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.sp_next_btn = QPushButton("Next ▶", self.section_service)
        self.sp_next_btn.setGeometry(200, 333, 70, 24)
        self.sp_next_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.sp_next_btn.clicked.connect(lambda: self._admin_change_page('sp', 1))

        lbl_svc_conf = QLabel("Confirmed Service Bookings", self.section_service)
        lbl_svc_conf.setGeometry(20, 370, 450, 30)
        lbl_svc_conf.setStyleSheet("font-size:16px;font-weight:bold;color:#2c3e50;font-family:Poppins;")

        self.admin_svc_confirmed = QTableWidget(self.section_service)
        self.admin_svc_confirmed.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.admin_svc_confirmed.setGeometry(20, 405, 860, 235)
        self._setup_table(self.admin_svc_confirmed, ["Booking ID", "Service Type", "Customer", "Status"])

        self.admin_svc_comp_btn = QPushButton(self.section_service)
        self.admin_svc_comp_btn.setIcon(checkbox); self.admin_svc_comp_btn.setIconSize(QSize(25,25))
        self.admin_svc_comp_btn.setGeometry(820, 370, 35, 35); self.admin_svc_comp_btn.setStyleSheet(icon_style)
        self.admin_svc_comp_btn.clicked.connect(self._admin_complete_service)

        self.sc_prev_btn = QPushButton("◀ Prev", self.section_service)
        self.sc_prev_btn.setGeometry(20, 648, 70, 24)
        self.sc_prev_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.sc_prev_btn.clicked.connect(lambda: self._admin_change_page('sc', -1))

        self.sc_page_lbl = QLabel("Page 1 / 1", self.section_service)
        self.sc_page_lbl.setGeometry(100, 648, 90, 24)
        self.sc_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sc_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.sc_next_btn = QPushButton("Next ▶", self.section_service)
        self.sc_next_btn.setGeometry(200, 648, 70, 24)
        self.sc_next_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.sc_next_btn.clicked.connect(lambda: self._admin_change_page('sc', 1))

        # ── MANAGE SERVICES SECTION ──
        lbl_svcs = QLabel("All Services", self.section_manage_services)
        lbl_svcs.setGeometry(20, 55, 300, 30)
        lbl_svcs.setStyleSheet("font-size:16px;font-weight:bold;color:#2c3e50;font-family:Poppins;")

        self.admin_services_table = QTableWidget(self.section_manage_services)
        self.admin_services_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.admin_services_table.setGeometry(20, 90, 860, 545)
        self._setup_table(self.admin_services_table, ["Service ID", "Service Type", "Description", "Cost (₱)"])
        self.admin_services_table.setColumnWidth(2, 400)

        self.admin_edit_svc_btn = QPushButton("Edit", self.section_manage_services)
        self.admin_edit_svc_btn.setGeometry(720, 40, 70, 30)
        self.admin_edit_svc_btn.setStyleSheet(btn_style)
        self.admin_edit_svc_btn.clicked.connect(self._admin_edit_service)

        self.admin_del_svc_btn = QPushButton("Delete", self.section_manage_services)
        self.admin_del_svc_btn.setGeometry(800, 40, 70, 30)
        self.admin_del_svc_btn.setStyleSheet(btn_style.replace("#52AB97","#e74c3c").replace("#74B5CD","#c0392b"))
        self.admin_del_svc_btn.clicked.connect(self._admin_delete_service)

        self.sv_prev_btn = QPushButton("◀ Prev", self.section_manage_services)
        self.sv_prev_btn.setGeometry(20, 643, 70, 24)
        self.sv_prev_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.sv_prev_btn.clicked.connect(lambda: self._admin_change_page('sv', -1))

        self.sv_page_lbl = QLabel("Page 1 / 1", self.section_manage_services)
        self.sv_page_lbl.setGeometry(100, 643, 90, 24)
        self.sv_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sv_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.sv_next_btn = QPushButton("Next ▶", self.section_manage_services)
        self.sv_next_btn.setGeometry(200, 643, 70, 24)
        self.sv_next_btn.setStyleSheet(""" QPushButton { background-color: #52AB97; color: white; border: none; border-radius: 5px; font-size: 12px; font-weight: bold; } QPushButton:hover { background-color: #266F5F; } QPushButton:disabled { background-color: #b0b0b0; } """)
        self.sv_next_btn.clicked.connect(lambda: self._admin_change_page('sv', 1))

    # ================= STAFF ACTION HANDLERS =================

    def _admin_accept_rental(self):
        row = self.admin_confirmrent.currentRow()
        if row == -1:
            self.show_error("Please select a rental to accept.")
            return
        rental_id = int(self.admin_confirmrent.item(row, 0).text())
        customer = self.admin_confirmrent.item(row, 2).text()
        if self.show_confirm(f"Accept rental for {customer}?"):
            self.admin_confirmrent.clearSelection()
            if accept_rental(rental_id, self._get_admin_id()):
                self.refresh_rental_tables()
            else:
                self.show_error("Failed to accept rental.")

    def _admin_reject_rental(self):
        row = self.admin_confirmrent.currentRow()
        if row == -1:
            self.show_error("Please select a rental to reject.")
            return
        rental_id = int(self.admin_confirmrent.item(row, 0).text())
        customer = self.admin_confirmrent.item(row, 2).text()
        if self.show_confirm(f"Reject rental for {customer}?"):
            self.admin_confirmrent.clearSelection()
            if reject_rental(rental_id, self._get_admin_id()):
                self.refresh_rental_tables()
            else:
                self.show_error("Failed to reject rental.")

    def _admin_complete_rental(self):
        row = self.admin_renteds.currentRow()
        if row == -1:
            self.show_error("Please select a rental to complete.")
            return
        rental_id = int(self.admin_renteds.item(row, 0).text())
        customer = self.admin_renteds.item(row, 2).text()
        if self.show_confirm(f"Mark rental as completed for {customer}?"):
            self.admin_renteds.clearSelection()
            if complete_rental(rental_id, self._get_admin_id()):
                self.refresh_rental_tables()
            else:
                self.show_error("Failed to complete rental.")

    def _admin_edit_car(self):
        row = self.admin_all_cars_table.currentRow()
        if row == -1:
            self.show_error("Please select a car to edit.")
            return
        car_id = int(self.admin_all_cars_table.item(row, 0).text())
        self.open_edit_car(car_id)

    def _admin_delete_car(self):
        row = self.admin_all_cars_table.currentRow()
        if row == -1:
            self.show_error("Please select a car to delete.")
            return
        car_id = int(self.admin_all_cars_table.item(row, 0).text())
        car_brand = self.admin_all_cars_table.item(row, 1).text()
        if self.show_confirm(f"Delete {car_brand}? This cannot be undone."):
            self.admin_all_cars_table.clearSelection()
            if delete_car(car_id):
                self.refresh_car_tables()
            else:
                self.show_error("Cannot delete car with active rentals.")

    def _admin_set_to_maintenance(self):
        row = self.admin_all_cars_table.currentRow()
        if row == -1:
            self.show_error("Please select a car first.")
            return
        car_id = self.admin_all_cars_table.item(row, 0).text()
        self.admin_all_cars_table.clearSelection()
        if set_car_to_maintenance(car_id):
            self.refresh_car_tables()
        else:
            self.show_error("Failed to update car status.")

    def _admin_set_to_available(self):
        row = self.admin_maint_table.currentRow()
        if row == -1:
            self.show_error("Please select a car first.")
            return
        car_id = self.admin_maint_table.item(row, 0).text()
        self.admin_maint_table.clearSelection()
        if set_car_to_available(car_id):
            self.refresh_car_tables()
        else:
            self.show_error("Failed to update car status.")

    def _admin_accept_service(self):
        row = self.admin_svc_pending.currentRow()
        if row == -1:
            self.show_error("Please select a service booking to accept.")
            return
        booking_id = int(self.admin_svc_pending.item(row, 0).text())
        customer = self.admin_svc_pending.item(row, 2).text()
        if self.show_confirm(f"Accept service booking for {customer}?"):
            self.admin_svc_pending.clearSelection()
            if accept_service_booking(booking_id, self._get_admin_id()):
                self.refresh_service_tables()
            else:
                self.show_error("Failed to accept service booking.")

    def _admin_reject_service(self):
        row = self.admin_svc_pending.currentRow()
        if row == -1:
            self.show_error("Please select a service booking to reject.")
            return
        booking_id = int(self.admin_svc_pending.item(row, 0).text())
        customer = self.admin_svc_pending.item(row, 2).text()
        if self.show_confirm(f"Reject service booking for {customer}?"):
            self.admin_svc_pending.clearSelection()
            if reject_service_booking(booking_id, self._get_admin_id()):
                self.refresh_service_tables()
            else:
                self.show_error("Failed to reject service booking.")

    def _admin_complete_service(self):
        row = self.admin_svc_confirmed.currentRow()
        if row == -1:
            self.show_error("Please select a service booking to complete.")
            return
        booking_id = int(self.admin_svc_confirmed.item(row, 0).text())
        customer = self.admin_svc_confirmed.item(row, 2).text()
        if self.show_confirm(f"Mark service as completed for {customer}?"):
            self.admin_svc_confirmed.clearSelection()
            if complete_service_booking(booking_id, self._get_admin_id()):
                self.refresh_service_tables()
            else:
                self.show_error("Failed to complete service booking.")

    def _admin_edit_service(self):
        row = self.admin_services_table.currentRow()
        if row == -1:
            self.show_error("Please select a service to edit.")
            return
        service_id = int(self.admin_services_table.item(row, 0).text())
        self.open_edit_service(service_id)

    def _admin_delete_service(self):
        row = self.admin_services_table.currentRow()
        if row == -1:
            self.show_error("Please select a service to delete.")
            return
        service_id = int(self.admin_services_table.item(row, 0).text())
        svc_type = self.admin_services_table.item(row, 1).text()
        if self.show_confirm(f"Delete service '{svc_type}'? This cannot be undone."):
            self.admin_services_table.clearSelection()
            if delete_service(service_id):
                self.refresh_services_table()
            else:
                self.show_error("Cannot delete service with active bookings.")

    def _get_admin_id(self):
        """Return the admin account ID if available"""
        if isinstance(self.current_user, dict):
            return self.current_user.get('AccountID')
        return None

    # open_register_car and open_register_service defined in interface methods below


    # ================= INTERFACE METHODS (matching StaffGui controller contract) =================

    def load_data(self):
        """Reload all tables - called by controllers after any change"""
        self.refresh_car_tables()
        self.refresh_rental_tables()
        self.refresh_service_tables()
        self.refresh_services_table()
        try:
            self.load_dashboard_data()
        except Exception:
            pass

    def load_dashboard_counts(self):
        """Reload dashboard stats - called by controllers"""
        try:
            self.load_dashboard_data()
        except Exception as e:
            print(f"❌ Error reloading dashboard: {e}")

    def refresh_car_tables(self):
        """Refresh car tables - called by edit/register car controllers"""
        try:
            self.admin_all_cars_table.clearSelection()
            self.admin_maint_table.clearSelection()
            self._populate_table(self.admin_all_cars_table, get_all_cars(), lambda r: r)
            self._populate_table(self.admin_maint_table, get_maint_cars(), lambda r: r)
            print("✅ Car tables refreshed")
        except Exception as e:
            print(f"❌ Error refreshing car tables: {e}")
            import traceback; traceback.print_exc()

    def refresh_rental_tables(self):
        """Refresh rental tables - called by rental controllers"""
        try:
            self.admin_confirmrent.clearSelection()
            self.admin_renteds.clearSelection()
            self._populate_table(self.admin_confirmrent, get_rentconf_cars(), lambda r: (r[0], r[1], r[2], r[3]))
            self._populate_table(self.admin_renteds, get_renting_cars(), lambda r: (r[0], r[1], r[2], r[3]))
            print("✅ Rental tables refreshed")
        except Exception as e:
            print(f"❌ Error refreshing rental tables: {e}")
            import traceback; traceback.print_exc()

    def refresh_service_tables(self):
        """Refresh service booking tables - called by service controllers"""
        try:
            self.admin_svc_pending.clearSelection()
            self.admin_svc_confirmed.clearSelection()
            self._populate_table(self.admin_svc_pending, get_pending_service_bookings(), lambda r: (r[0], r[1], r[2], r[3]))
            self._populate_table(self.admin_svc_confirmed, get_confirmed_service_bookings(), lambda r: (r[0], r[1], r[2], r[3]))
            print("✅ Service tables refreshed")
        except Exception as e:
            print(f"❌ Error refreshing service tables: {e}")
            import traceback; traceback.print_exc()

    def refresh_services_table(self):
        """Refresh manage-services table - called by edit/register service controllers"""
        try:
            services = get_all_services()
            rows = [(s['ServiceID'], s['ServiceType'], s['Description'], f"₱{float(s['Cost']):.2f}") for s in services]
            self._populate_table(self.admin_services_table, rows, lambda r: r)
            print("✅ Services table refreshed")
        except Exception as e:
            print(f"❌ Error refreshing services table: {e}")
            import traceback; traceback.print_exc()

    def populate_services_table(self, services):
        """Alias - some controllers call this directly"""
        self.refresh_services_table()

    def register_car(self, *args, **kwargs):
        """Stub - register_car_controller calls this on the model, not the gui.
        Here to prevent AttributeError if wired incorrectly."""
        pass

    def show_error(self, message):
        """Show error dialog"""
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.critical(self, "Error", message)

    def show_confirm(self, message):
        """Show confirmation dialog"""
        from PyQt6.QtWidgets import QMessageBox
        reply = QMessageBox.question(self, "Confirm", message,
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        return reply == QMessageBox.StandardButton.Yes

    def open_register_car(self):
        """Open register car window"""
        print("🚗 Opening Register Car window...")
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.RegisterCarGui import RegisterCarGui
        from controllers.register_car_controller import RegisterCarController
        view = RegisterCarGui()
        ctrl = RegisterCarController(view, parent_gui=self)
        self.register_car_controller = ctrl
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(ctrl)
        try:
            view.car_registered.connect(self.refresh_car_tables)
        except Exception as e:
            print(f"⚠️ Could not connect car_registered signal: {e}")
        ctrl.show_view()

    def open_register_service(self):
        """Open register service window"""
        print("🔧 Opening Register Service window")
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.RegisterServiceGui import RegisterServiceGui
        from controllers.register_service_controller import RegisterServiceController
        view = RegisterServiceGui()
        ctrl = RegisterServiceController(view, self)
        self.register_service_controller = ctrl
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(ctrl)
        ctrl.show_view()

    def open_edit_car(self, car_id):
        """Open edit car window"""
        print(f"🚗 Opening Edit Car window for Car ID: {car_id}")
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.EditCarGui import EditCarGui
        from controllers.edit_car_controller import EditCarController
        view = EditCarGui(car_id)
        ctrl = EditCarController(view, car_id, self)
        self.edit_car_controller = ctrl
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(ctrl)
        ctrl.show_view()

    def open_edit_service(self, service_id):
        """Open edit service window"""
        print(f"🔧 Opening Edit Service window for Service ID: {service_id}")
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.EditServiceGui import EditServiceGui
        from controllers.edit_service_controller import EditServiceController
        view = EditServiceGui(service_id)
        ctrl = EditServiceController(view, service_id, self)
        self.edit_service_controller = ctrl
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(ctrl)
        ctrl.show_view()


    # ================= INTERFACE METHODS (StaffGui controller contract) =================

    def load_data(self):
        """Reload all tables - called by controllers after any change"""
        self.refresh_rental_tables()
        self.refresh_car_tables()
        self.refresh_service_tables()
        self.refresh_services_table()
        try:
            self.load_dashboard_data()
        except Exception:
            pass

    def load_dashboard_counts(self):
        try:
            self.load_dashboard_data()
        except Exception as e:
            print(f"❌ Error reloading dashboard: {e}")

    def refresh_rental_tables(self):
        try:
            self._pag['cr']['data'] = list(get_rentconf_cars())
            self._pag['cr']['page'] = 0
            self._render_page('cr')
            self._pag['re']['data'] = list(get_renting_cars())
            self._pag['re']['page'] = 0
            self._render_page('re')
            print("✅ Rental tables refreshed")
        except Exception as e:
            print(f"❌ Error refreshing rental tables: {e}")
            import traceback; traceback.print_exc()

    def refresh_car_tables(self):
        try:
            self._pag['tbl']['data'] = list(get_all_cars())
            self._pag['tbl']['page'] = 0
            self._render_page('tbl')
            self._pag['maint']['data'] = list(get_maint_cars())
            self._pag['maint']['page'] = 0
            self._render_page('maint')
            print("✅ Car tables refreshed")
        except Exception as e:
            print(f"❌ Error refreshing car tables: {e}")
            import traceback; traceback.print_exc()

    def refresh_service_tables(self):
        try:
            self._pag['sp']['data'] = list(get_pending_service_bookings())
            self._pag['sp']['page'] = 0
            self._render_page('sp')
            self._pag['sc']['data'] = list(get_confirmed_service_bookings())
            self._pag['sc']['page'] = 0
            self._render_page('sc')
            print("✅ Service tables refreshed")
        except Exception as e:
            print(f"❌ Error refreshing service tables: {e}")
            import traceback; traceback.print_exc()

    def refresh_services_table(self):
        try:
            services = get_all_services()
            self._pag['sv']['data'] = [
                (s['ServiceID'], s['ServiceType'], s['Description'], f"₱{float(s['Cost']):.2f}")
                for s in services
            ]
            self._pag['sv']['page'] = 0
            self._render_page('sv')
            print("✅ Services table refreshed")
        except Exception as e:
            print(f"❌ Error refreshing services table: {e}")
            import traceback; traceback.print_exc()

    def populate_services_table(self, services):
        self.refresh_services_table()

    def register_car(self, *args, **kwargs):
        pass

    def show_error(self, message):
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.critical(self, "Error", message)

    def show_confirm(self, message):
        from PyQt6.QtWidgets import QMessageBox
        reply = QMessageBox.question(self, "Confirm", message,
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        return reply == QMessageBox.StandardButton.Yes

    def open_register_car(self):
        print("🚗 Opening Register Car window...")
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.RegisterCarGui import RegisterCarGui
        from controllers.register_car_controller import RegisterCarController
        view = RegisterCarGui()
        ctrl = RegisterCarController(view, parent_gui=self)
        self.register_car_controller = ctrl
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(ctrl)
        try:
            view.car_registered.connect(self.refresh_car_tables)
        except Exception as e:
            print(f"⚠️ Could not connect signal: {e}")
        ctrl.show_view()

    def open_register_service(self):
        print("🔧 Opening Register Service window")
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.RegisterServiceGui import RegisterServiceGui
        from controllers.register_service_controller import RegisterServiceController
        view = RegisterServiceGui()
        ctrl = RegisterServiceController(view, self)
        self.register_service_controller = ctrl
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(ctrl)
        ctrl.show_view()

    def open_edit_car(self, car_id):
        print(f"🚗 Opening Edit Car window for Car ID: {car_id}")
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.EditCarGui import EditCarGui
        from controllers.edit_car_controller import EditCarController
        view = EditCarGui(car_id)
        ctrl = EditCarController(view, car_id, self)
        self.edit_car_controller = ctrl
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(ctrl)
        ctrl.show_view()

    def open_edit_service(self, service_id):
        print(f"🔧 Opening Edit Service window for Service ID: {service_id}")
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.EditServiceGui import EditServiceGui
        from controllers.edit_service_controller import EditServiceController
        view = EditServiceGui(service_id)
        ctrl = EditServiceController(view, service_id, self)
        self.edit_service_controller = ctrl
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(ctrl)
        ctrl.show_view()


# ================= RUN APP =================
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # For testing - will create its own database connection
    window = AdminGui(db_connection=None, current_user="TestAdmin")
    window.show()

    sys.exit(app.exec())