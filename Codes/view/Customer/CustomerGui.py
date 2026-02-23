import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QWidget, QFrame, QLabel, QPushButton, QLineEdit,
    QScrollArea, QHBoxLayout, QVBoxLayout, QGridLayout
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPixmap, QCursor

# Import database models
from controllers.database import car as car_model
from controllers.database import service as service_model

# Import the windows
from Codes.view.Customer.FillFormCar import FillFormCar
from Codes.view.Customer.FillFormService import FillFormService


class CustomerGui(QWidget):
    def __init__(self):
        super().__init__()
        self.fill_form_window = None  # Keep reference to prevent garbage collection
        self.setup_ui()
        self.load_cars_from_db()  # Load cars from DB dynamically
        self.load_services_from_db()  # Load services from DB

    def setup_ui(self):
        # ================= WINDOW =================
        self.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.CustomizeWindowHint |
            Qt.WindowType.WindowCloseButtonHint |
            Qt.WindowType.WindowMinimizeButtonHint
        )

        self.setFixedSize(1250, 790)
        self.setStyleSheet("background-color: white; border-radius: 30px;")

        # ================= TOP BAR =================
        self.left_bar = QFrame(self)
        self.left_bar.setGeometry(0, 0, 1250, 75)
        self.left_bar.setStyleSheet("background-color: #52AB97; border-radius: 10px;")

        # LOGO
        self.logo = QLabel(self.left_bar)
        self.logo.setGeometry(10, 5, 95, 70)
        pixmap = QPixmap("assets/misc/LOGO_BLACK.png")
        self.logo.setPixmap(pixmap)
        self.logo.setScaledContents(True)

        # BUTTON STYLES
        self.normal_style = """
            QPushButton {
                background-color: #71CFBA;
                border: none;
                font-weight: bold;
                font-size: 19px;
                font-family: Poppins;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #74B5CD;
            }
        """
        self.active_style = """
            QPushButton {
                background-color: #266F5F;
                border: none;
                font-weight: bold;
                font-size: 19px;
                font-family: Poppins;
                border-radius: 5px;
            }
        """

        # NAVIGATION BUTTONS
        self.dashbtn = QPushButton("Car Rental", self.left_bar)
        self.dashbtn.setGeometry(650, 17, 250, 40)
        self.dashbtn.setStyleSheet(self.active_style)
        # self.dashbtn.clicked.connect(self.load_cars_from_db)
        self.rentbtn = QPushButton("Services", self.left_bar)
        self.rentbtn.setGeometry(920, 17, 250, 40)
        self.rentbtn.setStyleSheet(self.normal_style)

        from PyQt6.QtCore import QTimer

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.load_cars_from_db)
        self.timer.start(2000)  # 2000 ms = 2 seconds

        # SEARCH INPUT
        self.search_input = QLineEdit(self.left_bar)
        self.search_input.setTextMargins(20, 0, 0, 0)
        self.search_input.setGeometry(120, 23, 510, 32)
        self.search_input.setPlaceholderText("Search")
        self.search_input.setStyleSheet("""
            QLineEdit {
                color: gray;
                background-color: white;                  
                border: none;
                border-radius: 16px;
                padding-left: 10px;
                font-size: 16px;
                font-family: Poppins;
            }
            QLineEdit:focus {
                color: black;
                background-color: white;
            }
        """)

        # SEARCH ICON
        self.SICON = QLabel(self)
        self.SICON.setGeometry(127, 30, 20, 20)
        pixmap = QPixmap("assets/icon/search.png")
        self.SICON.setPixmap(pixmap)
        self.SICON.setScaledContents(True)

        # ================= MAIN SCROLL AREA =================
        self.scroll = QScrollArea(self)
        self.scroll.setGeometry(10, 85, 1230, 715)
        self.scroll.setWidgetResizable(True)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self.content = QWidget()
        self.content_layout = QHBoxLayout(self.content)
        self.content_layout.setSpacing(0)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.scroll.setWidget(self.content)

        # SECTIONS
        self.section_rent = self.create_section("#a4dfd6")
        self.section_service = self.create_section("#bde7e3")
        self.content_layout.addWidget(self.section_rent)
        self.content_layout.addWidget(self.section_service)

        # NAVIGATION SIGNALS
        self.dashbtn.clicked.connect(lambda: self.scroll.ensureWidgetVisible(self.section_rent))
        self.rentbtn.clicked.connect(lambda: self.scroll.ensureWidgetVisible(self.section_service))
        self.dashbtn.clicked.connect(self.activate_rent)
        self.rentbtn.clicked.connect(self.activate_service)

        # GRID SCROLL AREA FOR CAR CARDS
        self.grid_scroll = QScrollArea(self.section_rent)
        self.grid_scroll.setGeometry(15, 15, 1200, 665)
        self.grid_scroll.setWidgetResizable(True)
        self.grid_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)

        self.grid_container = QWidget()
        self.grid_layout = QGridLayout(self.grid_container)
        self.grid_layout.setSpacing(20)
        self.grid_layout.setContentsMargins(20, 20, 20, 20)
        self.grid_scroll.setWidget(self.grid_container)

        # GRID SCROLL AREA FOR SERVICE CARDS
        self.service_grid_scroll = QScrollArea(self.section_service)
        self.service_grid_scroll.setGeometry(15, 15, 1200, 665)
        self.service_grid_scroll.setWidgetResizable(True)
        self.service_grid_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)

        self.service_grid_container = QWidget()
        self.service_grid_layout = QGridLayout(self.service_grid_container)
        self.service_grid_layout.setSpacing(20)
        self.service_grid_layout.setContentsMargins(20, 20, 20, 20)
        self.service_grid_scroll.setWidget(self.service_grid_container)

        self.search_input.textChanged.connect(self.search_items)


    def search_items(self, text):
        text = text.lower().strip()

        # Filter cars
        for i in range(self.grid_layout.count()):
            card = self.grid_layout.itemAt(i).widget()
            if card:
                if text in card.model.lower():
                    card.show()
                else:
                    card.hide()

        # Filter services
        for i in range(self.service_grid_layout.count()):
            card = self.service_grid_layout.itemAt(i).widget()
            if card:
                if text in card.service_type.lower():
                    card.show()
                else:
                    card.hide()

        # --- Filter services ---
        for i in range(self.service_grid_layout.count()):
            card = self.service_grid_layout.itemAt(i).widget()
            if card:
                # Match against service type
                if text in card.service_type.lower():
                    card.show()
                else:
                    card.hide()

    # ================= SECTION CREATOR =================
    def create_section(self, color):
        frame = QFrame()
        frame.setFixedSize(1230, 695)
        frame.setStyleSheet(f"background-color:{color}; border-radius:15px;")
        return frame

    # ================= BUTTON STATE =================
    def activate_rent(self):
        self.dashbtn.setStyleSheet(self.active_style)
        self.rentbtn.setStyleSheet(self.normal_style)

    def activate_service(self):
        self.dashbtn.setStyleSheet(self.normal_style)
        self.rentbtn.setStyleSheet(self.active_style)

    # ================= LOAD CARS FROM DATABASE =================
    def load_cars_from_db(self):
        """Load cars from MariaDB and add CarCard widgets"""
        cars = car_model.fetch_cars_for_customer()  # returns list of tuples

        # Clear existing grid first
        for i in reversed(range(self.grid_layout.count())):
            widget = self.grid_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)
                widget.deleteLater()

        columns = 3
        for index, car in enumerate(cars):
            car_id, brand, price, status, image_filename = car

            card = CarCard(
                car_id=car_id,
                model=brand,
                price=f"₱{price} / day",
                status=status.capitalize(),
                image=image_filename
            )

            # Connect the card's clicked signal to open fill form
            card.clicked.connect(self.open_fill_form)

            row = index // columns
            col = index % columns
            self.grid_layout.addWidget(card, row, col)

    # ================= LOAD SERVICES FROM DATABASE =================
    def load_services_from_db(self):
        """Load services from MariaDB and add ServiceCard widgets - WITH DEBUGGING"""
        print("\n" + "=" * 60)
        print("🔄 LOADING SERVICES FROM DATABASE")
        print("=" * 60)

        # Fetch services
        services = service_model.fetch_services_for_customer()  # returns list of tuples

        print(f"✅ Retrieved {len(services)} services from database")

        # Debug: Print first few services to check data format
        if services:
            print(f"\n📋 Sample service data (first 3):")
            for i, svc in enumerate(services[:3]):
                print(f"   Service {i + 1}: {svc}")
        else:
            print("⚠️ WARNING: No services returned from database!")
            print("   Check if service_model.fetch_services_for_customer() is working")
            return  # Exit if no services

        # Clear existing grid first
        print("\n🗑️ Clearing existing service cards...")
        for i in reversed(range(self.service_grid_layout.count())):
            widget = self.service_grid_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)
                widget.deleteLater()

        columns = 3
        cards_created = 0

        print(f"\n🎨 Creating service cards...")
        for index, service in enumerate(services):
            try:
                # Unpack service data
                service_id, service_type, description, cost = service

                print(f"\n  🎯 Card {index + 1}:")
                print(f"     ID: {service_id}")
                print(f"     Type: '{service_type}'")
                print(f"     Description: '{description[:30]}...'")
                print(f"     Cost: {cost}")

                # Create the service card
                card = ServiceCard(
                    service_id=service_id,
                    service_type=service_type,
                    description=description,
                    price=f"₱{cost}"
                )

                # Connect the card's clicked signal to open fill form
                card.clicked.connect(self.open_service_form)

                # Add to grid
                row = index // columns
                col = index % columns
                self.service_grid_layout.addWidget(card, row, col)

                print(f"     ✓ Card added to grid at row {row}, col {col}")
                cards_created += 1

            except Exception as e:
                print(f"\n  ❌ ERROR creating service card {index}:")
                print(f"     Error: {e}")
                print(f"     Service data: {service}")
                import traceback
                traceback.print_exc()

        print(f"\n✅ Successfully loaded {cards_created} out of {len(services)} service cards")
        print("=" * 60 + "\n")

    # ================= OPEN FILL FORM =================
    def open_fill_form(self, car_id):
        """Open the FillFormCar window with the selected car"""
        print(f"✅ Opening fill form for Car ID: {car_id}")

        # Create and show the fill form window
        self.fill_form_window = FillFormCar(car_id=car_id)
        self.fill_form_window.show()

    def open_service_form(self, service_id):
        """Open the FillFormService window with the selected service"""
        print(f"✅ Opening service form for Service ID: {service_id}")

        # Create and show the service form window
        self.fill_form_window = FillFormService(service_id=service_id)
        self.fill_form_window.show()

    def refresh_after_rental(self):
        self.load_cars_from_db()
        self.load_services_from_db()


