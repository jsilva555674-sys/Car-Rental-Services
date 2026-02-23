"""
Base Controller
Provides common functionality for all controllers
"""


class BaseController:
    def __init__(self, view):
        """
        Initialize the base controller
        :param view: The view instance this controller manages
        """
        self.view = view

    def show_view(self):
        """Show the view"""
        self.view.show()

    def close_view(self):
        """Close the view"""
        self.view.close()

    def minimize_view(self):
        """Minimize the view"""
        self.view.showMinimized()