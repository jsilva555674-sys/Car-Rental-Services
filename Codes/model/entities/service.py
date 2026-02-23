"""
Service Entity - Represents a car service/maintenance
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Service:
    """Service data model"""
    service_id: Optional[int] = None
    service_name: str = ""
    description: str = ""
    price: float = 0.0
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'ServiceID': self.service_id,
            'ServiceName': self.service_name,
            'Description': self.description,
            'Price': self.price
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create from dictionary"""
        return cls(
            service_id=data.get('ServiceID'),
            service_name=data.get('ServiceName', ''),
            description=data.get('Description', ''),
            price=float(data.get('Price', 0))
        )
    
    def __repr__(self):
        return f"Service(id={self.service_id}, name='{self.service_name}', price={self.price})"
