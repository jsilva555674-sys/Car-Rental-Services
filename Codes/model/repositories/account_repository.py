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
    
    def register(self, username: str, password: str, role: str = "Customer") -> bool:
        """
        Register a new user account
        
        :param username: Username
        :param password: Plain text password (will be hashed)
        :param role: User role (Admin, Staff, Customer)
        :return: True if successful, False otherwise
        """
        try:
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            
            query = """
                INSERT INTO accounts (Username, Password, role, isDeleted) 
                VALUES (%s, %s, %s, 0)
            """
            
            last_id, rowcount = self.execute_query_simple(
                query, 
                (username, hashed_password, role)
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
        Get account by ID
        
        :param account_id: Account ID
        :return: Account object or None
        """
        query = """
            SELECT AccountID, Username, Password, Role, isDeleted 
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
                is_deleted=bool(result['isDeleted'])
            )
        
        return None
    
    def update(self, account_id: int, username: str = None, password: str = None) -> bool:
        """
        Update account information
        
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
                SELECT AccountID, Username, Password, Role, isDeleted 
                FROM accounts 
                WHERE Role = %s AND isDeleted = 0
            """
            results = self.execute_query(query, (role,), fetch_all=True)
        else:
            query = """
                SELECT AccountID, Username, Password, Role, isDeleted 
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
                is_deleted=bool(row['isDeleted'])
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


# For backward compatibility with old code structure
def create_connection():
    """Legacy function - use AccountRepository instead"""
    repo = AccountRepository()
    return repo.get_connection()


def register_user(username, password, role):
    """Legacy function - use AccountRepository.register() instead"""
    repo = AccountRepository()
    return repo.register(username, password, role)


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
        return (account.account_id, account.username, account.role)
    return None


def update_account(account_id, username=None, password=None):
    """Legacy function - use AccountRepository.update() instead"""
    repo = AccountRepository()
    return repo.update(account_id, username, password)


def delete_account(account_id):
    """Legacy function - use AccountRepository.delete() instead"""
    repo = AccountRepository()
    return repo.delete(account_id)


def fetch_accounts(role=None):
    """Legacy function - use AccountRepository.get_all() instead"""
    repo = AccountRepository()
    accounts = repo.get_all(role)
    # Convert to tuple format for backward compatibility
    return [(a.account_id, a.username, a.role) for a in accounts]
