class Customer:

    def __init__(self, customer_id=None, full_name=None, address=None,
                 phone_number=None, email=None, license_number=None):
        """
        Initialize a Customer object
        
        Args:
            customer_id (int): Unique identifier
            full_name (str): Customer's full name
            address (str): Customer's address
            phone_number (str): Customer's phone number
            email (str): Customer's email address
            license_number (str): Driver's license number
        """
        self.customer_id = customer_id
        self.full_name = full_name
        self.address = address
        self.phone_number = phone_number
        self.email = email
        self.license_number = license_number
    
    def to_dict(self):
        """
        Convert to dictionary format
        
        Returns:
            dict: Dictionary representation of customer data
        """
        return {
            'CustomerID': self.customer_id,
            'FullName': self.full_name,
            'Address': self.address,
            'PhoneNumber': self.phone_number,
            'Email': self.email,
            'LicenseNumber': self.license_number
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create Customer object from dictionary
        
        Args:
            data (dict): Dictionary containing customer data
            
        Returns:
            Customer: New Customer object
        """
        return cls(
            customer_id=data.get('CustomerID'),
            full_name=data.get('FullName'),
            address=data.get('Address'),
            phone_number=data.get('PhoneNumber'),
            email=data.get('Email'),
            license_number=data.get('LicenseNumber')
        )
    
    def __repr__(self):
        """String representation for debugging"""
        return f"Customer(id={self.customer_id}, name='{self.full_name}')"
    
    def __str__(self):
        """Human-readable string"""
        return f"{self.full_name} ({self.email})"
