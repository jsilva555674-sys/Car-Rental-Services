"""
Main Application Entry Point (Fixed - No Crash)
Properly implements MVC pattern with controllers
Stores controller references to prevent garbage collection crashes
"""
import sys
from PyQt6.QtWidgets import QApplication

# Import the model
from controllers.database import accounts

# Import the view
from Codes.view.LoginGui import LoginGui

# Import the controller
from controllers.login_controller import LoginController


def main():
    """Main application entry point"""
    # Create Qt application
    app = QApplication(sys.argv)

    # Initialize controller storage list on the app instance
    # This prevents Python garbage collector from deleting controllers
    app._controllers = []

    # Create the login view
    login_view = LoginGui()

    # Create the login controller and pass the view and model
    login_controller = LoginController(login_view, accounts)

    # Store reference to prevent garbage collection
    app._controllers.append(login_controller)

    # Show the login view
    login_controller.show_view()

    # Start the event loop
    sys.exit(app.exec())


if __name__ == "__main__":
    main()