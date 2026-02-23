"""
Staff Controller (Fixed - Register Car Button Working)
Handles all staff-related business logic
"""
from .base_controller import BaseController


class StaffController(BaseController):
    def __init__(self, view, accounts_model):
        """
        Initialize the staff controller
        :param view: StaffGui instance
        :param accounts_model: The accounts model for database operations
        """
        super().__init__(view)
        self.accounts_model = accounts_model

        # IMPORTANT: Store ALL child controllers as instance attributes
        self.register_car_controller = None  # Will hold the current RegisterCarController

        # Connect view signals
        self._connect_signals()

        # 🔍 DEBUG: Print to verify connection
        print("✅ StaffController initialized and signals connected")

    def _connect_signals(self):
        """Connect view signals to controller slots"""
        # Window controls
        # self.view.minimize_btn.clicked.connect(self.minimize_view)
        self.view.logout_btn.clicked.connect(self.handle_logout)

        # Navigation buttons
        self.view.dashbtn.clicked.connect(lambda: self.view.navigate_to_section(self.view.section_dashboard))
        self.view.rentcon.clicked.connect(lambda: self.view.navigate_to_section(self.view.section_rental))
        self.view.maint.clicked.connect(lambda: self.view.navigate_to_section(self.view.section_manage))
        self.view.servcon.clicked.connect(lambda: self.view.navigate_to_section(self.view.section_service))

        # self.view.edit_car_btn.clicked.connect(self.edit_selected_car)
        # self.view.delete_car_btn.clicked.connect(self.delete_selected_car)

        # Register car button - CRITICAL: Disconnect any existing connections first!
        try:
            self.view.registerbtn.clicked.disconnect()
            print("🔧 Disconnected existing register button connections")
        except:
            print("ℹ️ No existing connections to disconnect")

        # Now connect our handler
        self.view.registerbtn.clicked.connect(self.open_register_car)
        print("✅ Connected registerbtn to open_register_car()")

        # Scroll detection
        self.view.scroll.verticalScrollBar().valueChanged.connect(self.handle_scroll_change)

    def edit_selected_car(self):
        """Open edit window for selected car"""
        row = self.view.table.currentRow()
        if row == -1:
            from Codes.view.Widget.widget import msgWidget
            msgWidget.showerror("Please select a car to edit")
            return

        # Get car ID from first column
        car_id_item = self.view.table.item(row, 0)
        if not car_id_item:
            from Codes.view.Widget.widget import msgWidget
            msgWidget.showerror("Invalid car selection")
            return

        car_id = car_id_item.text()
        print(f"🔧 Opening edit window for car ID: {car_id}")

        # Import EditCarGui and controller
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Staff.EditCarGui import EditCarGui
        from .edit_car_controller import EditCarController

        # Create view and controller
        edit_car_view = EditCarGui(car_id)
        edit_car_controller = EditCarController(edit_car_view, car_id, self)

        # Store reference to prevent garbage collection
        if not hasattr(self, 'edit_car_controllers'):
            self.edit_car_controllers = []
        self.edit_car_controllers.append(edit_car_controller)

        # Also store in app
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(edit_car_controller)



        # Show window
        edit_car_controller.show_view()

    def delete_selected_car(self):
        """Delete selected car"""
        row = self.view.table.currentRow()
        if row == -1:
            from Codes.view.Widget.widget import msgWidget
            msgWidget.showerror("Please select a car to delete")
            return

        # Get car ID and brand from table
        car_id_item = self.view.table.item(row, 0)
        car_brand_item = self.view.table.item(row, 1)

        if not car_id_item:
            from Codes.view.Widget.widget import msgWidget
            msgWidget.showerror("Invalid car selection")
            return

        car_id = car_id_item.text()
        car_brand = car_brand_item.text() if car_brand_item else "this car"

        # Confirm deletion
        if self.view.show_confirm(f"Delete {car_brand} (ID: {car_id})?\nThis cannot be undone."):
            from controllers.database.car import delete_car
            from Codes.view.Widget.widget import msgWidget

            if delete_car(car_id):
                msgWidget.showsuccess(f"{car_brand} deleted successfully")
                self.view.refresh_car_tables()
            else:
                msgWidget.showerror("Cannot delete car (may have active rentals)")

    def handle_logout(self):
        """Handle logout button click - same as AdminGui"""
        if self.view.show_confirm("Are you sure you want to Log Out?"):
            self._logout()

    def _logout(self):
        """Perform logout and return to login screen - FIXED to prevent crash"""
        from PyQt6.QtWidgets import QApplication
        from Codes.view.LoginGui import LoginGui
        from .login_controller import LoginController

        # Create login view and controller
        login_view = LoginGui()
        login_controller = LoginController(login_view, self.accounts_model)

        # Show login window FIRST
        login_controller.show_view()

        # IMPORTANT: Store reference in QApplication to prevent garbage collection
        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(login_controller)

        # Now close this window
        self.close_view()

    def open_register_car(self):
        """Open the register car window - FIXED to prevent crash"""
        print("🚗 Opening Register Car window...")
        print("🔍 DEBUG: open_register_car() method called!")

        try:
            from PyQt6.QtWidgets import QApplication
            from Codes.view.Staff.RegisterCarGui import RegisterCarGui
            from .register_car_controller import RegisterCarController

            print("✅ Imports successful")

            # Create view
            register_car_view = RegisterCarGui()
            print("✅ RegisterCarGui created")

            # Create controller - PASS self.view AS parent_gui
            print(f"🔍 DEBUG: Creating RegisterCarController with parent_gui={self.view}")
            register_car_controller = RegisterCarController(register_car_view, parent_gui=self.view)
            print(f"✅ RegisterCarController created with parent_gui={register_car_controller.parent_gui}")

            # CRITICAL FIX #1: Store as instance attribute
            self.register_car_controller = register_car_controller

            # CRITICAL FIX #2: Store in app instance to prevent garbage collection
            app = QApplication.instance()
            if not hasattr(app, '_controllers'):
                app._controllers = []
            app._controllers.append(register_car_controller)

            print(f"✅ Stored controller reference in app._controllers (total: {len(app._controllers)})")

            # Show the window
            register_car_controller.show_view()
            print("✅ Register Car window shown!")

        except Exception as e:
            print(f"❌ ERROR in open_register_car(): {e}")
            import traceback
            traceback.print_exc()

    def handle_scroll_change(self):
        """Handle scroll position changes to update navigation buttons"""
        scroll_value = self.view.scroll.verticalScrollBar().value() + 10
        dashboard_pos = self.view.section_dashboard.y()
        rental_pos = self.view.section_rental.y()
        manage_pos = self.view.section_manage.y()
        service_pos = self.view.section_service.y()

        # Update active button based on scroll position
        if scroll_value < rental_pos:
            self.view.set_active_button("dashboard")
        elif rental_pos <= scroll_value < manage_pos:
            self.view.set_active_button("rental")
        elif manage_pos <= scroll_value < service_pos:
            self.view.set_active_button("manage")
        else:
            self.view.set_active_button("service")