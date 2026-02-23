"""
ServiceBooking Entity - Represents a service booking
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class ServiceBooking:
    """Service Booking data model"""
    booking_id: Optional[int] = None
    customer_id: Optional[int] = None
    car_id: Optional[int] = None
    service_id: Optional[int] = None
    booking_date: Optional[datetime] = None
    scheduled_date: Optional[datetime] = None
    completion_date: Optional[datetime] = None
    status: str = "pending"  # pending, in_progress, completed, cancelled
    total_cost: float = 0.0
    notes: str = ""
    
    def is_active(self) -> bool:
        """Check if booking is active"""
        return self.status in ["pending", "in_progress"]
    
    def is_completed(self) -> bool:
        """Check if booking is completed"""
        return self.status == "completed"
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'BookingID': self.booking_id,
            'CustomerID': self.customer_id,
            'CarID': self.car_id,
            'ServiceID': self.service_id,
            'BookingDate': self.booking_date,
            'ScheduledDate': self.scheduled_date,
            'CompletionDate': self.completion_date,
            'Status': self.status,
            'TotalCost': self.total_cost,
            'Notes': self.notes
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create from dictionary"""
        return cls(
            booking_id=data.get('BookingID'),
            customer_id=data.get('CustomerID'),
            car_id=data.get('CarID'),
            service_id=data.get('ServiceID'),
            booking_date=data.get('BookingDate'),
            scheduled_date=data.get('ScheduledDate'),
            completion_date=data.get('CompletionDate'),
            status=data.get('Status', 'pending'),
            total_cost=float(data.get('TotalCost', 0)),
            notes=data.get('Notes', '')
        )
    
    def __repr__(self):
        return f"ServiceBooking(id={self.booking_id}, customer={self.customer_id}, status='{self.status}')"
