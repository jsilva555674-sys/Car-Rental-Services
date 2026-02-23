"""
Customer Entity - Represents a customer
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Customer:
    """Customer data model"""
    customer_id: Optional[int] = None
    full_name: str = ""
    address: str = ""
    phone_number: str = ""
    email: str = ""
    license_number: str = ""
    account_id: Optional[int] = None
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'CustomerID': self.customer_id,
            'FullName': self.full_name,
            'Address': self.address,
            'PhoneNumber': self.phone_number,
            'Email': self.email,
            'LicenseNumber': self.license_number,
            'AccountID': self.account_id
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create from dictionary"""
        return cls(
            customer_id=data.get('CustomerID'),
            full_name=data.get('FullName', ''),
            address=data.get('Address', ''),
            phone_number=data.get('PhoneNumber', ''),
            email=data.get('Email', ''),
            license_number=data.get('LicenseNumber', ''),
            account_id=data.get('AccountID')
        )
    
    def __repr__(self):
        return f"Customer(id={self.customer_id}, name='{self.full_name}')"
