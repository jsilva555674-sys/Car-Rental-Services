from datetime import date, datetime


class ServiceBooking:
    
    def __init__(self, booking_id=None, customer_id=None, service_id=None,
                 service_date=None, total_cost=None, status='pending',
                 processed_by=None, processed_date=None, booking_date=None):
        """
        Initialize a ServiceBooking object
        
        Args:
            booking_id (int): Unique identifier
            customer_id (int): ID of the customer booking the service
            service_id (int): ID of the service being booked
            service_date (date): Scheduled date for the service
            total_cost (float): Total cost of the service
            status (str): Booking status (pending/confirmed/completed/cancelled)
            processed_by (int): Staff ID who processed the booking
            processed_date (datetime): When it was processed
            booking_date (datetime): When the booking was created
        """
        self.booking_id = booking_id
        self.customer_id = customer_id
        self.service_id = service_id
        self.service_date = service_date
        self.total_cost = total_cost
        self.status = status
        self.processed_by = processed_by
        self.processed_date = processed_date
        self.booking_date = booking_date
    
    def to_dict(self):
        """
        Convert to dictionary format
        
        Returns:
            dict: Dictionary representation of service booking data
        """
        return {
            'BookingID': self.booking_id,
            'CustomerID': self.customer_id,
            'ServiceID': self.service_id,
            'ServiceDate': self.service_date,
            'TotalCost': self.total_cost,
            'Status': self.status,
            'ProcessedBy': self.processed_by,
            'ProcessedDate': self.processed_date,
            'BookingDate': self.booking_date
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create ServiceBooking object from dictionary
        
        Args:
            data (dict): Dictionary containing service booking data
            
        Returns:
            ServiceBooking: New ServiceBooking object
        """
        return cls(
            booking_id=data.get('BookingID'),
            customer_id=data.get('CustomerID'),
            service_id=data.get('ServiceID'),
            service_date=data.get('ServiceDate'),
            total_cost=float(data.get('TotalCost', 0)),
            status=data.get('Status', 'pending'),
            processed_by=data.get('ProcessedBy'),
            processed_date=data.get('ProcessedDate'),
            booking_date=data.get('BookingDate')
        )
    
    def is_pending(self):
        """Check if booking is pending approval"""
        return self.status == 'pending'
    
    def is_confirmed(self):
        """Check if booking is confirmed"""
        return self.status == 'confirmed'
    
    def is_completed(self):
        """Check if booking is completed"""
        return self.status == 'completed'
    
    def is_cancelled(self):
        """Check if booking is cancelled"""
        return self.status == 'cancelled'
    
    def __repr__(self):
        """String representation for debugging"""
        return f"ServiceBooking(id={self.booking_id}, customer={self.customer_id}, status='{self.status}')"
    
    def __str__(self):
        """Human-readable string"""
        return f"Service Booking #{self.booking_id} - {self.status}"
