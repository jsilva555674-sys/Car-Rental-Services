"""
Admin Controller (Fixed - Handles Full User Details)
Handles all admin-related business logic
"""
from .base_controller import BaseController


class AdminController(BaseController):
    def __init__(self, view, accounts_model):
        """
        Initialize the admin controller
        :param view: AdminGui instance
        :param accounts_model: The accounts model for database operations
        """
        super().__init__(view)
        self.accounts_model = accounts_model
        self.selected_admin_id = None
        self.selected_staff_id = None
        self.register_windows = []
        self.edit_windows = []

        self._connect_signals()
        self.refresh_tables()

    def _connect_signals(self):
        """Connect view signals to controller slots"""
        self.view.logout_btn.clicked.connect(self.handle_logout)

        self.view.addacc.clicked.connect(self.open_register_admin)
        self.view.addstaff.clicked.connect(self.open_register_staff)
        self.view.editaacc.clicked.connect(self.open_edit_admin)
        self.view.editacc.clicked.connect(self.open_edit_staff)
        self.view.remaacc.clicked.connect(self.delete_selected_admin)
        self.view.remacc.clicked.connect(self.delete_selected_staff)

        self.view.admintable.cellClicked.connect(self.handle_admin_row_selected)
        self.view.stafftable.cellClicked.connect(self.handle_staff_row_selected)

        self.view.scroll.verticalScrollBar().valueChanged.connect(self.handle_scroll_change)

    def handle_logout(self):
        """Handle logout button click"""
        from Codes.view.Widget.widget import msgWidget
        if msgWidget.showconfirm("Are you sure you want to Log Out?"):
            self._logout()

    def _logout(self):
        """Perform logout and return to login screen"""
        from PyQt6.QtWidgets import QApplication
        from Codes.view.LoginGui import LoginGui
        from .login_controller import LoginController

        print("🔄 Logging out...")

        login_view = LoginGui()
        login_controller = LoginController(login_view, self.accounts_model)
        login_controller.show_view()
        print("✅ Login window shown")

        app = QApplication.instance()
        if not hasattr(app, '_controllers'):
            app._controllers = []
        app._controllers.append(login_controller)

        self.close_view()
        print("✅ Admin window closed")

    def open_register_admin(self):
        """Open registration window for admin"""
        self._open_register_window("Admin")

    def open_register_staff(self):
        """Open registration window for staff"""
        self._open_register_window("Staff")

    def _open_register_window(self, role):
        """Open registration window for given role"""
        from Codes.view.Admin.RegisterGui import RegisterGui
        from .register_controller import RegisterController

        register_view = RegisterGui(role)
        register_controller = RegisterController(register_view, self.accounts_model, role)

        register_view.account_created.connect(self.refresh_tables)
        self.register_windows.append(register_controller)
        register_controller.show_view()

    def open_edit_admin(self):
        """Open edit window for selected admin"""
        if self.selected_admin_id:
            self._open_edit_window(self.selected_admin_id, "Admin")
        else:
            from Codes.view.Widget.widget import msgWidget
            msgWidget.showerror("Please select an admin to edit")

    def open_edit_staff(self):
        """Open edit window for selected staff"""
        if self.selected_staff_id:
            self._open_edit_window(self.selected_staff_id, "Staff")
        else:
            from Codes.view.Widget.widget import msgWidget
            msgWidget.showerror("Please select a staff to edit")

    def _open_edit_window(self, account_id, role):
        """Open edit window for given account"""
        from Codes.view.Admin.EditGui import EditGui
        from .edit_controller import EditController

        edit_view = EditGui(role)
        edit_controller = EditController(edit_view, self.accounts_model, account_id, role)

        edit_view.account_created.connect(self.refresh_tables)
        self.edit_windows.append(edit_controller)
        edit_controller.show_view()

    def handle_admin_row_selected(self, row, column):
        """Store selected admin ID"""
        item = self.view.admintable.item(row, 0)
        if item:
            self.selected_admin_id = int(item.text())
            print(f"Selected admin ID: {self.selected_admin_id}")

    def handle_staff_row_selected(self, row, column):
        """Store selected staff ID"""
        item = self.view.stafftable.item(row, 0)
        if item:
            self.selected_staff_id = int(item.text())
            print(f"Selected staff ID: {self.selected_staff_id}")

    def delete_selected_admin(self):
        """Delete the selected admin account"""
        from Codes.view.Widget.widget import msgWidget

        if self.selected_admin_id:
            if msgWidget.showconfirm(f"Delete admin with ID {self.selected_admin_id}?"):
                try:
                    self.accounts_model.delete_account(self.selected_admin_id)
                    self.refresh_tables()
                    self.selected_admin_id = None
                    msgWidget.showsuccess("Admin account deleted successfully")
                except Exception as e:
                    print(f"Error deleting admin: {e}")
                    msgWidget.showerror(f"Failed to delete admin: {str(e)}")
        else:
            msgWidget.showerror("Please select an admin to delete")

    def delete_selected_staff(self):
        """Delete the selected staff account"""
        from Codes.view.Widget.widget import msgWidget

        if self.selected_staff_id:
            if msgWidget.showconfirm(f"Delete staff with ID {self.selected_staff_id}?"):
                try:
                    self.accounts_model.delete_account(self.selected_staff_id)
                    self.refresh_tables()
                    self.selected_staff_id = None
                    msgWidget.showsuccess("Staff account deleted successfully")
                except Exception as e:
                    print(f"Error deleting staff: {e}")
                    msgWidget.showerror(f"Failed to delete staff: {str(e)}")
        else:
            msgWidget.showerror("Please select a staff to delete")

    def _account_to_row(self, account):
        """
        Convert an account (dict OR tuple) to a table row tuple.
        Always returns: (AccountID, Username, Role) to match the 3-column table.
        """
        if isinstance(account, dict):
            return (
                account.get('AccountID', ''),
                account.get('Username', ''),
                account.get('Role', ''),
            )
        else:
            # Old tuple format: (AccountID, Username, Role)
            return (account[0], account[1], account[2])

    def refresh_tables(self):
        """Refresh both admin and staff tables"""
        try:
            admin_accounts = self.accounts_model.fetch_accounts(role="Admin")
            staff_accounts = self.accounts_model.fetch_accounts(role="Staff")

            # ✅ Convert to rows the table can display
            admin_rows = [self._account_to_row(a) for a in admin_accounts]
            staff_rows = [self._account_to_row(a) for a in staff_accounts]

            self.view.populate_admin_table(admin_rows)
            self.view.populate_staff_table(staff_rows)

        except Exception as e:
            print(f"Error refreshing tables: {e}")
            import traceback
            traceback.print_exc()

    def handle_scroll_change(self):
        """Handle scroll position changes"""
        scroll_value = self.view.scroll.verticalScrollBar().value()
        dashboard_pos = self.view.section_dashboard.y()
        manacc_pos    = self.view.section_manacc.y()
        report_pos    = self.view.section_report.y()

        if scroll_value < manacc_pos:
            self.view.set_active_button("dashboard")
        elif manacc_pos <= scroll_value < report_pos:
            self.view.set_active_button("manacc")
        else:
            self.view.set_active_button("report")