"""
Car Entity - Represents a rental car
This is a DATA MODEL only - no database logic here
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Car:
    """
    Car data model
    Represents a vehicle in the rental system
    """
    car_id: Optional[int] = None
    brand: str = ""
    transmission: str = ""  # "Automatic", "Manual"
    fuel_type: str = ""  # "Diesel", "Gasoline", "Electric"
    ac: bool = False
    seats: int = 5
    luggage: int = 2
    fuel_efficiency: str = ""  # e.g., "15 km/L"
    price_per_day: float = 0.0
    availability: str = "available"  # "available", "rented", "maintenance", "removed"
    image: Optional[str] = None
    
    def is_available(self) -> bool:
        """Check if car is available for rental"""
        return self.availability == "available"
    
    def is_rented(self) -> bool:
        """Check if car is currently rented"""
        return self.availability == "rented"
    
    def is_in_maintenance(self) -> bool:
        """Check if car is in maintenance"""
        return self.availability == "maintenance"
    
    def is_removed(self) -> bool:
        """Check if car has been removed from service"""
        return self.availability == "removed"
    
    def has_ac(self) -> bool:
        """Check if car has air conditioning"""
        return self.ac
    
    def is_automatic(self) -> bool:
        """Check if car has automatic transmission"""
        return self.transmission.lower() == "automatic"
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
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
            'Availability': self.availability,
            'Image': self.image
        }
    
    @classmethod
    def from_db_row(cls, row: tuple):
        """
        Create Car instance from database row
        Expected format: (CarID, Brand, Transmission, FuelType, AC, Seats, 
                         Luggage, FuelEfficiency, PricePerDay, Availability, Image)
        """
        if not row:
            return None
        
        return cls(
            car_id=row[0],
            brand=row[1],
            transmission=row[2],
            fuel_type=row[3],
            ac=bool(row[4]),
            seats=row[5],
            luggage=row[6],
            fuel_efficiency=row[7],
            price_per_day=float(row[8]),
            availability=row[9],
            image=row[10] if len(row) > 10 else None
        )
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Car instance from dictionary"""
        # Handle AC conversion from string
        ac_value = data.get('AC', False)
        if isinstance(ac_value, str):
            ac_value = ac_value.lower() == 'yes'
        
        return cls(
            car_id=data.get('CarID'),
            brand=data.get('Brand', ''),
            transmission=data.get('Transmission', ''),
            fuel_type=data.get('FuelType', ''),
            ac=bool(ac_value),
            seats=int(data.get('Seats', 5)),
            luggage=int(data.get('Luggage', 2)),
            fuel_efficiency=data.get('FuelEfficiency', ''),
            price_per_day=float(data.get('PricePerDay', 0)),
            availability=data.get('Availability', 'available'),
            image=data.get('Image')
        )
    
    def __repr__(self):
        return f"Car(id={self.car_id}, brand='{self.brand}', status='{self.availability}')"
