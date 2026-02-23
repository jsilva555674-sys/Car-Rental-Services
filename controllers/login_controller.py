"""
Login Controller (Fixed - Passes username to AdminGui)
Handles all login-related business logic
"""
from .base_controller import BaseController


class LoginController(BaseController):
    def __init__(self, view, accounts_model):
        """
        Initialize the login controller
        :param view: LoginGui instance
        :param accounts_model: The accounts model for database operations
        """
        super().__init__(view)
        self.accounts_model = accounts_model

        # Connect view signals to controller methods
        self._connect_signals()

    def _connect_signals(self):
        """Connect view signals to controller slots"""
        self.view.loginbtn.clicked.connect(self.handle_login)

        # Connect Enter key in both input fields
        self.view.username_input.returnPressed.connect(self.handle_login)
        self.view.password_input.returnPressed.connect(self.handle_login)

    def handle_login(self):
        """Handle the login process"""
        try:
            # Get credentials from view
            username = self.view.get_username()
            password = self.view.get_password()

            # Validate input
            if not self._validate_input(username, password):
                self.view.show_error("Please enter username and password")
                return

            print(f"Attempting login for: {username}")

            # Attempt login - returns dict with AccountID, Username, Role
            account_info = self._authenticate_user(username, password)

            if account_info:
                # Clear inputs after successful login
                self.view.clear_inputs()

                # Handle successful login
                self._handle_successful_login(account_info)
            else:
                self.view.show_error("Invalid username or password")
                self.view.clear_inputs()

        except Exception as e:
            print(f"Login error: {e}")
            import traceback
            traceback.print_exc()
            self.view.show_error(f"Login error: {str(e)}")

    def _validate_input(self, username, password):
        """Validate that username and password are not empty"""
        return bool(username and password)

    def _authenticate_user(self, username, password):
        """
        Authenticate user against database
        :param username: Username string
        :param password: Password string
        :return: User info dict with AccountID, Username, Role or None if authentication failed
        """
        try:
            # This should return a dict like:
            # {'AccountID': 2, 'Username': 'staff', 'Role': 'Staff'}
            return self.accounts_model.login_user(username, password)
        except Exception as e:
            print(f"Authentication error: {e}")
            import traceback
            traceback.print_exc()
            return None

    def _handle_successful_login(self, account_info):
        """
        Handle successful login by opening appropriate GUI
        :param account_info: Dictionary with AccountID, Username, Role
        """
        username = account_info.get('Username')
        role = account_info.get('Role')

        print(f"{username} successfully logged in as {role}!")
        print(f"   Account Info: {account_info}")

        # Import here to avoid circular imports
        from PyQt6.QtWidgets import QApplication
        from Codes.view.Admin.AdminGui import AdminGui
        from Codes.view.Staff.StaffGui import StaffGui
        from .admin_controller import AdminController
        from .staff_controller import StaffController

        # Open appropriate view based on role
        if role == "Admin":
            print("Creating Admin interface...")
            admin_view = AdminGui(current_user=username)
            print(f"AdminGui created with username: {username}")

            admin_controller = AdminController(admin_view, self.accounts_model)

            # Store reference to prevent garbage collection
            app = QApplication.instance()
            if not hasattr(app, '_controllers'):
                app._controllers = []
            app._controllers.append(admin_controller)

            admin_controller.show_view()
            print("Admin interface shown")

        elif role == "Staff":
            print("Creating Staff interface...")

            # Pass staff_info to StaffGui
            staff_view = StaffGui(staff_info=account_info)
            print("StaffGui created with staff_info")

            # Create controller
            staff_controller = StaffController(staff_view, self.accounts_model)
            print("StaffController created")

            # Store reference to prevent garbage collection
            app = QApplication.instance()
            if not hasattr(app, '_controllers'):
                app._controllers = []
            app._controllers.append(staff_controller)
            print(f"Stored controller (total: {len(app._controllers)})")

            staff_controller.show_view()
            print("Staff interface shown")
        else:
            self.view.show_error(f"Unknown role: {role}")
            return

        # Close login view AFTER successfully opening new window
        self.close_view()
        print("Login window closed")


if __name__ == "__main__":
    # This is just for testing the controller structure
    print("LoginController module loaded")