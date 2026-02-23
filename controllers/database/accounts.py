"""
Account Repository - Handles all database operations for accounts
"""
from typing import Optional, List
import hashlib
from Codes.model.repositories.base_repository import BaseRepository
from Codes.model.entities.account import Account


class AccountRepository(BaseRepository):
    """
    Repository for Account database operations
    All database queries related to accounts are here
    """

    def register(self, username: str, password: str, role: str = "Customer",
                 fullname: str = None, email: str = None, phone: str = None,
                 address: str = None, emergency_contact_name: str = None,
                 emergency_contact_phone: str = None) -> bool:
        """
        Register a new user account with full details

        :param username: Username
        :param password: Plain text password (will be hashed)
        :param role: User role (Admin, Staff, Customer)
        :param fullname: Full legal name
        :param email: Email address
        :param phone: Phone number
        :param address: Complete address
        :param emergency_contact_name: Emergency contact person
        :param emergency_contact_phone: Emergency contact number
        :return: True if successful, False otherwise
        """
        try:
            hashed_password = hashlib.sha256(password.encode()).hexdigest()

            query = """
                INSERT INTO accounts (
                    Username, Password, Role, isDeleted,
                    FullName, Email, Phone, Address,
                    EmergencyContactName, EmergencyContactPhone
                )
                VALUES (%s, %s, %s, 0, %s, %s, %s, %s, %s, %s)
            """

            last_id, rowcount = self.execute_query_simple(
                query,
                (username, hashed_password, role,
                 fullname, email, phone, address,
                 emergency_contact_name, emergency_contact_phone)
            )

            if rowcount and rowcount > 0:
                print(f"✅ User '{username}' registered successfully!")
                return True
            else:
                print(f"❌ Failed to register user '{username}'")
                return False

        except Exception as e:
            if "Duplicate entry" in str(e) or "IntegrityError" in str(e):
                print(f"❌ Username '{username}' already exists")
            else:
                print(f"❌ Registration error: {e}")
            return False

    def login(self, username: str, password: str) -> Optional[Account]:
        """
        Authenticate user and return account info

        :param username: Username
        :param password: Plain text password
        :return: Account object if successful, None otherwise
        """
        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        query = """
            SELECT AccountID, Username, Password, Role, isDeleted
            FROM accounts
            WHERE Username = %s AND Password = %s AND isDeleted = 0
        """

        result = self.execute_query(query, (username, hashed_password), fetch_one=True)

        if result:
            return Account(
                account_id=result['AccountID'],
                username=result['Username'],
                password_hash=result['Password'],
                role=result['Role'],
                is_deleted=bool(result['isDeleted'])
            )

        return None

    def get_by_id(self, account_id: int) -> Optional[Account]:
        """
        Get account by ID — returns full details including new fields

        :param account_id: Account ID
        :return: Account object or None
        """
        query = """
            SELECT
                AccountID, Username, Password, Role, isDeleted,
                COALESCE(FullName, '')              AS FullName,
                COALESCE(Email, '')                 AS Email,
                COALESCE(Phone, '')                 AS Phone,
                COALESCE(Address, '')               AS Address,
                COALESCE(EmergencyContactName, '')  AS EmergencyContactName,
                COALESCE(EmergencyContactPhone, '') AS EmergencyContactPhone
            FROM accounts
            WHERE AccountID = %s AND isDeleted = 0
        """

        result = self.execute_query(query, (account_id,), fetch_one=True)

        if result:
            return Account(
                account_id=result['AccountID'],
                username=result['Username'],
                password_hash=result['Password'],
                role=result['Role'],
                is_deleted=bool(result['isDeleted']),
                fullname=result['FullName'],
                email=result['Email'],
                phone=result['Phone'],
                address=result['Address'],
                emergency_contact_name=result['EmergencyContactName'],
                emergency_contact_phone=result['EmergencyContactPhone'],
            )

        return None

    def update(self, account_id: int, username: str = None, password: str = None) -> bool:
        """
        Update account username/password only (legacy method — kept for compatibility)

        :param account_id: Account ID to update
        :param username: New username (optional)
        :param password: New password (optional, will be hashed)
        :return: True if successful, False otherwise
        """
        update_fields = []
        values = []

        if username is not None:
            update_fields.append("Username = %s")
            values.append(username)

        if password is not None:
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            update_fields.append("Password = %s")
            values.append(hashed_password)

        if not update_fields:
            print("⚠️ No fields to update")
            return False

        values.append(account_id)

        query = f"""
            UPDATE accounts
            SET {', '.join(update_fields)}
            WHERE AccountID = %s AND isDeleted = 0
        """

        try:
            _, rowcount = self.execute_query_simple(query, tuple(values))

            if rowcount and rowcount > 0:
                print(f"✅ Account ID {account_id} updated successfully!")
                return True
            else:
                print(f"⚠️ No account found with ID {account_id}")
                return False

        except Exception as e:
            if "Duplicate entry" in str(e):
                print("❌ Username already exists")
            else:
                print(f"❌ Update error: {e}")
            return False

    def update_with_details(self, account_id: int, username: str = None,
                            password: str = None, fullname: str = None,
                            email: str = None, phone: str = None,
                            address: str = None,
                            emergency_contact_name: str = None,
                            emergency_contact_phone: str = None) -> bool:
        """
        Update account with full details

        :param account_id: Account ID to update
        :param username: New username (optional)
        :param password: New password plain text (optional, will be hashed)
        :param fullname: Full name (optional)
        :param email: Email address (optional)
        :param phone: Phone number (optional)
        :param address: Complete address (optional)
        :param emergency_contact_name: Emergency contact name (optional)
        :param emergency_contact_phone: Emergency contact phone (optional)
        :return: True if successful, False otherwise
        """
        update_fields = []
        values = []

        if username is not None:
            update_fields.append("Username = %s")
            values.append(username)

        if password is not None:
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            update_fields.append("Password = %s")
            values.append(hashed_password)

        if fullname is not None:
            update_fields.append("FullName = %s")
            values.append(fullname)

        if email is not None:
            update_fields.append("Email = %s")
            values.append(email)

        if phone is not None:
            update_fields.append("Phone = %s")
            values.append(phone)

        if address is not None:
            update_fields.append("Address = %s")
            values.append(address)

        if emergency_contact_name is not None:
            update_fields.append("EmergencyContactName = %s")
            values.append(emergency_contact_name)

        if emergency_contact_phone is not None:
            update_fields.append("EmergencyContactPhone = %s")
            values.append(emergency_contact_phone)

        if not update_fields:
            print("⚠️ No fields to update")
            return False

        values.append(account_id)

        query = f"""
            UPDATE accounts
            SET {', '.join(update_fields)}
            WHERE AccountID = %s AND isDeleted = 0
        """

        try:
            _, rowcount = self.execute_query_simple(query, tuple(values))

            if rowcount and rowcount > 0:
                print(f"✅ Account ID {account_id} updated successfully!")
                return True
            else:
                print(f"⚠️ No account found with ID {account_id}")
                return False

        except Exception as e:
            if "Duplicate entry" in str(e):
                print("❌ Username or email already exists")
            else:
                print(f"❌ Update error: {e}")
            return False

    def delete(self, account_id: int) -> bool:
        """
        Soft delete an account (mark as deleted)

        :param account_id: Account ID to delete
        :return: True if successful, False otherwise
        """
        query = "UPDATE accounts SET isDeleted = 1 WHERE AccountID = %s"

        _, rowcount = self.execute_query_simple(query, (account_id,))

        if rowcount and rowcount > 0:
            print(f"✅ Account ID {account_id} deleted successfully")
            return True
        else:
            print(f"⚠️ No account found with ID {account_id}")
            return False

    def get_all(self, role: str = None) -> List[Account]:
        """
        Get all accounts (optionally filtered by role)

        :param role: Filter by role (Admin, Staff, Customer) or None for all
        :return: List of Account objects
        """
        if role:
            query = """
                SELECT
                    AccountID, Username, Password, Role, isDeleted,
                    COALESCE(FullName, '')              AS FullName,
                    COALESCE(Email, '')                 AS Email,
                    COALESCE(Phone, '')                 AS Phone,
                    COALESCE(Address, '')               AS Address,
                    COALESCE(EmergencyContactName, '')  AS EmergencyContactName,
                    COALESCE(EmergencyContactPhone, '') AS EmergencyContactPhone
                FROM accounts
                WHERE Role = %s AND isDeleted = 0
            """
            results = self.execute_query(query, (role,), fetch_all=True)
        else:
            query = """
                SELECT
                    AccountID, Username, Password, Role, isDeleted,
                    COALESCE(FullName, '')              AS FullName,
                    COALESCE(Email, '')                 AS Email,
                    COALESCE(Phone, '')                 AS Phone,
                    COALESCE(Address, '')               AS Address,
                    COALESCE(EmergencyContactName, '')  AS EmergencyContactName,
                    COALESCE(EmergencyContactPhone, '') AS EmergencyContactPhone
                FROM accounts
                WHERE isDeleted = 0
            """
            results = self.execute_query(query, fetch_all=True)

        if not results:
            return []

        accounts = []
        for row in results:
            account = Account(
                account_id=row['AccountID'],
                username=row['Username'],
                password_hash=row['Password'],
                role=row['Role'],
                is_deleted=bool(row['isDeleted']),
                fullname=row['FullName'],
                email=row['Email'],
                phone=row['Phone'],
                address=row['Address'],
                emergency_contact_name=row['EmergencyContactName'],
                emergency_contact_phone=row['EmergencyContactPhone'],
            )
            accounts.append(account)

        return accounts

    def username_exists(self, username: str) -> bool:
        """
        Check if username already exists

        :param username: Username to check
        :return: True if exists, False otherwise
        """
        query = "SELECT COUNT(*) as count FROM accounts WHERE Username = %s AND isDeleted = 0"
        result = self.execute_query(query, (username,), fetch_one=True)
        return result and result['count'] > 0

    def email_exists(self, email: str, exclude_account_id: int = None) -> bool:
        """
        Check if email already exists

        :param email: Email to check
        :param exclude_account_id: Exclude this ID (useful when editing own account)
        :return: True if exists, False otherwise
        """
        if exclude_account_id:
            query = """
                SELECT COUNT(*) as count FROM accounts
                WHERE Email = %s AND isDeleted = 0 AND AccountID != %s
            """
            result = self.execute_query(query, (email, exclude_account_id), fetch_one=True)
        else:
            query = "SELECT COUNT(*) as count FROM accounts WHERE Email = %s AND isDeleted = 0"
            result = self.execute_query(query, (email,), fetch_one=True)

        return result and result['count'] > 0


