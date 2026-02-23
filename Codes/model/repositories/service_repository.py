"""
Service Repository - All database operations for services
Migrated from Codes/model/database/service.py
"""
from typing import Optional, List
from Codes.model.repositories.base_repository import BaseRepository
from Codes.model.entities.service import Service


class ServiceRepository(BaseRepository):
    """Repository for Service database operations"""
    
    def create(self, service: Service) -> Optional[int]:
        """Create a new service"""
        query = """
            INSERT INTO services (ServiceName, Description, Price)
            VALUES (%s, %s, %s)
        """
        last_id, rowcount = self.execute_query_simple(query, (
            service.service_name,
            service.description,
            service.price
        ))
        
        if last_id:
            print(f"✅ Service '{service.service_name}' created! ID: {last_id}")
        return last_id
    
    def get_by_id(self, service_id: int) -> Optional[Service]:
        """Get service by ID"""
        query = "SELECT * FROM services WHERE ServiceID = %s"
        result = self.execute_query(query, (service_id,), fetch_one=True)
        
        if result:
            return Service.from_dict(result)
        return None
    
    def get_all(self) -> List[Service]:
        """Get all services"""
        query = "SELECT * FROM services"
        results = self.execute_query(query, fetch_all=True)
        
        if not results:
            return []
        
        return [Service.from_dict(row) for row in results]
    
    def update(self, service: Service) -> bool:
        """Update service information"""
        query = """
            UPDATE services 
            SET ServiceName = %s, Description = %s, Price = %s
            WHERE ServiceID = %s
        """
        _, rowcount = self.execute_query_simple(query, (
            service.service_name,
            service.description,
            service.price,
            service.service_id
        ))
        
        if rowcount and rowcount > 0:
            print(f"✅ Service {service.service_id} updated")
            return True
        return False
    
    def delete(self, service_id: int) -> bool:
        """Delete service"""
        query = "DELETE FROM services WHERE ServiceID = %s"
        _, rowcount = self.execute_query_simple(query, (service_id,))
        
        if rowcount and rowcount > 0:
            print(f"✅ Service {service_id} deleted")
            return True
        return False


# Legacy functions for backward compatibility
def create_connection():
    repo = ServiceRepository()
    return repo.get_connection()

def fetch_services_for_customer():
    repo = ServiceRepository()
    services = repo.get_all()
    return [s.to_dict() for s in services]

def get_service_details(service_id):
    repo = ServiceRepository()
    service = repo.get_by_id(service_id)
    return service.to_dict() if service else None

def add_service(service_type, description, cost):
    repo = ServiceRepository()
    service = Service(
        service_name=service_type,
        description=description,
        price=cost
    )
    return repo.create(service)

def update_service(service_id, service_type, description, cost):
    repo = ServiceRepository()
    service = Service(
        service_id=service_id,
        service_name=service_type,
        description=description,
        price=cost
    )
    return repo.update(service)

def delete_service(service_id):
    repo = ServiceRepository()
    return repo.delete(service_id)
