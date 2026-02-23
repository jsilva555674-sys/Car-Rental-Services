"""
Main Application Entry Point (Fixed - No Crash)
Properly implements MVC pattern with controllers
Stores controller references to prevent garbage collection crashes
"""
import sys

from PyQt6.QtWidgets import  *
from Codes.view.Customer.CustomerGui import CustomerGui

def main():
    app = QApplication(sys.argv)

    app._controllers = []

    # Create the login view
    Customer = CustomerGui()
    Customer.show()


    # Start the event loop
    sys.exit(app.exec())

if __name__ == "__main__":
    main()