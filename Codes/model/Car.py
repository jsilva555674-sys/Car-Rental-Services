class Car:

    def __init__(self, car_id=None, brand=None, transmission=None, 
                 fuel_type=None, ac=False, seats=None, luggage=None,
                 fuel_efficiency=None, price_per_day=None, 
                 availability='available', image=None):
        """
        Initialize a Car object
        
        Args:
            car_id (int): Unique identifier
            brand (str): Car brand/model name
            transmission (str): Transmission type (Automatic/Manual)
            fuel_type (str): Fuel type (Petrol/Diesel/Electric)
            ac (bool): Air conditioning available
            seats (int): Number of seats
            luggage (int): Luggage capacity
            fuel_efficiency (str): Fuel efficiency (e.g., "16-18km/L")
            price_per_day (float): Rental price per day
            availability (str): Status (available/rented/maintenance)
            image (str): Image filename
        """
        self.car_id = car_id
        self.brand = brand
        self.transmission = transmission
        self.fuel_type = fuel_type
        self.ac = ac
        self.seats = seats
        self.luggage = luggage
        self.fuel_efficiency = fuel_efficiency
        self.price_per_day = price_per_day
        self.availability = availability
        self.image = image
    
    def to_dict(self):
        """
        Convert to dictionary format
        
        Returns:
            dict: Dictionary representation of car data
        """
        return {
            'CarID': self.car_id,
            'Brand': self.brand,
            'Transmission': self.transmission,
            'FuelType': self.fuel_type,
            'AC': self.ac,
            'Seats': self.seats,
            'Luggage': self.luggage,
            'FuelEfficiency': self.fuel_efficiency,
            'PricePerDay': self.price_per_day,
            'availability': self.availability,
            'Image': self.image
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create Car object from dictionary
        
        Args:
            data (dict): Dictionary containing car data
            
        Returns:
            Car: New Car object
        """
        return cls(
            car_id=data.get('CarID'),
            brand=data.get('Brand'),
            transmission=data.get('Transmission'),
            fuel_type=data.get('FuelType'),
            ac=bool(data.get('AC', 0)),
            seats=data.get('Seats'),
            luggage=data.get('Luggage'),
            fuel_efficiency=data.get('FuelEfficiency'),
            price_per_day=float(data.get('PricePerDay', 0)),
            availability=data.get('availability', 'available'),
            image=data.get('Image')
        )
    
    def is_available(self):
        """Check if car is available for rental"""
        return self.availability == 'available'
    
    def is_rented(self):
        """Check if car is currently rented"""
        return self.availability == 'rented'
    
    def is_in_maintenance(self):
        """Check if car is in maintenance"""
        return self.availability == 'maintenance'
    
    def __repr__(self):
        """String representation for debugging"""
        return f"Car(id={self.car_id}, brand='{self.brand}', status='{self.availability}')"
    
    def __str__(self):
        """Human-readable string"""
        return f"{self.brand} - ₱{self.price_per_day}/day"
