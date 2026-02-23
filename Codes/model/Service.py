class Service:
    
    def __init__(self, service_id=None, service_type=None, 
                 description=None, cost=None):
        """
        Initialize a Service object
        
        Args:
            service_id (int): Unique identifier
            service_type (str): Type/name of the service
            description (str): Detailed description of the service
            cost (float): Cost of the service
        """
        self.service_id = service_id
        self.service_type = service_type
        self.description = description
        self.cost = cost
    
    def to_dict(self):
        """
        Convert to dictionary format
        
        Returns:
            dict: Dictionary representation of service data
        """
        return {
            'ServiceID': self.service_id,
            'ServiceType': self.service_type,
            'Description': self.description,
            'Cost': self.cost
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create Service object from dictionary
        
        Args:
            data (dict): Dictionary containing service data
            
        Returns:
            Service: New Service object
        """
        return cls(
            service_id=data.get('ServiceID'),
            service_type=data.get('ServiceType'),
            description=data.get('Description'),
            cost=float(data.get('Cost', 0))
        )
    
    def __repr__(self):
        """String representation for debugging"""
        return f"Service(id={self.service_id}, type='{self.service_type}')"
    
    def __str__(self):
        """Human-readable string"""
        return f"{self.service_type} - ₱{self.cost}"
