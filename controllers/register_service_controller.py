"""
Controller for Register Service functionality
Handles validation and database insertion for new services
"""
from PyQt6.QtWidgets import QApplication


class RegisterServiceController:
    def __init__(self, view, parent_gui=None):
        """
        Initialize the Register Service Controller
        :param view: RegisterServiceGui instance
        :param parent_gui: StaffGui instance (to refresh tables after registration)
        """
        self.view = view
        self.parent_gui = parent_gui

        # Connect the register button to the handler
        self.view.regservbtn.clicked.connect(self.handle_register_service)

        print("✅ RegisterServiceController initialized")

    def handle_register_service(self):
        """Handle service registration button click"""
        print("🔘 Register Service button clicked")

        # Reset field styles before validation
        self.view.reset_field_styles()

        # Get service data from view
        service_data = self.view.get_service_data()

        # Validate data
        is_valid, missing_fields, error_message = self.validate_service_data(service_data)

        if not is_valid:
            self.view.highlight_missing_fields(missing_fields)
            self.view.show_error(error_message)
            return

        # Save to database
        success = self.save_service_to_database(service_data)

        if success:
            self.view.show_success("Service registered successfully!")
            self.view.clear_inputs()
            self.view.reset_field_styles()

            # Refresh parent GUI if available
            if self.parent_gui:
                self.refresh_parent_gui()

            # Close the window
            self.view.close()
        else:
            self.view.show_error("Failed to register service. Please try again.")

    def validate_service_data(self, data):
        """
        Validate service data
        :param data: Dictionary of service data
        :return: (is_valid, missing_fields, error_message)
        """
        missing_fields = []
        error_messages = []

        # Check required fields
        if not data["service_name"]:
            missing_fields.append("Service Name")
            error_messages.append("Service Name is required")

        if not data["description"]:
            missing_fields.append("Description")
            error_messages.append("Description is required")

        if not data["price"]:
            missing_fields.append("Price")
            error_messages.append("Price is required")

        if not data["duration"]:
            missing_fields.append("Duration")
            error_messages.append("Duration is required")

        # Validate price is a number
        if data["price"]:
            try:
                price = float(data["price"])
                if price <= 0:
                    missing_fields.append("Price")
                    error_messages.append("Price must be greater than 0")
            except ValueError:
                missing_fields.append("Price")
                error_messages.append("Price must be a valid number")

        if missing_fields:
            error_message = "\n".join(error_messages)
            return False, missing_fields, error_message

        return True, [], ""

    def save_service_to_database(self, data):
        """
        Save service to database
        :param data: Dictionary of service data
        :return: True if successful, False otherwise
        """
        try:
            from controllers.database.service import register_service

            success = register_service(
                service_name=data["service_name"],
                description=data["description"],
                price=float(data["price"]),
                duration=data["duration"]
            )

            if success:
                print(f"✅ Service '{data['service_name']}' registered successfully")
                return True
            else:
                print(f"❌ Failed to register service '{data['service_name']}'")
                return False

        except Exception as e:
            print(f"❌ Error saving service to database: {e}")
            import traceback
            traceback.print_exc()
            return False

    def refresh_parent_gui(self):
        """Refresh the parent StaffGui tables"""
        try:
            if hasattr(self.parent_gui, 'load_data'):
                self.parent_gui.load_data()
                print("✅ Parent GUI refreshed")
        except Exception as e:
            print(f"❌ Error refreshing parent GUI: {e}")

    def show_view(self):
        """Show the register service view"""
        self.view.show()
