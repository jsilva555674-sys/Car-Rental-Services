"""
Account Entity - Represents a user account
This is a DATA MODEL only - no database logic here
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Account:
    """
    Account data model
    Represents a user account in the system
    """
    account_id: Optional[int] = None
    username: str = ""
    password_hash: str = ""
    role: str = ""  # "Admin", "Staff", "Customer"
    is_deleted: bool = False

    # ── Full detail fields (added to match new DB columns) ──
    fullname: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None

    def is_admin(self) -> bool:
        """Check if account has admin role"""
        return self.role == "Admin"

    def is_staff(self) -> bool:
        """Check if account has staff role"""
        return self.role == "Staff"

    def is_customer(self) -> bool:
        """Check if account has customer role"""
        return self.role == "Customer"

    def is_active(self) -> bool:
        """Check if account is not deleted"""
        return not self.is_deleted

    def to_dict(self) -> dict:
        """Convert to dictionary for easy serialization"""
        return {
            'AccountID':              self.account_id,
            'Username':               self.username,
            'Role':                   self.role,
            'IsDeleted':              self.is_deleted,
            'FullName':               self.fullname or '',
            'Email':                  self.email or '',
            'Phone':                  self.phone or '',
            'Address':                self.address or '',
            'EmergencyContactName':   self.emergency_contact_name or '',
            'EmergencyContactPhone':  self.emergency_contact_phone or '',
        }

    @classmethod
    def from_db_row(cls, row: tuple):
        """
        Create Account instance from database row tuple
        Expected format: (AccountID, Username, Password, Role, IsDeleted)
        """
        if not row:
            return None

        return cls(
            account_id=row[0],
            username=row[1],
            password_hash=row[2],
            role=row[3],
            is_deleted=bool(row[4]) if len(row) > 4 else False
        )

    @classmethod
    def from_dict(cls, data: dict):
        """Create Account instance from dictionary"""
        return cls(
            account_id=data.get('AccountID'),
            username=data.get('Username', ''),
            password_hash=data.get('Password', ''),
            role=data.get('Role', ''),
            is_deleted=data.get('IsDeleted', False),
            fullname=data.get('FullName'),
            email=data.get('Email'),
            phone=data.get('Phone'),
            address=data.get('Address'),
            emergency_contact_name=data.get('EmergencyContactName'),
            emergency_contact_phone=data.get('EmergencyContactPhone'),
        )

    def __repr__(self):
        return f"Account(id={self.account_id}, username='{self.username}', role='{self.role}')"