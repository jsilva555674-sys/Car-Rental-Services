"""
Staff View with Staff Tracking - FIXED: Safe table refresh to prevent crashes
"""
import sys
import os
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *

from controllers.database.car import get_all_cars, get_maint_cars, get_count, set_car_to_maintenance, \
    set_car_to_available
from controllers.database.rental import (
    get_rentconf_cars, get_renting_cars,
    accept_rental, reject_rental, complete_rental
)
from controllers.database.service_booking import (
    get_pending_service_bookings, get_confirmed_service_bookings,
    accept_service_booking, reject_service_booking, complete_service_booking
)
from Codes.view.Widget.widget import msgWidget
from controllers.database.car import delete_car
from controllers.database.service import get_all_services, delete_service

# Fix asset paths for Staff subfolder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.join(BASE_DIR, "../../..")
ASSETS_PATH = os.path.join(PROJECT_ROOT, "assets")


class StaffGui(QWidget):
    def __init__(self, staff_info=None):
        """
        Initialize Staff GUI
        :param staff_info: Dictionary with AccountID, Username, Role from login
        """
        super().__init__()

        # Store logged-in staff information
        self.staff_info = staff_info or {}
        self.staff_id = self.staff_info.get('AccountID')
        self.staff_username = self.staff_info.get('Username', 'Staff')

        print(f"✅ StaffGui initialized for: {self.staff_username} (ID: {self.staff_id})")

        # Pagination state
        self._page_size = 10
        self._confirmrent_data  = []; self._confirmrent_page  = 0
        self._renteds_data      = []; self._renteds_page      = 0
        self._table_data        = []; self._table_page        = 0
        self._mainttable_data   = []; self._mainttable_page   = 0
        self._svc_pend_data     = []; self._svc_pend_page     = 0
        self._svc_conf_data     = []; self._svc_conf_page     = 0
        self._services_data     = []; self._services_page     = 0

        self.setup_ui()
        self.load_data()

        car = get_all_cars()
        self.populate_manage_table(car)
        mainte = get_maint_cars()
        self.populate_maintenance_table(mainte)
        rentconf = get_rentconf_cars()
        self.populate_rentalconf_table(rentconf)
        rentedss = get_renting_cars()
        self.populate_rentingconf_table(rentedss)
        self.load_dashboard_counts()

    def load_data(self):
        """Load all table data"""
        car = get_all_cars()
        self.populate_manage_table(car)
        mainte = get_maint_cars()
        self.populate_maintenance_table(mainte)
        rentconf = get_rentconf_cars()
        self.populate_rentalconf_table(rentconf)
        rentedss = get_renting_cars()
        self.populate_rentingconf_table(rentedss)

        # Load service bookings
        pending_services = get_pending_service_bookings()
        self.populate_service_pending_table(pending_services)
        confirmed_services = get_confirmed_service_bookings()
        self.populate_service_confirmed_table(confirmed_services)

        # Load services for manage services table
        services = get_all_services()
        services_tuples = []
        for s in services:
            services_tuples.append((
                s['ServiceID'],
                s['ServiceType'],
                s['Description'],
                s['Cost']
            ))
        self.populate_services_table(services_tuples)

        self.load_dashboard_counts()

    def setup_ui(self):
        # ================= WINDOW =================
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )
        self.setWindowTitle("Staff Gui")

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
        pixmap = QPixmap(logo_path)
        self.logo.setPixmap(pixmap)
        self.logo.setScaledContents(True)

        # STAFF NAME LABEL
        self.staff_label = QLabel(f"👤 {self.staff_username}", self.left_bar)
        self.staff_label.setGeometry(10, 638, 300, 30)
        self.staff_label.setStyleSheet("""
            color: white;
            font-size: 14px;
            font-family: Poppins;
            background-color: #266F5F;
            border-radius: 5px;
            padding-left: 10px;
        """)

        # ================= SIDEBAR BUTTONS =================
        style = """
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

        self.dashbtn = QPushButton("Dashboard", self.left_bar)
        self.dashbtn.setGeometry(10, 200, 300, 45)
        self.dashbtn.setStyleSheet(style)

        self.rentcon = QPushButton("Rental Confirmation", self.left_bar)
        self.rentcon.setGeometry(10, 260, 300, 45)
        self.rentcon.setStyleSheet(style)

        self.maint = QPushButton("Manage Car", self.left_bar)
        self.maint.setGeometry(10, 320, 300, 45)
        self.maint.setStyleSheet(style)

        self.servcon = QPushButton("Service Confirmation", self.left_bar)
        self.servcon.setGeometry(10, 380, 300, 45)
        self.servcon.setStyleSheet(style)

        # After the "Service Confirmation" button, add:
        self.manage_serv = QPushButton("Manage Services", self.left_bar)
        self.manage_serv.setGeometry(10, 440, 300, 45)
        self.manage_serv.setStyleSheet(style)

        # ================= DIVIDER 2 - QUICK ACTIONS =================
        self.divider2 = QFrame(self.left_bar)
        self.divider2.setGeometry(10, 500, 300, 2)
        self.divider2.setStyleSheet("background-color: rgba(255, 255, 255, 0.4); border-radius: 1px;")

        # REGISTER CAR BUTTON
        self.registerbtn = QPushButton("Register Car", self.left_bar)
        self.registerbtn.setGeometry(10, 530, 300, 45)
        self.registerbtn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97;
                border: 2px solid #71CFBA;
                font-family: Poppins;
                font-size: 19px;
                border-radius: 10px;
                color: white;
            }
            QPushButton:hover { background-color: #74B5CD; }
        """)

        # Add Service
        self.Add_Service_Button = QPushButton("Add Service", self.left_bar)
        self.Add_Service_Button.setGeometry(10, 582, 300, 45)
        self.Add_Service_Button.setStyleSheet("""
            QPushButton {
                background-color: #52AB97;
                border: 2px solid #71CFBA;
                font-family: Poppins;
                font-size: 19px;
                border-radius: 10px;
                color: white;
            }
            QPushButton:hover { background-color: #74B5CD; }
        """)

        # ================= CONNECT NAVIGATION BUTTONS =================
        self.dashbtn.clicked.connect(lambda: self.scroll.ensureWidgetVisible(self.section_dashboard))
        self.dashbtn.clicked.connect(lambda: self.set_active_button("dashboard"))

        self.rentcon.clicked.connect(lambda: self.scroll.ensureWidgetVisible(self.section_rental))
        self.rentcon.clicked.connect(lambda: self.set_active_button("rental"))

        self.maint.clicked.connect(lambda: self.scroll.ensureWidgetVisible(self.section_manage))
        self.maint.clicked.connect(lambda: self.set_active_button("manage"))

        self.servcon.clicked.connect(lambda: self.scroll.ensureWidgetVisible(self.section_service))
        self.servcon.clicked.connect(lambda: self.set_active_button("service"))

        # Add after the service confirmation button connection:
        self.manage_serv.clicked.connect(lambda: self.scroll.ensureWidgetVisible(self.section_manage_services))
        self.manage_serv.clicked.connect(lambda: self.set_active_button("manage_services"))

        # Connect Add Service button
        self.Add_Service_Button.clicked.connect(self.open_register_service)

        # ================= SCROLL AREA =================
        self.scroll = QScrollArea(self)
        self.scroll.setGeometry(330, 35, 915, 740)
        self.scroll.setWidgetResizable(True)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self.scroll.wheelEvent = lambda event: None

        self.content = QWidget()
        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setSpacing(30)
        self.scroll.setWidget(self.content)

        # ================= SECTIONS =================
        self.section_dashboard = self.create_section("DASHBOARD", "#a4dfd6")
        self.section_rental = self.create_section("RENTAL CONFIRMATION", "#bde7e3")
        self.section_manage = self.create_section("MANAGE CAR", "#a4dfd6")
        self.section_service = self.create_section("SERVICE CONFIRMATION", "#bde7e3")
        self.section_manage_services = self.create_section("MANAGE SERVICES", "#a4dfd6")

        self.content_layout.addWidget(self.section_dashboard)
        self.content_layout.addWidget(self.section_rental)
        self.content_layout.addWidget(self.section_manage)
        self.content_layout.addWidget(self.section_service)
        self.content_layout.addWidget(self.section_manage_services)

        # ================= DASHBOARD COUNT BOXES =================
        self.rentalcountbox = QFrame(self.section_dashboard)
        self.rentalcountbox.setGeometry(30, 100, 400, 250)
        self.rentalcountbox.setStyleSheet("QFrame{ background-color: #52ab97; }")

        self.servicecountbox = QFrame(self.section_dashboard)
        self.servicecountbox.setGeometry(30, 400, 400, 250)
        self.servicecountbox.setStyleSheet("QFrame{ background-color: #52ab97; }")

        self.maintenancecountbox = QFrame(self.section_dashboard)
        self.maintenancecountbox.setGeometry(470, 100, 400, 250)
        self.maintenancecountbox.setStyleSheet("QFrame{ background-color: #52ab97; }")

        self.carsavailcountbox = QFrame(self.section_dashboard)
        self.carsavailcountbox.setGeometry(470, 400, 400, 250)
        self.carsavailcountbox.setStyleSheet("QFrame{ background-color: #52ab97; }")

        # ================= RENTAL TABLES & BUTTONS =================
        # Pending Rental Confirmation Label
        self.pending_rental_label = QLabel("Pending Rental Confirmations", self.section_rental)
        self.pending_rental_label.setGeometry(20, 55, 450, 30)
        self.pending_rental_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        self.confirmrent = QTableWidget(self.section_rental)
        self.confirmrent.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.confirmrent.setGeometry(20, 90, 860, 235)
        self._setup_table(self.confirmrent, ["Rental ID", "Car Brand", "Customer", "Status"])
        self.confirmrent.cellDoubleClicked.connect(self.on_rental_double_clicked)  # ✨ NEW

        # ── Pagination: cr ──
        self.cr_prev_btn = QPushButton("◀ Prev", self.section_rental)
        self.cr_prev_btn.setGeometry(20, 333, 70, 24)
        self.cr_prev_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.cr_prev_btn.clicked.connect(lambda checked=False, k='confirmrent': self._change_page_staff(k, -1))

        self.cr_page_lbl = QLabel("Page 1", self.section_rental)
        self.cr_page_lbl.setGeometry(100, 333, 90, 24)
        self.cr_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cr_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.cr_next_btn = QPushButton("Next ▶", self.section_rental)
        self.cr_next_btn.setGeometry(200, 333, 70, 24)
        self.cr_next_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.cr_next_btn.clicked.connect(lambda checked=False, k='confirmrent': self._change_page_staff(k, 1))

        # Active Rentals Label
        self.active_rental_label = QLabel("Active Rentals", self.section_rental)
        self.active_rental_label.setGeometry(20, 370, 300, 30)
        self.active_rental_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        self.renteds = QTableWidget(self.section_rental)
        self.renteds.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.renteds.setGeometry(20, 405, 860, 235)
        self._setup_table(self.renteds, ["Rental ID", "Car Brand", "Customer", "Status"])
        self.renteds.cellDoubleClicked.connect(self.on_renting_double_clicked)  # ✨ NEW

        # ── Pagination: re ──
        self.re_prev_btn = QPushButton("◀ Prev", self.section_rental)
        self.re_prev_btn.setGeometry(20, 648, 70, 24)
        self.re_prev_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.re_prev_btn.clicked.connect(lambda checked=False, k='renteds': self._change_page_staff(k, -1))

        self.re_page_lbl = QLabel("Page 1", self.section_rental)
        self.re_page_lbl.setGeometry(100, 648, 90, 24)
        self.re_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.re_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.re_next_btn = QPushButton("Next ▶", self.section_rental)
        self.re_next_btn.setGeometry(200, 648, 70, 24)
        self.re_next_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.re_next_btn.clicked.connect(lambda checked=False, k='renteds': self._change_page_staff(k, 1))

        # Icons
        checkbox = make_colored_icon("checkbox.png", QColor("#28596c"), size=(32, 32))
        squarex = make_colored_icon("square-x.png", QColor("#8B0000"), size=(32, 32))

        # ================= TOP BAR LOGOUT BUTTON =================
        self.logout_btn = QPushButton("Logout", self)
        self.logout_btn.setGeometry(1150, 5, 85, 30)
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

        # RENTAL CONFIRMATION BUTTONS (Pending)
        self.acceptbtn = QPushButton(self.section_rental)
        self.acceptbtn.setIcon(checkbox)
        self.acceptbtn.setIconSize(QSize(25, 25))
        self.acceptbtn.setGeometry(820, 55, 35, 35)
        self.acceptbtn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(116, 181, 205, 0.3);
                border-radius: 5px;
            }
        """)
        self.acceptbtn.clicked.connect(self.accept_rental_clicked)

        self.rejectbtn = QPushButton(self.section_rental)
        self.rejectbtn.setIcon(squarex)
        self.rejectbtn.setIconSize(QSize(25, 25))
        self.rejectbtn.setGeometry(850, 55, 35, 35)
        self.rejectbtn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(255, 0, 0, 0.2);
                border-radius: 5px;
            }
        """)
        self.rejectbtn.clicked.connect(self.reject_rental_clicked)

        # RENTAL RENTING BUTTONS (Ongoing)
        self.acceptbtn2 = QPushButton(self.section_rental)
        self.acceptbtn2.setIcon(checkbox)
        self.acceptbtn2.setIconSize(QSize(25, 25))
        self.acceptbtn2.setGeometry(820, 370, 35, 35)
        self.acceptbtn2.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(116, 181, 205, 0.3);
                border-radius: 5px;
            }
        """)
        self.acceptbtn2.clicked.connect(self.complete_rental_clicked)

        self.edit_car_btn = QPushButton("Edit", self.section_manage)
        self.edit_car_btn.setGeometry(570, 40, 70, 30)
        self.edit_car_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #52AB97;
                        border: none;
                        font-size: 13px;
                        font-family: Poppins;
                        border-radius: 5px;
                        color: white;
                    }
                    QPushButton:hover {
                        background-color: #74B5CD;
                    }
                """)
        self.edit_car_btn.clicked.connect(self.edit_car_clicked)

        # DELETE CAR BUTTON
        self.delete_car_btn = QPushButton("Delete", self.section_manage)
        self.delete_car_btn.setGeometry(650, 40, 70, 30)
        self.delete_car_btn.setStyleSheet("""
                    QPushButton {
                        background-color: #e74c3c;
                        border: none;
                        font-size: 13px;
                        font-family: Poppins;
                        border-radius: 5px;
                        color: white;
                    }
                    QPushButton:hover {
                        background-color: #c0392b;
                    }
                """)
        self.delete_car_btn.clicked.connect(self.delete_car_clicked)

        self.rejectbtn2 = QPushButton(self.section_rental)
        self.rejectbtn2.setIcon(squarex)
        self.rejectbtn2.setIconSize(QSize(25, 25))
        self.rejectbtn2.setGeometry(850, 365, 35, 35)
        self.rejectbtn2.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(255, 0, 0, 0.2);
                border-radius: 5px;
            }
        """)
        # Optional: Add cancel functionality for ongoing rentals

        # ================= MANAGE CAR TABLES =================
        # All Cars Label
        self.all_cars_label = QLabel("All Cars", self.section_manage)
        self.all_cars_label.setGeometry(20, 55, 300, 30)
        self.all_cars_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        self.table = QTableWidget(self.section_manage)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setGeometry(20, 90, 860, 235)
        self._setup_table(self.table, ["Car ID", "Car Brand", "Status"])

        # Cars in Maintenance Label
        self.maintenance_cars_label = QLabel("Cars in Maintenance", self.section_manage)
        self.maintenance_cars_label.setGeometry(20, 370, 350, 30)
        self.maintenance_cars_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        self.mainttable = QTableWidget(self.section_manage)
        self.mainttable.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.mainttable.setGeometry(20, 405, 870, 235)
        self._setup_table(self.mainttable, ["Car ID", "Car Brand", "Status"])

        # ── Pagination: tbl ──
        self.tbl_prev_btn = QPushButton("◀ Prev", self.section_manage)
        self.tbl_prev_btn.setGeometry(20, 333, 70, 24)
        self.tbl_prev_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.tbl_prev_btn.clicked.connect(lambda checked=False, k='table': self._change_page_staff(k, -1))

        self.tbl_page_lbl = QLabel("Page 1", self.section_manage)
        self.tbl_page_lbl.setGeometry(100, 333, 90, 24)
        self.tbl_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tbl_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.tbl_next_btn = QPushButton("Next ▶", self.section_manage)
        self.tbl_next_btn.setGeometry(200, 333, 70, 24)
        self.tbl_next_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.tbl_next_btn.clicked.connect(lambda checked=False, k='table': self._change_page_staff(k, 1))

        # ── Pagination: maint ──
        self.maint_prev_btn = QPushButton("◀ Prev", self.section_manage)
        self.maint_prev_btn.setGeometry(20, 648, 70, 24)
        self.maint_prev_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.maint_prev_btn.clicked.connect(lambda checked=False, k='mainttable': self._change_page_staff(k, -1))

        self.maint_page_lbl = QLabel("Page 1", self.section_manage)
        self.maint_page_lbl.setGeometry(100, 648, 90, 24)
        self.maint_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.maint_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.maint_next_btn = QPushButton("Next ▶", self.section_manage)
        self.maint_next_btn.setGeometry(200, 648, 70, 24)
        self.maint_next_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.maint_next_btn.clicked.connect(lambda checked=False, k='mainttable': self._change_page_staff(k, 1))

        self.tomaintenance = QPushButton(self.section_manage)
        self.tomaintenance.setGeometry(730, 40, 150, 30)
        self.tomaintenance.setText("Set to Maintenance")
        self.tomaintenance.setStyleSheet("""
            QPushButton {
                background-color: #52AB97;
                border: none;
                font-size: 13px;
                font-family: Poppins;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #74B5CD;
            }
        """)
        self.tomaintenance.clicked.connect(self.set_to_maintenance)

        self.toavailable = QPushButton(self.section_manage)
        self.toavailable.setGeometry(730, 370, 150, 30)
        self.toavailable.setText("Set to Available")
        self.toavailable.setStyleSheet("""
            QPushButton {
                background-color: #52AB97;
                border: none;
                font-size: 13px;
                font-family: Poppins;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #74B5CD;
            }
        """)
        self.toavailable.clicked.connect(self.set_to_available)

        # ================= SERVICE CONFIRMATION TABLES =================
        # Pending Service Bookings Label
        self.pending_service_label = QLabel("Pending Service Bookings", self.section_service)
        self.pending_service_label.setGeometry(20, 55, 400, 30)
        self.pending_service_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        self.service_pending = QTableWidget(self.section_service)
        self.service_pending.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.service_pending.setGeometry(20, 90, 860, 235)
        self._setup_table(self.service_pending, ["Booking ID", "Service Type", "Customer", "Status"])
        self.service_pending.cellDoubleClicked.connect(self.on_service_pending_double_clicked)  # ✨ NEW

        # Confirmed Service Bookings Label
        self.confirmed_service_label = QLabel("Confirmed Service Bookings", self.section_service)
        self.confirmed_service_label.setGeometry(20, 370, 400, 30)
        self.confirmed_service_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        self.service_confirmed = QTableWidget(self.section_service)
        self.service_confirmed.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.service_confirmed.setGeometry(20, 405, 860, 235)
        self._setup_table(self.service_confirmed, ["Booking ID", "Service Type", "Customer", "Status"])
        self.service_confirmed.cellDoubleClicked.connect(self.on_service_confirmed_double_clicked)  # ✨ NEW

        # ── Pagination: sp ──
        self.sp_prev_btn = QPushButton("◀ Prev", self.section_service)
        self.sp_prev_btn.setGeometry(20, 333, 70, 24)
        self.sp_prev_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.sp_prev_btn.clicked.connect(lambda checked=False, k='svc_pend': self._change_page_staff(k, -1))

        self.sp_page_lbl = QLabel("Page 1", self.section_service)
        self.sp_page_lbl.setGeometry(100, 333, 90, 24)
        self.sp_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sp_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.sp_next_btn = QPushButton("Next ▶", self.section_service)
        self.sp_next_btn.setGeometry(200, 333, 70, 24)
        self.sp_next_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.sp_next_btn.clicked.connect(lambda checked=False, k='svc_pend': self._change_page_staff(k, 1))

        # ── Pagination: sc ──
        self.sc_prev_btn = QPushButton("◀ Prev", self.section_service)
        self.sc_prev_btn.setGeometry(20, 648, 70, 24)
        self.sc_prev_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.sc_prev_btn.clicked.connect(lambda checked=False, k='svc_conf': self._change_page_staff(k, -1))

        self.sc_page_lbl = QLabel("Page 1", self.section_service)
        self.sc_page_lbl.setGeometry(100, 648, 90, 24)
        self.sc_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sc_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.sc_next_btn = QPushButton("Next ▶", self.section_service)
        self.sc_next_btn.setGeometry(200, 648, 70, 24)
        self.sc_next_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.sc_next_btn.clicked.connect(lambda checked=False, k='svc_conf': self._change_page_staff(k, 1))

        # SERVICE CONFIRMATION BUTTONS (Pending)
        self.service_accept = QPushButton(self.section_service)
        self.service_accept.setIcon(checkbox)
        self.service_accept.setIconSize(QSize(25, 25))
        self.service_accept.setGeometry(820, 55, 35, 35)
        self.service_accept.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(116, 181, 205, 0.3);
                border-radius: 5px;
            }
        """)
        self.service_accept.clicked.connect(self.accept_service_clicked)

        self.service_reject = QPushButton(self.section_service)
        self.service_reject.setIcon(squarex)
        self.service_reject.setIconSize(QSize(25, 25))
        self.service_reject.setGeometry(850, 55, 35, 35)
        self.service_reject.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(255, 0, 0, 0.2);
                border-radius: 5px;
            }
        """)
        self.service_reject.clicked.connect(self.reject_service_clicked)

        # SERVICE CONFIRMED BUTTONS
        self.service_complete = QPushButton(self.section_service)
        self.service_complete.setIcon(checkbox)
        self.service_complete.setIconSize(QSize(25, 25))
        self.service_complete.setGeometry(820, 370, 35, 35)
        self.service_complete.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(116, 181, 205, 0.3);
                border-radius: 5px;
            }
        """)
        self.service_complete.clicked.connect(self.complete_service_clicked)

        # ================= MANAGE SERVICES TABLES =================
        # All Services Label
        self.all_services_label = QLabel("All Services", self.section_manage_services)
        self.all_services_label.setGeometry(20, 55, 300, 30)
        self.all_services_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #2c3e50;
            font-family: Poppins;
        """)

        self.services_table = QTableWidget(self.section_manage_services)
        self.services_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.services_table.setGeometry(20, 90, 860, 545)
        self._setup_table(self.services_table, ["Service ID", "Service Type", "Description", "Cost (₱)"])

        # Make description column wider
        self.services_table.setColumnWidth(2, 400)

        # ── Pagination: sv ──
        self.sv_prev_btn = QPushButton("◀ Prev", self.section_manage_services)
        self.sv_prev_btn.setGeometry(20, 643, 70, 24)
        self.sv_prev_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.sv_prev_btn.clicked.connect(lambda checked=False, k='services': self._change_page_staff(k, -1))

        self.sv_page_lbl = QLabel("Page 1", self.section_manage_services)
        self.sv_page_lbl.setGeometry(100, 643, 90, 24)
        self.sv_page_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sv_page_lbl.setStyleSheet("font-size: 12px; color: #2c3e50; font-weight: bold;")

        self.sv_next_btn = QPushButton("Next ▶", self.section_manage_services)
        self.sv_next_btn.setGeometry(200, 643, 70, 24)
        self.sv_next_btn.setStyleSheet("""
            QPushButton {
                background-color: #52AB97; color: white;
                border: none; border-radius: 5px;
                font-size: 12px; font-weight: bold; padding: 4px 12px;
            }
            QPushButton:hover { background-color: #266F5F; }
            QPushButton:disabled { background-color: #b0b0b0; }
        """)
        self.sv_next_btn.clicked.connect(lambda checked=False, k='services': self._change_page_staff(k, 1))

        # EDIT SERVICE BUTTON
        self.edit_service_btn = QPushButton("Edit", self.section_manage_services)
        self.edit_service_btn.setGeometry(720   , 40, 70, 30)
        self.edit_service_btn.setStyleSheet("""
                            QPushButton {
                                background-color: #52AB97;
                                border: none;
                                font-size: 13px;
                                font-family: Poppins;
                                border-radius: 5px;
                                color: white;
                            }
                            QPushButton:hover {
                                background-color: #74B5CD;
                            }
                        """)
        self.edit_service_btn.clicked.connect(self.edit_service_clicked)

        # DELETE SERVICE BUTTON
        self.delete_service_btn = QPushButton("Delete", self.section_manage_services)
        self.delete_service_btn.setGeometry(800, 40, 70, 30)
        self.delete_service_btn.setStyleSheet("""
                            QPushButton {
                                background-color: #e74c3c;
                                border: none;
                                font-size: 13px;
                                font-family: Poppins;
                                border-radius: 5px;
                                color: white;
                            }
                            QPushButton:hover {
                                background-color: #c0392b;
                            }
                        """)
        self.delete_service_btn.clicked.connect(self.delete_service_clicked)
        self.set_active_button("dashboard")

        # ================= COUNT LABELS =================
        self.rental_count_label = self.setup_count_box(self.rentalcountbox, "TOTAL RENTALS")
        self.service_count_label = self.setup_count_box(self.servicecountbox, "SERVICE REQUESTS")
        self.maintenance_count_label = self.setup_count_box(self.maintenancecountbox, "MAINTENANCE CARS")
        self.available_count_label = self.setup_count_box(self.carsavailcountbox, "AVAILABLE CARS")


    def open_register_car(self):
        """Open the register car window - FIXED to prevent crash"""
        print("🚗 Opening Register Car window...")

        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.RegisterCarGui import RegisterCarGui
        from controllers.register_car_controller import RegisterCarController

        # Create view
        register_car_view = RegisterCarGui()

        # DEBUG: Verify self before passing
        print(f"🔍 DEBUG: In open_register_car, self = {self}")
        print(f"🔍 DEBUG: type(self) = {type(self).__name__}")

        # Create controller - PASS SELF TO ENABLE TABLE REFRESH
        # NOTE: RegisterCarController will import car model automatically
        print(f"🔍 DEBUG: Creating controller with parent_gui={self}")
        register_car_controller = RegisterCarController(register_car_view, parent_gui=self)
        print(f"🔍 PROOF: parent_gui passed = {self}, controller received = {register_car_controller.parent_gui}")
        print("✅ Passed StaffGui reference to controller")
        print(f"🔍 DEBUG: Controller created, checking controller.parent_gui = {register_car_controller.parent_gui}")

        # CRITICAL FIX #1: Store as instance attribute
        self.register_car_controller = register_car_controller

        # CRITICAL FIX #2: Store in app instance to prevent garbage collection
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(register_car_controller)

        print(f"✅ Stored controller reference in app._controllers (total: {len(app._controllers)})")

        # Verify signal exists
        if hasattr(register_car_view, 'car_registered'):
            print("✅ register_car_view HAS car_registered signal")
        else:
            print("❌ register_car_view MISSING car_registered signal!")

        # Connect signal BEFORE showing window
        try:
            register_car_view.car_registered.connect(self.refresh_car_tables)
            print("✅ Connected car_registered signal to refresh_car_tables")
        except Exception as e:
            print(f"❌ Failed to connect signal: {e}")
            import traceback
            traceback.print_exc()

        # Show the window
        register_car_controller.show_view()


    # ================= RENTAL ACTIONS =================
    def accept_rental_clicked(self):
        """Accept selected rental - FIXED to prevent crash"""
        row = self.confirmrent.currentRow()
        if row == -1:
            self.show_error("Please select a rental to accept.")
            return

        rental_id_item = self.confirmrent.item(row, 0)
        if not rental_id_item:
            self.show_error("Invalid rental selection.")
            return

        rental_id = int(rental_id_item.text())
        customer_name = self.confirmrent.item(row, 2).text()

        if self.show_confirm(f"Accept rental for {customer_name}?"):
            # ✅ CRITICAL FIX: Use QTimer to defer the database operation
            # This ensures Qt finishes processing the current event first
            QTimer.singleShot(0, lambda: self._do_accept_rental(rental_id))

    def _do_accept_rental(self, rental_id):
        """Actually perform the rental acceptance - called after event loop processes"""
        try:
            # Clear selection BEFORE database operation
            self.confirmrent.clearSelection()

            if accept_rental(rental_id, self.staff_id):
                # msgWidget.showsuccess(f"Rental accepted by {self.staff_username}")
                # Use QTimer to defer refresh as well
                QTimer.singleShot(100, self.refresh_rental_tables)
            else:
                self.show_error("Failed to accept rental.")
        except Exception as e:
            print(f"❌ Error accepting rental: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Error: {str(e)}")

    def reject_rental_clicked(self):
        """Reject selected rental - FIXED to prevent crash"""
        row = self.confirmrent.currentRow()
        if row == -1:
            self.show_error("Please select a rental to reject.")
            return

        rental_id_item = self.confirmrent.item(row, 0)
        if not rental_id_item:
            self.show_error("Invalid rental selection.")
            return

        rental_id = int(rental_id_item.text())
        customer_name = self.confirmrent.item(row, 2).text()

        if self.show_confirm(f"Reject rental for {customer_name}?"):
            QTimer.singleShot(0, lambda: self._do_reject_rental(rental_id))

    def _do_reject_rental(self, rental_id):
        """Actually perform the rental rejection"""
        try:
            self.confirmrent.clearSelection()

            if reject_rental(rental_id, self.staff_id):
                # msgWidget.showsuccess(f"Rental rejected by {self.staff_username}")
                QTimer.singleShot(100, self.refresh_rental_tables)
            else:
                self.show_error("Failed to reject rental.")
        except Exception as e:
            print(f"❌ Error rejecting rental: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Error: {str(e)}")

    def complete_rental_clicked(self):
        """Complete selected rental - FIXED to prevent crash"""
        row = self.renteds.currentRow()
        if row == -1:
            self.show_error("Please select a rental to complete.")
            return

        rental_id_item = self.renteds.item(row, 0)
        if not rental_id_item:
            self.show_error("Invalid rental selection.")
            return

        rental_id = int(rental_id_item.text())
        customer_name = self.renteds.item(row, 2).text()

        if self.show_confirm(f"Mark rental as completed for {customer_name}?"):
            QTimer.singleShot(0, lambda: self._do_complete_rental(rental_id))

    def _do_complete_rental(self, rental_id):
        """Actually perform the rental completion"""
        try:
            self.renteds.clearSelection()

            if complete_rental(rental_id, self.staff_id):
                # msgWidget.showsuccess(f"Rental completed by {self.staff_username}")
                QTimer.singleShot(100, self.refresh_rental_tables)
            else:
                self.show_error("Failed to complete rental.")
        except Exception as e:
            print(f"❌ Error completing rental: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Error: {str(e)}")

    # ================= SERVICE ACTIONS =================
    def accept_service_clicked(self):
        """Accept selected service booking - FIXED to prevent crash"""
        row = self.service_pending.currentRow()
        if row == -1:
            self.show_error("Please select a service booking to accept.")
            return

        booking_id_item = self.service_pending.item(row, 0)
        if not booking_id_item:
            self.show_error("Invalid booking selection.")
            return

        booking_id = int(booking_id_item.text())
        customer_name = self.service_pending.item(row, 2).text()

        if self.show_confirm(f"Accept service booking for {customer_name}?"):
            QTimer.singleShot(0, lambda: self._do_accept_service(booking_id))

    def _do_accept_service(self, booking_id):
        """Actually perform the service acceptance"""
        try:
            self.service_pending.clearSelection()

            if accept_service_booking(booking_id, self.staff_id):
                # msgWidget.showsuccess(f"Service booking accepted by {self.staff_username}")
                QTimer.singleShot(100, self.refresh_service_tables)
            else:
                self.show_error("Failed to accept service booking.")
        except Exception as e:
            print(f"❌ Error accepting service: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Error: {str(e)}")

    def reject_service_clicked(self):
        """Reject selected service booking - FIXED to prevent crash"""
        row = self.service_pending.currentRow()
        if row == -1:
            self.show_error("Please select a service booking to reject.")
            return

        booking_id_item = self.service_pending.item(row, 0)
        if not booking_id_item:
            self.show_error("Invalid booking selection.")
            return

        booking_id = int(booking_id_item.text())
        customer_name = self.service_pending.item(row, 2).text()

        if self.show_confirm(f"Reject service booking for {customer_name}?"):
            QTimer.singleShot(0, lambda: self._do_reject_service(booking_id))

    def _do_reject_service(self, booking_id):
        """Actually perform the service rejection"""
        try:
            self.service_pending.clearSelection()

            if reject_service_booking(booking_id, self.staff_id):
                # msgWidget.showsuccess(f"Service booking rejected by {self.staff_username}")
                QTimer.singleShot(100, self.refresh_service_tables)
            else:
                self.show_error("Failed to reject service booking.")
        except Exception as e:
            print(f"❌ Error rejecting service: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Error: {str(e)}")

    def complete_service_clicked(self):
        """Complete selected service booking - FIXED to prevent crash"""
        row = self.service_confirmed.currentRow()
        if row == -1:
            self.show_error("Please select a service booking to complete.")
            return

        booking_id_item = self.service_confirmed.item(row, 0)
        if not booking_id_item:
            self.show_error("Invalid booking selection.")
            return

        booking_id = int(booking_id_item.text())
        customer_name = self.service_confirmed.item(row, 2).text()

        if self.show_confirm(f"Mark service as completed for {customer_name}?"):
            QTimer.singleShot(0, lambda: self._do_complete_service(booking_id))

    def _do_complete_service(self, booking_id):
        """Actually perform the service completion"""
        try:
            self.service_confirmed.clearSelection()

            if complete_service_booking(booking_id, self.staff_id):
                # msgWidget.showsuccess(f"Service completed by {self.staff_username}")
                QTimer.singleShot(100, self.refresh_service_tables)
            else:
                self.show_error("Failed to complete service.")
        except Exception as e:
            print(f"❌ Error completing service: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Error: {str(e)}")

    # ================= REFRESH METHODS =================
    def refresh_rental_tables(self):
        """Refresh rental tables safely"""
        try:
            # Clear selections first
            self.confirmrent.clearSelection()
            self.renteds.clearSelection()

            # Fetch fresh data
            rentconf = get_rentconf_cars()
            self.populate_rentalconf_table(rentconf)
            rentedss = get_renting_cars()
            self.populate_rentingconf_table(rentedss)
            self.load_dashboard_counts()

            print("✅ Rental tables refreshed successfully")
        except Exception as e:
            print(f"❌ Error refreshing rental tables: {e}")
            import traceback
            traceback.print_exc()

    def refresh_service_tables(self):
        """Refresh service tables safely"""
        try:
            # Clear selections first
            self.service_pending.clearSelection()
            self.service_confirmed.clearSelection()

            # Fetch fresh data
            pending = get_pending_service_bookings()
            self.populate_service_pending_table(pending)
            confirmed = get_confirmed_service_bookings()
            self.populate_service_confirmed_table(confirmed)
            self.load_dashboard_counts()

            print("✅ Service tables refreshed successfully")
        except Exception as e:
            print(f"❌ Error refreshing service tables: {e}")
            import traceback
            traceback.print_exc()

    def refresh_car_tables(self):
        """Refresh car tables safely"""
        print("🔄 refresh_car_tables() called - starting refresh...")
        print(f"   Table widget: {self.table}")
        print(f"   Current row count: {self.table.rowCount()}")
        try:
            # Clear selections first
            self.table.clearSelection()
            self.mainttable.clearSelection()
            print("   ✅ Cleared selections")

            # Fetch fresh data
            print("   📥 Fetching fresh car data...")
            cars = get_all_cars()
            print(f"   📊 Got {len(cars)} cars from database")

            print("   🔄 Populating manage table...")
            self.populate_manage_table(cars)
            print(f"   ✅ Table now has {self.table.rowCount()} rows")

            print("   🔄 Populating maintenance table...")
            mainte = get_maint_cars()
            self.populate_maintenance_table(mainte)

            print("   🔄 Loading dashboard counts...")
            self.load_dashboard_counts()

            print("✅ Car tables refreshed successfully")
        except Exception as e:
            print(f"❌ Error refreshing car tables: {e}")
            import traceback
            traceback.print_exc()

    def set_to_maintenance(self):
        row = self.table.currentRow()
        if row == -1:
            self.show_error("Please select a car first.")
            return

        item = self.table.item(row, 0)
        if not item:
            self.show_error("Selected car is invalid.")
            return

        car_id = item.text()

        # ✅ IMPORTANT: Clear selection immediately after getting data
        self.table.clearSelection()

        if set_car_to_maintenance(car_id):
            self.refresh_car_tables()
        else:
            self.show_error("Failed to update car.")

    def set_to_available(self):
        row = self.mainttable.currentRow()
        if row == -1:
            self.show_error("Please select a car first.")
            return

        item = self.mainttable.item(row, 0)
        if not item:
            self.show_error("Selected car is invalid.")
            return

        car_id = item.text()

        # ✅ IMPORTANT: Clear selection immediately after getting data
        self.mainttable.clearSelection()

        if set_car_to_available(car_id):
            self.refresh_car_tables()
        else:
            self.show_error("Failed to update car.")


    def load_dashboard_counts(self):
        rentals = get_count("SELECT COUNT(*) FROM rental WHERE Status IN ('pending', 'renting')")
        maintenance = get_count("SELECT COUNT(*) FROM cartable WHERE availability = 'maintenance'")
        available = get_count("SELECT COUNT(*) FROM cartable WHERE availability = 'available'")
        services = get_count("SELECT COUNT(*) FROM service_booking WHERE Status IN ('pending', 'confirmed')")

        self.rental_count_label.setText(str(rentals))
        self.service_count_label.setText(str(services))
        self.maintenance_count_label.setText(str(maintenance))
        self.available_count_label.setText(str(available))

    # ================= SERVICE MANAGEMENT METHODS =================
    def populate_services_table(self, services):
        """Populate the manage services table with pagination"""
        try:
            # Convert to uniform tuple format for renderer
            tuples = []
            for s in services:
                if isinstance(s, (list, tuple)):
                    tuples.append((s[0], s[1], s[2], f"₱{float(s[3]):.2f}"))
                else:
                    tuples.append((s['ServiceID'], s['ServiceType'],
                                   s['Description'], f"₱{float(s['Cost']):.2f}"))

            self._services_data = tuples
            self._services_page = 0
            self._render_page_generic(self.services_table, self._services_data, 0,
                                      self.sv_prev_btn, self.sv_next_btn, self.sv_page_lbl)
            print(f"✅ Services table populated with {len(tuples)} services")
        except Exception as e:
            print(f"❌ Error populating services table: {e}")
            import traceback
            traceback.print_exc()

    def edit_service_clicked(self):
        """Edit selected service"""
        row = self.services_table.currentRow()
        if row == -1:
            self.show_error("Please select a service to edit.")
            return

        service_id_item = self.services_table.item(row, 0)
        if not service_id_item:
            self.show_error("Invalid service selection.")
            return

        service_id = int(service_id_item.text())
        self.open_edit_service(service_id)

    def delete_service_clicked(self):
        """Delete selected service"""
        row = self.services_table.currentRow()
        if row == -1:
            self.show_error("Please select a service to delete.")
            return

        service_id_item = self.services_table.item(row, 0)
        service_type_item = self.services_table.item(row, 1)
        if not service_id_item or not service_type_item:
            self.show_error("Invalid service selection.")
            return

        service_id = int(service_id_item.text())
        service_type = service_type_item.text()

        if self.show_confirm(f"Delete service '{service_type}'? This cannot be undone."):
            QTimer.singleShot(0, lambda: self._do_delete_service(service_id))

    def _do_delete_service(self, service_id):
        """Actually perform service deletion"""
        try:
            self.services_table.clearSelection()
            if delete_service(service_id):
                QTimer.singleShot(100, self.refresh_services_table)
            else:
                self.show_error("Cannot delete service with active bookings.")
        except Exception as e:
            print(f"❌ Error deleting service: {e}")
            self.show_error(f"Error: {str(e)}")

    def open_edit_service(self, service_id):
        """Open the edit service window"""
        print(f"🔧 Opening Edit Service window for Service ID: {service_id}")

        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.EditServiceGui import EditServiceGui
        from controllers.edit_service_controller import EditServiceController

        # Create view
        edit_service_view = EditServiceGui(service_id)

        # Create controller
        edit_service_controller = EditServiceController(edit_service_view, service_id, self)

        # Store as instance attribute
        self.edit_service_controller = edit_service_controller

        # Store in app instance to prevent garbage collection
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(edit_service_controller)

        # Show the window
        edit_service_controller.show_view()

    def refresh_services_table(self):
        """Safely refresh services table"""
        try:
            services = get_all_services()
            # Convert list of dicts to list of tuples
            services_tuples = []
            for s in services:
                services_tuples.append((
                    s['ServiceID'],
                    s['ServiceType'],
                    s['Description'],
                    s['Cost']
                ))
            self.populate_services_table(services_tuples)
            print("✅ Services table refreshed")
        except Exception as e:
            print(f"❌ Error refreshing services table: {e}")

    # ================= TABLE POPULATION (with pagination) =================
    def _render_page_generic(self, table, data, page, prev_btn, next_btn, lbl):
        """Render one page of generic tuple/list data into a table widget"""
        ps    = self._page_size
        start = page * ps
        end   = min(start + ps, len(data))
        total = (len(data) + ps - 1) // ps or 1

        table.setRowCount(0)
        for row_number, row_data in enumerate(data[start:end]):
            table.insertRow(row_number)
            for col, value in enumerate(row_data):
                table.setItem(row_number, col, QTableWidgetItem(str(value)))

        lbl.setText(f"Page {page + 1} / {total}")
        prev_btn.setEnabled(page > 0)
        next_btn.setEnabled(end < len(data))

    def _change_page_staff(self, which, delta):
        """Advance or rewind a staff table page"""
        cfg = {
            'confirmrent': ('_confirmrent_data', '_confirmrent_page',
                            self.confirmrent,
                            self.cr_prev_btn, self.cr_next_btn, self.cr_page_lbl),
            'renteds':     ('_renteds_data', '_renteds_page',
                            self.renteds,
                            self.re_prev_btn, self.re_next_btn, self.re_page_lbl),
            'table':       ('_table_data', '_table_page',
                            self.table,
                            self.tbl_prev_btn, self.tbl_next_btn, self.tbl_page_lbl),
            'mainttable':  ('_mainttable_data', '_mainttable_page',
                            self.mainttable,
                            self.maint_prev_btn, self.maint_next_btn, self.maint_page_lbl),
            'svc_pend':    ('_svc_pend_data', '_svc_pend_page',
                            self.service_pending,
                            self.sp_prev_btn, self.sp_next_btn, self.sp_page_lbl),
            'svc_conf':    ('_svc_conf_data', '_svc_conf_page',
                            self.service_confirmed,
                            self.sc_prev_btn, self.sc_next_btn, self.sc_page_lbl),
            'services':    ('_services_data', '_services_page',
                            self.services_table,
                            self.sv_prev_btn, self.sv_next_btn, self.sv_page_lbl),
        }
        data_attr, page_attr, table, prev_btn, next_btn, lbl = cfg[which]
        new_page = max(0, getattr(self, page_attr) + delta)
        setattr(self, page_attr, new_page)
        self._render_page_generic(table, getattr(self, data_attr),
                                  new_page, prev_btn, next_btn, lbl)

    def populate_rentalconf_table(self, data):
        self._confirmrent_data = list(data); self._confirmrent_page = 0
        self._render_page_generic(self.confirmrent, self._confirmrent_data, 0,
                                  self.cr_prev_btn, self.cr_next_btn, self.cr_page_lbl)

    def populate_rentingconf_table(self, data):
        self._renteds_data = list(data); self._renteds_page = 0
        self._render_page_generic(self.renteds, self._renteds_data, 0,
                                  self.re_prev_btn, self.re_next_btn, self.re_page_lbl)

    def populate_manage_table(self, data):
        self._table_data = list(data); self._table_page = 0
        self._render_page_generic(self.table, self._table_data, 0,
                                  self.tbl_prev_btn, self.tbl_next_btn, self.tbl_page_lbl)

    def populate_maintenance_table(self, data):
        self._mainttable_data = list(data); self._mainttable_page = 0
        self._render_page_generic(self.mainttable, self._mainttable_data, 0,
                                  self.maint_prev_btn, self.maint_next_btn, self.maint_page_lbl)

    def populate_service_pending_table(self, data):
        self._svc_pend_data = list(data); self._svc_pend_page = 0
        self._render_page_generic(self.service_pending, self._svc_pend_data, 0,
                                  self.sp_prev_btn, self.sp_next_btn, self.sp_page_lbl)

    def populate_service_confirmed_table(self, data):
        self._svc_conf_data = list(data); self._svc_conf_page = 0
        self._render_page_generic(self.service_confirmed, self._svc_conf_data, 0,
                                  self.sc_prev_btn, self.sc_next_btn, self.sc_page_lbl)

    def _setup_table(self, table, headers):
        """Setup a table widget with common styling"""
        table.setShowGrid(True)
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

    def create_section(self, text, color):
        frame = QFrame()
        frame.setFixedHeight(733)
        frame.setStyleSheet(f"background-color:{color}; border-radius:15px;")
        label = QLabel(text, frame)
        label.move(20, 20)
        label.setStyleSheet("font-size: 18px; font-weight: bold; color: #2c3e50;")
        return frame

    def navigate_to_section(self, section):
        """Navigate to a specific section"""
        self.scroll.ensureWidgetVisible(section)

    def set_active_button(self, active):
        """Highlight the active navigation button"""
        default_style = """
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

        active_style = """
            QPushButton {
                background-color: #266F5F;
                border: none;
                font-size: 19px;
                font-family: Poppins;
                border-radius: 10px;
                color: white;
            }
        """

        # Reset all buttons
        self.dashbtn.setStyleSheet(default_style)
        self.rentcon.setStyleSheet(default_style)
        self.maint.setStyleSheet(default_style)
        self.servcon.setStyleSheet(default_style)
        self.manage_serv.setStyleSheet(default_style)  # ADD THIS LINE

        # Set active button
        if active == "dashboard":
            self.dashbtn.setStyleSheet(active_style)
        elif active == "rental":
            self.rentcon.setStyleSheet(active_style)
        elif active == "manage":
            self.maint.setStyleSheet(active_style)
        elif active == "service":
            self.servcon.setStyleSheet(active_style)
        elif active == "manage_services":  # ADD THIS BLOCK
            self.manage_serv.setStyleSheet(active_style)

    def show_error(self, message):
        msgWidget.showerror(message)

    def show_confirm(self, message):
        return msgWidget.showconfirm(message)

    def edit_car_clicked(self):
        """Open edit car window for selected car"""
        row = self.table.currentRow()
        if row == -1:
            self.show_error("Please select a car to edit.")
            return

        car_id_item = self.table.item(row, 0)
        if not car_id_item:
            self.show_error("Invalid car selection.")
            return

        car_id = int(car_id_item.text())
        self.open_edit_car(car_id)

    def delete_car_clicked(self):
        """Delete selected car"""
        row = self.table.currentRow()
        if row == -1:
            self.show_error("Please select a car to delete.")
            return

        car_id_item = self.table.item(row, 0)
        car_brand_item = self.table.item(row, 1)
        if not car_id_item or not car_brand_item:
            self.show_error("Invalid car selection.")
            return

        car_id = int(car_id_item.text())
        car_brand = car_brand_item.text()

        if self.show_confirm(f"Delete {car_brand}? This cannot be undone."):
            QTimer.singleShot(0, lambda: self._do_delete_car(car_id))

    def _do_delete_car(self, car_id):
        """Actually perform car deletion"""
        try:
            self.table.clearSelection()
            if delete_car(car_id):
                # msgWidget.showsuccess("Car deleted successfully!")
                QTimer.singleShot(100, self.refresh_car_tables)
            else:
                self.show_error("Cannot delete car with active rentals.")
        except Exception as e:
            print(f"❌ Error deleting car: {e}")
            self.show_error(f"Error: {str(e)}")

    def open_edit_car(self, car_id):
        """Open the edit car window"""
        print(f"🚗 Opening Edit Car window for Car ID: {car_id}")

        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.EditCarGui import EditCarGui
        from controllers.edit_car_controller import EditCarController

        # Create view
        edit_car_view = EditCarGui(car_id)

        # Create controller
        edit_car_controller = EditCarController(edit_car_view, car_id, self)

        # Store as instance attribute
        self.edit_car_controller = edit_car_controller

        # Store in app instance to prevent garbage collection
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(edit_car_controller)

        # Show the window
        edit_car_controller.show_view()

    # ✨ NEW: Double-click handlers for rental tables
    def on_rental_double_clicked(self, row, column):
        """Handle double-click on rental confirmation table to open details"""
        try:
            rental_id_item = self.confirmrent.item(row, 0)
            if not rental_id_item:
                print("❌ No rental ID found in selected row")
                return

            rental_id = int(rental_id_item.text())
            print(f"🖱️ Double-clicked on Rental ID: {rental_id}")
            self.open_view_rental_details(rental_id)
        except Exception as e:
            print(f"❌ Error opening rental details: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Failed to open rental details: {str(e)}")

    def on_renting_double_clicked(self, row, column):
        """Handle double-click on renting table to open details"""
        try:
            rental_id_item = self.renteds.item(row, 0)
            if not rental_id_item:
                print("❌ No rental ID found in selected row")
                return

            rental_id = int(rental_id_item.text())
            print(f"🖱️ Double-clicked on Rental ID: {rental_id}")
            self.open_view_rental_details(rental_id)
        except Exception as e:
            print(f"❌ Error opening rental details: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Failed to open rental details: {str(e)}")

    def open_view_rental_details(self, rental_id):
        """Open the ViewRentalDetails window for the specified rental ID"""
        try:
            print(f"🔍 Opening ViewRentalDetails for Rental ID: {rental_id}")

            from Codes.view.Staff.ViewRentalDetails import ViewRentalDetails

            # Create the ViewRentalDetails window
            self.rental_details_window = ViewRentalDetails(rental_id=rental_id)

            # Store in app instance to prevent garbage collection
            app = QApplication.instance()
            if not hasattr(app, '_rental_details_windows'):
                app._rental_details_windows = []
            app._rental_details_windows.append(self.rental_details_window)

            # Show the window
            self.rental_details_window.show()
            print(f"✅ ViewRentalDetails window opened for Rental ID: {rental_id}")

        except Exception as e:
            print(f"❌ Error opening ViewRentalDetails: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Failed to open rental details window: {str(e)}")

    # ================= SERVICE BOOKING DOUBLE-CLICK HANDLERS =================
    def on_service_pending_double_clicked(self, row, column):
        """Handle double-click on pending service booking table to open details"""
        try:
            booking_id_item = self.service_pending.item(row, 0)
            if not booking_id_item:
                print("❌ No booking ID found in selected row")
                return

            booking_id = int(booking_id_item.text())
            print(f"🖱️ Double-clicked on Service Booking ID: {booking_id}")
            self.open_view_service_details(booking_id)
        except Exception as e:
            print(f"❌ Error opening service booking details: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Failed to open service booking details: {str(e)}")

    def on_service_confirmed_double_clicked(self, row, column):
        """Handle double-click on confirmed service booking table to open details"""
        try:
            booking_id_item = self.service_confirmed.item(row, 0)
            if not booking_id_item:
                print("❌ No booking ID found in selected row")
                return

            booking_id = int(booking_id_item.text())
            print(f"🖱️ Double-clicked on Service Booking ID: {booking_id}")
            self.open_view_service_details(booking_id)
        except Exception as e:
            print(f"❌ Error opening service booking details: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Failed to open service booking details: {str(e)}")

    def open_view_service_details(self, booking_id):
        """Open the ViewServiceDetails window for the specified booking ID"""
        try:
            print(f"🔍 Opening ViewServiceDetails for Booking ID: {booking_id}")

            from Codes.view.Staff.ViewServiceDetails import ViewServiceDetails

            # Create the ViewServiceDetails window
            self.service_details_window = ViewServiceDetails(booking_id=booking_id)

            # Store in app instance to prevent garbage collection
            app = QApplication.instance()
            if not hasattr(app, '_service_details_windows'):
                app._service_details_windows = []
            app._service_details_windows.append(self.service_details_window)

            # Show the window
            self.service_details_window.show()
            print(f"✅ ViewServiceDetails window opened for Booking ID: {booking_id}")

        except Exception as e:
            print(f"❌ Error opening ViewServiceDetails: {e}")
            import traceback
            traceback.print_exc()
            self.show_error(f"Failed to open service details window: {str(e)}")

    def setup_count_box(self, box, title_text, count_text="0"):
        layout = QVBoxLayout(box)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel(title_text)
        title.setStyleSheet("color: white; font-size: 18px;")

        count = QLabel(count_text)
        count.setStyleSheet("color: white; font-size: 42px; font-weight: bold;")

        layout.addWidget(title)
        layout.addWidget(count)

        return count

    def open_register_service(self):
        """Open the register service window"""
        print("🔧 Opening Register Service window")

        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.RegisterServiceGui import RegisterServiceGui
        from controllers.register_service_controller import RegisterServiceController

        # Create view
        register_service_view = RegisterServiceGui()

        # Create controller
        register_service_controller = RegisterServiceController(register_service_view, self)

        # Store as instance attribute
        self.register_service_controller = register_service_controller

        # Store in app instance to prevent garbage collection
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(register_service_controller)

        # Show the window
        register_service_controller.show_view()

        def edit_service_clicked(self):
            """Edit selected service"""
            row = self.services_table.currentRow()
            if row == -1:
                self.show_error("Please select a service to edit.")
                return

            service_id_item = self.services_table.item(row, 0)
            if not service_id_item:
                self.show_error("Invalid service selection.")
                return

            service_id = int(service_id_item.text())
            self.open_edit_service(service_id)

        def delete_service_clicked(self):
            """Delete selected service"""
            row = self.services_table.currentRow()
            if row == -1:
                self.show_error("Please select a service to delete.")
                return

            service_id_item = self.services_table.item(row, 0)
            service_type_item = self.services_table.item(row, 1)
            if not service_id_item or not service_type_item:
                self.show_error("Invalid service selection.")
                return

            service_id = int(service_id_item.text())
            service_type = service_type_item.text()

            if self.show_confirm(f"Delete service '{service_type}'? This cannot be undone."):
                QTimer.singleShot(0, lambda: self._do_delete_service(service_id))

        def _do_delete_service(self, service_id):
            """Actually perform service deletion"""
            try:
                self.services_table.clearSelection()
                if delete_service(service_id):
                    QTimer.singleShot(100, self.refresh_services_table)
                else:
                    self.show_error("Cannot delete service with active bookings.")
            except Exception as e:
                print(f"❌ Error deleting service: {e}")
                self.show_error(f"Error: {str(e)}")

        def open_edit_service(self, service_id):
            """Open the edit service window"""
            print(f"🔧 Opening Edit Service window for Service ID: {service_id}")

            from PyQt6.QtWidgets import QApplication
            from Codes.view.Staff.EditServiceGui import EditServiceGui
            from controllers.edit_service_controller import EditServiceController

            # Create view
            edit_service_view = EditServiceGui(service_id)

            # Create controller
            edit_service_controller = EditServiceController(edit_service_view, service_id, self)

            # Store as instance attribute
            self.edit_service_controller = edit_service_controller

            # Store in app instance to prevent garbage collection
            app = QApplication.instance()
            if not hasattr(app, '_controllers'):
                app._controllers = []
            app._controllers.append(edit_service_controller)

            # Show the window
            edit_service_controller.show_view()

        def refresh_services_table(self):
            """Safely refresh services table"""
            try:
                services = get_all_services()
                # Convert list of dicts to list of tuples
                services_tuples = []
                for s in services:
                    services_tuples.append((
                        s['ServiceID'],
                        s['ServiceType'],
                        s['Description'],
                        s['Cost']
                    ))
                self.populate_services_table(services_tuples)
                print("✅ Services table refreshed")
            except Exception as e:
                print(f"❌ Error refreshing services table: {e}")


ICONS_PATH = os.path.join(ASSETS_PATH, "icon")

def make_colored_icon(filename, color, size=None):
    """Create a colored icon from a file"""
    full_path = os.path.join(ICONS_PATH, filename)
    orig = QPixmap(full_path)

    mask = orig.createMaskFromColor(QColor(0, 0, 0, 0), mode=Qt.MaskMode.MaskInColor)

    colored = QPixmap(orig.size())
    colored.fill(color)
    colored.setMask(mask)

    return QIcon(colored)


# ================= RUN APP =================
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Simulate staff login
    staff_info = {
        'AccountID': 2,
        'Username': 'staff',
        'Role': 'Staff'
    }

    window = StaffGui(staff_info)
    window.show()
    sys.exit(app.exec())