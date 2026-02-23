"""
Register Controller
Handles user registration business logic (Full User Details)
"""
from .base_controller import BaseController
import re


class RegisterController(BaseController):
    def __init__(self, view, accounts_model, role):
        """
        Initialize the register controller
        :param view: RegisterGui instance
        :param accounts_model: The accounts model for database operations
        :param role: The role to register (Admin/Staff)
        """
        super().__init__(view)
        self.accounts_model = accounts_model
        self.role = role

        # Connect view signals
        self._connect_signals()

    def _connect_signals(self):
        """Connect view signals to controller slots"""
        self.view.regbtn.clicked.connect(self.handle_register)
        self.view.minimize_btn.clicked.connect(self.minimize_view)
        self.view.close_btn.clicked.connect(self.close_view)

    def handle_register(self):
        """Handle the registration process"""
        # Get credentials (always present)
        username         = self.view.get_username()
        password         = self.view.get_password()
        confirm_password = self.view.get_confirm_password()

        # Get full detail fields if the new RegisterGui is being used
        is_full_form    = hasattr(self.view, 'get_fullname')
        fullname        = self.view.get_fullname()         if is_full_form else None
        email           = self.view.get_email()            if is_full_form else None
        phone           = self.view.get_phone()            if is_full_form else None
        address         = self.view.get_address()          if is_full_form else None
        emergency_name  = self.view.get_emergency_contact() if is_full_form else None
        emergency_phone = self.view.get_emergency_phone()  if is_full_form else None

        # Validate inputs
        if not self._validate_inputs(
            username, password, confirm_password,
            fullname, email, phone, address,
            emergency_name, emergency_phone,
            is_full_form
        ):
            return  # Keep inputs so user can fix errors

        # Register user
        if self._register_user(
            username, password,
            fullname, email, phone, address,
            emergency_name, emergency_phone,
            is_full_form
        ):
            self.view.clear_inputs()
            self.view.account_created.emit()
            self.close_view()

    def _validate_inputs(self, username, password, confirm_password,
                         fullname, email, phone, address,
                         emergency_name, emergency_phone, is_full_form):
        """Validate all registration inputs"""

        # Username always required
        if not username:
            self.view.show_error("Username cannot be empty!")
            return False

        # Password always required
        if not password:
            self.view.show_error("Password cannot be empty!")
            return False

        if is_full_form:
            # ── Full form: check all personal detail fields ────────────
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
                    self.view.show_error(f"{field_name} cannot be empty!")
                    return False

            # Email format
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, email):
                self.view.show_error(
                    "Invalid email address format.\n"
                    "Example: name@example.com"
                )
                return False

            # Philippine phone format
            phone_pattern = r'^\+?63\d{10}$|^0\d{10}$'
            if not re.match(phone_pattern, phone.replace(' ', '').replace('-', '')):
                self.view.show_error(
                    "Invalid phone number format.\n"
                    "Use: +63XXXXXXXXXX or 09XXXXXXXXX"
                )
                return False

            if not re.match(phone_pattern, emergency_phone.replace(' ', '').replace('-', '')):
                self.view.show_error(
                    "Invalid emergency contact number format.\n"
                    "Use: +63XXXXXXXXXX or 09XXXXXXXXX"
                )
                return False

        # ── Password requirements ──────────────────────────────────────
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
                self.view.show_error("Password must be at least 8 characters!")
                return False

        if password != confirm_password:
            self.view.show_error("Passwords do not match!")
            return False

        return True

    def _register_user(self, username, password,
                       fullname, email, phone, address,
                       emergency_name, emergency_phone,
                       is_full_form):
        """Register user in database"""
        try:
            # Check if username already exists
            if self.accounts_model.username_exists(username):
                self.view.show_error(
                    f"Username '{username}' already exists!\n"
                    "Please choose a different username."
                )
                return False

            # Check duplicate email (only for full form)
            if is_full_form and hasattr(self.accounts_model, 'email_exists'):
                if self.accounts_model.email_exists(email):
                    self.view.show_error(
                        f"Email '{email}' is already registered!\n"
                        "Please use a different email."
                    )
                    return False

            if is_full_form:
                # ✅ New: register with full details
                self.accounts_model.register_user(
                    username, password, self.role,
                    fullname=fullname,
                    email=email,
                    phone=phone,
                    address=address,
                    emergency_contact_name=emergency_name,
                    emergency_contact_phone=emergency_phone
                )
            else:
                # ✅ Legacy: register with username/password only
                self.accounts_model.register_user(username, password, self.role)

            return True

        except Exception as e:
            print(f"Registration error: {e}")
            self.view.show_error(f"Registration failed: {str(e)}")
            return False