"""
Rental Entity - Represents a car rental
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Rental:
    """Rental data model"""
    rental_id: Optional[int] = None
    customer_id: Optional[int] = None
    car_id: Optional[int] = None
    date_rented: Optional[datetime] = None
    due_date: Optional[datetime] = None
    date_returned: Optional[datetime] = None
    total_price: float = 0.0
    status: str = "pending"  # pending, renting, returned, cancelled
    
    def is_active(self) -> bool:
        """Check if rental is currently active"""
        return self.status in ["pending", "renting"]
    
    def is_overdue(self) -> bool:
        """Check if rental is overdue"""
        if self.status == "renting" and self.due_date:
            return datetime.now() > self.due_date
        return False
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'RentalID': self.rental_id,
            'CustomerID': self.customer_id,
            'CarID': self.car_id,
            'DateRented': self.date_rented,
            'DueDate': self.due_date,
            'DateReturned': self.date_returned,
            'TotalPrice': self.total_price,
            'Status': self.status
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create from dictionary"""
        return cls(
            rental_id=data.get('RentalID'),
            customer_id=data.get('CustomerID'),
            car_id=data.get('CarID'),
            date_rented=data.get('DateRented'),
            due_date=data.get('DueDate'),
            date_returned=data.get('DateReturned'),
            total_price=float(data.get('TotalPrice', 0)),
            status=data.get('Status', 'pending')
        )
    
    def __repr__(self):
        return f"Rental(id={self.rental_id}, customer={self.customer_id}, car={self.car_id}, status='{self.status}')"