class CarCard(QFrame):
    # Define a custom signal that emits the car_id when clicked
    clicked = pyqtSignal(int)

    def __init__(self, car_id=None, model="", price="", status="Available", image=None):
        super().__init__()
        self.car_id = car_id
        self.setFixedSize(350, 180)
        self.model = model

        # Add hover cursor
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        # Base style with hover effect
        self.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                border: 2px solid transparent;
            }
            QFrame:hover {
                border: 2px solid #266F5F;
                background-color: #f8f8f8;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ================= TOP AREA =================
        top_container = QFrame()
        top_container.setFixedHeight(140)
        top_container.setStyleSheet("""
            background-color: #266f5f;
            border-top-left-radius: 15px;
            border-top-right-radius: 15px;
            border-bottom-left-radius: 0;
            border-bottom-right-radius: 0;
        """)

        top_layout = QGridLayout(top_container)
        top_layout.setContentsMargins(12, 12, 12, 12)
        top_layout.setRowStretch(0, 1)
        top_layout.setRowStretch(1, 0)

        # IMAGE PLACEHOLDER
        image_label = QLabel()
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if image:
            # Build relative path from project root
            image_path = os.path.join("assets", "car", image)

            pixmap = QPixmap(image_path)
            if not pixmap.isNull():
                image_label.setPixmap(
                    pixmap.scaled(
                        300, 120,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                )
            else:
                image_label.setText("No Image")
        else:
            image_label.setText("No Image")

        image_label.setStyleSheet("color: #ccc; font-weight: bold;")
        top_layout.addWidget(image_label, 0, 0, 2, 2)

        # PRICE BOX (BOTTOM-LEFT)
        price_box = QFrame()
        price_box.setFixedHeight(32)
        price_box.setStyleSheet("background-color: #b4b4b4; border-radius: 10px;")
        price_layout = QHBoxLayout(price_box)
        price_layout.setContentsMargins(10, 0, 10, 0)
        price_label = QLabel(price)
        price_label.setStyleSheet("font-weight: 600; color: black;")
        price_layout.addWidget(price_label)
        top_layout.addWidget(price_box, 1, 0, alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignBottom)

        # STATUS (TOP-RIGHT)
        status_box = QFrame()
        status_box.setFixedHeight(28)

        # Color based on status
        if status.lower() == "available":
            status_color = "#4CAF50"  # Green
        elif status.lower() == "rented":
            status_color = "#FF9800"  # Orange
        else:
            status_color = "#b4b4b4"  # Gray

        status_box.setStyleSheet(f"background-color: {status_color}; border-radius: 8px;")
        status_layout = QHBoxLayout(status_box)
        status_layout.setContentsMargins(10, 0, 10, 0)
        status_label = QLabel(status)
        status_label.setStyleSheet("color: white; font-weight: 600;")
        status_layout.addWidget(status_label)
        top_layout.addWidget(status_box, 0, 1, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)

        # ================= BOTTOM LABEL =================
        label_box = QFrame()
        label_box.setFixedHeight(40)
        label_box.setStyleSheet("""
            background-color: #0d2934;
            border-top-left-radius: 0;
            border-top-right-radius: 0;
            border-bottom-left-radius: 15px;
            border-bottom-right-radius: 15px;
        """)
        label_layout = QHBoxLayout(label_box)
        label_layout.setContentsMargins(12, 0, 12, 0)
        model_label = QLabel(model)
        model_label.setStyleSheet("""
            color: white; 
            font-weight: bold;
            font-family: Poppins;
            font-size: 19px;
        """)
        model_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_layout.addWidget(model_label)

        # ================= ASSEMBLE =================
        main_layout.addWidget(top_container)
        main_layout.addWidget(label_box)

    # ================= MOUSE PRESS EVENT =================
    def mousePressEvent(self, event):
        """Handle mouse click to emit the car_id signal"""
        if event.button() == Qt.MouseButton.LeftButton and self.car_id:
            print(f"🖱️ Card clicked - Car ID: {self.car_id}")
            self.clicked.emit(self.car_id)
        super().mousePressEvent(event)


class ServiceCard(QFrame):
    # Define a custom signal that emits the service_id when clicked
    clicked = pyqtSignal(int)

    def __init__(self, service_id=None, service_type="", description="", price="₱0"):
        super().__init__()
        self.service_id = service_id
        self.setFixedSize(350, 180)
        self.service_type = service_type

        # Add hover cursor
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        # Base style with hover effect
        self.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                border: 2px solid transparent;
            }
            QFrame:hover {
                border: 2px solid #266F5F;
                background-color: #f8f8f8;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ================= TOP AREA =================
        top_container = QFrame()
        top_container.setFixedHeight(140)
        top_container.setStyleSheet("""
            background-color: #266f5f;
            border-top-left-radius: 15px;
            border-top-right-radius: 15px;
            border-bottom-left-radius: 0;
            border-bottom-right-radius: 0;
        """)

        top_layout = QVBoxLayout(top_container)
        top_layout.setContentsMargins(15, 15, 15, 15)
        top_layout.setSpacing(10)

        # SERVICE ICON/EMOJI
        icon_label = QLabel("🔧")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_label.setStyleSheet("""
            font-size: 48px;
            color: white;
        """)
        top_layout.addWidget(icon_label)

        # DESCRIPTION
        desc_label = QLabel(description[:60] + "..." if len(description) > 60 else description)
        desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("""
            color: white;
            font-size: 12px;
            font-family: Poppins;
        """)
        top_layout.addWidget(desc_label)

        # PRICE BOX (BOTTOM)
        price_box = QFrame()
        price_box.setFixedHeight(32)
        price_box.setStyleSheet("background-color: #b4b4b4; border-radius: 10px;")
        price_layout = QHBoxLayout(price_box)
        price_layout.setContentsMargins(10, 0, 10, 0)
        price_label = QLabel(price)
        price_label.setStyleSheet("font-weight: 600; color: black; font-size: 14px;")
        price_layout.addWidget(price_label, alignment=Qt.AlignmentFlag.AlignCenter)
        top_layout.addWidget(price_box)

        # ================= BOTTOM LABEL =================
        label_box = QFrame()
        label_box.setFixedHeight(40)
        label_box.setStyleSheet("""
            background-color: #0d2934;
            border-top-left-radius: 0;
            border-top-right-radius: 0;
            border-bottom-left-radius: 15px;
            border-bottom-right-radius: 15px;
        """)
        label_layout = QHBoxLayout(label_box)
        label_layout.setContentsMargins(12, 0, 12, 0)
        type_label = QLabel(service_type)
        type_label.setStyleSheet("""
            color: white; 
            font-weight: bold;
            font-family: Poppins;
            font-size: 16px;
        """)
        type_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_layout.addWidget(type_label)

        # ================= ASSEMBLE =================
        main_layout.addWidget(top_container)
        main_layout.addWidget(label_box)

    # ================= MOUSE PRESS EVENT =================
    def mousePressEvent(self, event):
        """Handle mouse click to emit the service_id signal"""
        if event.button() == Qt.MouseButton.LeftButton and self.service_id:
            print(f"🖱️ Service Card clicked - Service ID: {self.service_id}")
            self.clicked.emit(self.service_id)
        super().mousePressEvent(event)


# ================= RUN =================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CustomerGui()
    window.show()
    sys.exit(app.exec())