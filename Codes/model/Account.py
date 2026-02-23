"""
Account Entity
Represents a user account record from the database.
Place this file at: Codes/model/entities/account.py
"""


class Account:
    def __init__(self,
                 account_id: int,
                 username: str,
                 password_hash: str,
                 role: str,
                 is_deleted: bool = False,
                 # ── New full-detail fields (all optional / default None) ──
                 fullname: str = None,
                 email: str = None,
                 phone: str = None,
                 address: str = None,
                 emergency_contact_name: str = None,
                 emergency_contact_phone: str = None):
        """
        Initialize an Account entity.

        :param account_id:               Primary key from DB
        :param username:                 Login username
        :param password_hash:            SHA-256 hashed password
        :param role:                     'Admin' | 'Staff' | 'Customer'
        :param is_deleted:               Soft-delete flag
        :param fullname:                 Full legal name (nullable)
        :param email:                    Email address (nullable)
        :param phone:                    Phone number (nullable)
        :param address:                  Physical address (nullable)
        :param emergency_contact_name:   Emergency contact full name (nullable)
        :param emergency_contact_phone:  Emergency contact phone (nullable)
        """
        self.account_id              = account_id
        self.username                = username
        self.password_hash           = password_hash
        self.role                    = role
        self.is_deleted              = is_deleted
        self.fullname                = fullname
        self.email                   = email
        self.phone                   = phone
        self.address                 = address
        self.emergency_contact_name  = emergency_contact_name
        self.emergency_contact_phone = emergency_contact_phone

    def to_dict(self) -> dict:
        """
        Convert Account to a dictionary.
        Keys match the column names used in the controllers and views.
        """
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

    def __repr__(self):
        return (
            f"Account(id={self.account_id}, username='{self.username}', "
            f"role='{self.role}', deleted={self.is_deleted})"
        )