# ─── Legacy functions — kept for backward compatibility ──────────────────────

def create_connection():
    """Legacy function - use AccountRepository instead"""
    repo = AccountRepository()
    return repo.get_connection()


def register_user(username, password, role,
                  fullname=None, email=None, phone=None,
                  address=None, emergency_contact_name=None,
                  emergency_contact_phone=None):
    """Legacy function - use AccountRepository.register() instead"""
    repo = AccountRepository()
    return repo.register(
        username, password, role,
        fullname=fullname, email=email, phone=phone,
        address=address,
        emergency_contact_name=emergency_contact_name,
        emergency_contact_phone=emergency_contact_phone
    )


def login_user(username, password):
    """Legacy function - use AccountRepository.login() instead"""
    repo = AccountRepository()
    account = repo.login(username, password)
    if account:
        return account.to_dict()
    return None


def get_account_by_id(account_id):
    """Legacy function - use AccountRepository.get_by_id() instead"""
    repo = AccountRepository()
    account = repo.get_by_id(account_id)
    if account:
        return account.to_dict()   # ✅ returns full dict now (not just a tuple)
    return None


def update_account(account_id, username=None, password=None):
    """Legacy function - use AccountRepository.update() instead"""
    repo = AccountRepository()
    return repo.update(account_id, username, password)


def update_account_with_details(account_id, username=None, password=None,
                                 fullname=None, email=None, phone=None,
                                 address=None, emergency_contact=None,
                                 emergency_phone=None):
    """Legacy function - use AccountRepository.update_with_details() instead"""
    repo = AccountRepository()
    return repo.update_with_details(
        account_id,
        username=username,
        password=password,
        fullname=fullname,
        email=email,
        phone=phone,
        address=address,
        emergency_contact_name=emergency_contact,
        emergency_contact_phone=emergency_phone
    )


def delete_account(account_id):
    """Legacy function - use AccountRepository.delete() instead"""
    repo = AccountRepository()
    return repo.delete(account_id)


def fetch_accounts(role=None):
    """Legacy function - use AccountRepository.get_all() instead"""
    repo = AccountRepository()
    accounts = repo.get_all(role)
    return [a.to_dict() for a in accounts]   # ✅ returns full dicts now


def username_exists(username):
    """Legacy function - use AccountRepository.username_exists() instead"""
    repo = AccountRepository()
    return repo.username_exists(username)


def email_exists(email, exclude_account_id=None):
    """Legacy function - use AccountRepository.email_exists() instead"""
    repo = AccountRepository()
    return repo.email_exists(email, exclude_account_id=exclude_account_id)