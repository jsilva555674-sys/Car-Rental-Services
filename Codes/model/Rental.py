from datetime import date


class Rental:

    def __init__(self, rental_id=None, customer_id=None, car_id=None,
                 date_rented=None, due_date=None, date_returned=None,
                 total_price=None, status='pending', processed_by=None,
                 processed_date=None):
        """
        Initialize a Rental object
        
        Args:
            rental_id (int): Unique identifier
            customer_id (int): ID of the customer renting
            car_id (int): ID of the car being rented
            date_rented (date): Date when rental started
            due_date (date): Date when car should be returned
            date_returned (date): Actual date car was returned
            total_price (float): Total rental cost
            status (str): Rental status (pending/renting/returned/cancelled)
            processed_by (int): Staff ID who processed the rental
            processed_date (datetime): When it was processed
        """
        self.rental_id = rental_id
        self.customer_id = customer_id
        self.car_id = car_id
        self.date_rented = date_rented
        self.due_date = due_date
        self.date_returned = date_returned
        self.total_price = total_price
        self.status = status
        self.processed_by = processed_by
        self.processed_date = processed_date
    
    def to_dict(self):
        """
        Convert to dictionary format
        
        Returns:
            dict: Dictionary representation of rental data
        """
        return {
            'RentalID': self.rental_id,
            'CustomerID': self.customer_id,
            'CarID': self.car_id,
            'DateRented': self.date_rented,
            'DueDate': self.due_date,
            'DateReturned': self.date_returned,
            'TotalPrice': self.total_price,
            'Status': self.status,
            'ProcessedBy': self.processed_by,
            'ProcessedDate': self.processed_date
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create Rental object from dictionary
        
        Args:
            data (dict): Dictionary containing rental data
            
        Returns:
            Rental: New Rental object
        """
        return cls(
            rental_id=data.get('RentalID'),
            customer_id=data.get('CustomerID'),
            car_id=data.get('CarID'),
            date_rented=data.get('DateRented'),
            due_date=data.get('DueDate'),
            date_returned=data.get('DateReturned'),
            total_price=float(data.get('TotalPrice', 0)),
            status=data.get('Status', 'pending'),
            processed_by=data.get('ProcessedBy'),
            processed_date=data.get('ProcessedDate')
        )
    
    def is_pending(self):
        """Check if rental is pending approval"""
        return self.status == 'pending'
    
    def is_active(self):
        """Check if rental is currently active"""
        return self.status == 'renting'
    
    def is_completed(self):
        """Check if rental is completed"""
        return self.status == 'returned'
    
    def is_overdue(self):
        """Check if rental is overdue (past due date and not returned)"""
        if self.status == 'renting' and self.due_date:
            from datetime import date
            return date.today() > self.due_date
        return False
    
    def __repr__(self):
        """String representation for debugging"""
        return f"Rental(id={self.rental_id}, customer={self.customer_id}, car={self.car_id}, status='{self.status}')"
    
    def __str__(self):
        """Human-readable string"""
        return f"Rental #{self.rental_id} - {self.status}"
