"""
Edit Controller
Handles editing/updating account information (Full User Details)
"""
from .base_controller import BaseController
import re


class EditController(BaseController):
    def __init__(self, view, accounts_model, account_id, role):
        """
        Initialize the edit controller
        :param view: EditGui instance
        :param accounts_model: The accounts model for database operations
        :param account_id: ID of the account to edit
        :param role: Role of the account (Admin/Staff)
        """
        super().__init__(view)
        self.accounts_model = accounts_model
        self.account_id = account_id
        self.role = role

        # Load existing account data first
        self._load_account_data()

        # Connect view signals
        self._connect_signals()

    def _connect_signals(self):
        """Connect view signals to controller slots"""
        self.view.minimize_btn.clicked.connect(self.minimize_view)
        self.view.close_btn.clicked.connect(self.close_view)
        self.view.regbtn.clicked.connect(self.handle_update)

    def _load_account_data(self):
        """Load existing account data into the form"""
        try:
            account_data = self.accounts_model.get_account_by_id(self.account_id)

            if not account_data:
                self.view.show_error(f"Account with ID {self.account_id} not found")
                self.close_view()
                return

            # Support both old format (tuple) and new format (dict)
            if isinstance(account_data, dict):
                # ✅ New format - full user details dict
                username        = account_data.get('Username', '')
                fullname        = account_data.get('FullName', '')
                email           = account_data.get('Email', '')
                phone           = account_data.get('Phone', '')
                address         = account_data.get('Address', '')
                emergency_name  = account_data.get('EmergencyContactName', '')
                emergency_phone = account_data.get('EmergencyContactPhone', '')

                # Check if the view has the full detail fields (new EditGui)
                if hasattr(self.view, 'set_data'):
                    self.view.set_data(
                        fullname        = fullname,
                        email           = email,
                        phone           = phone,
                        address         = address,
                        emergency_contact = emergency_name,
                        emergency_phone = emergency_phone,
                        username        = username
                    )
                else:
                    # Fallback: old EditGui, just set username
                    self.view.username_input.setText(username)

            else:
                # ✅ Old format - tuple (AccountID, Username, Role)
                username = account_data[1] if len(account_data) > 1 else ''
                self.view.username_input.setText(username)

            print(f"✅ Loaded account data for ID {self.account_id}: {account_data}")

        except Exception as e:
            print(f"❌ Error loading account data: {e}")
            self.view.show_error(f"Failed to load account: {str(e)}")
            self.close_view()

    def handle_update(self):
        """Handle update button click"""
        username         = self.view.get_username()
        password         = self.view.get_password()
        confirm_password = self.view.get_confirm_password()

        # Get full detail fields if the new view is being used
        fullname        = self.view.get_fullname()        if hasattr(self.view, 'get_fullname')        else None
        email           = self.view.get_email()           if hasattr(self.view, 'get_email')           else None
        phone           = self.view.get_phone()           if hasattr(self.view, 'get_phone')           else None
        address         = self.view.get_address()         if hasattr(self.view, 'get_address')         else None
        emergency_name  = self.view.get_emergency_contact() if hasattr(self.view, 'get_emergency_contact') else None
        emergency_phone = self.view.get_emergency_phone() if hasattr(self.view, 'get_emergency_phone') else None

        # Validate inputs
        is_full_form = fullname is not None
        if not self._validate_inputs(
            username, password, confirm_password,
            fullname, email, phone, address,
            emergency_name, emergency_phone,
            is_full_form
        ):
            return

        # Perform the update
        try:
            if is_full_form:
                # ✅ New form — update all fields
                success = self.accounts_model.update_account_with_details(
                    account_id      = self.account_id,
                    username        = username,
                    fullname        = fullname,
                    email           = email,
                    phone           = phone,
                    address         = address,
                    emergency_contact = emergency_name,
                    emergency_phone = emergency_phone,
                    password        = password if password else None
                )
            else:
                # ✅ Old form — only update username/password
                success = self.accounts_model.update_account(
                    self.account_id,
                    username = username,
                    password = password if password else None
                )

            if success:
                print(f"✅ Account ID {self.account_id} updated successfully")
                self.view.account_created.emit()
                self.close_view()
            else:
                self.view.show_error("Failed to update account.\nUsername or email may already be taken.")

        except Exception as e:
            print(f"❌ Error updating account: {e}")
            self.view.show_error(f"Failed to update account: {str(e)}")

    def _validate_inputs(self, username, password, confirm_password,
                         fullname, email, phone, address,
                         emergency_name, emergency_phone, is_full_form):
        """Validate all user inputs"""

        # Username is always required
        if not username:
            self.view.show_error("Username cannot be empty.")
            return False

        if is_full_form:
            # ── Full form validations ──────────────────────────────────

            # Required fields
            required = {
                "Full Name":               fullname,
                "Email Address":           email,
                "Phone Number":            phone,
                "Address":                 address,
                "Emergency Contact Name":  emergency_name,
                "Emergency Contact Phone": emergency_phone,
            }
            for field_name, value in required.items():
                if not value:
                    self.view.show_error(f"{field_name} cannot be empty.")
                    return False

            # Email format
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, email):
                self.view.show_error(
                    "Invalid email address format.\n"
                    "Example: name@example.com"
                )
                return False

            # Phone format (Philippine numbers)
            phone_clean = phone.replace(' ', '').replace('-', '')
            phone_pattern = r'^\+?63\d{10}$|^0\d{10}$'
            if not re.match(phone_pattern, phone_clean):
                self.view.show_error(
                    "Invalid phone number format.\n"
                    "Use: +63XXXXXXXXXX or 09XXXXXXXXX"
                )
                return False

            # Emergency phone format
            ep_clean = emergency_phone.replace(' ', '').replace('-', '')
            if not re.match(phone_pattern, ep_clean):
                self.view.show_error(
                    "Invalid emergency contact number format.\n"
                    "Use: +63XXXXXXXXXX or 09XXXXXXXXX"
                )
                return False

        # ── Password validations (optional — only if provided) ─────────
        if password:
            # Use view's built-in validator if available
            if hasattr(self.view, 'validate_password'):
                errors = self.view.validate_password(password)
                if errors:
                    self.view.show_error(
                        "Password does not meet requirements:\n\n" +
                        "\n".join(errors)
                    )
                    return False
            else:
                if len(password) < 8:
                    self.view.show_error("Password must be at least 8 characters.")
                    return False

            if password != confirm_password:
                self.view.show_error("Passwords do not match.")
                return False

        return True