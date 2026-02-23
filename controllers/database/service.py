"""
Service Repository - All database operations for services
COMPLETELY FIXED:
- Added proper imports
- Fixed column names to match database (ServiceType, Cost)
- Fixed fetch_services_for_customer() to work properly
- Fixed register_service function accessibility
"""
from typing import Optional, List
from Codes.model.repositories.base_repository import BaseRepository
from Codes.model.entities.service import Service
import mysql.connector
from mysql.connector import Error


class ServiceRepository(BaseRepository):
    """Repository for Service database operations"""

    def create(self, service: Service) -> Optional[int]:
        """Create a new service"""
        # FIXED: Changed ServiceName -> ServiceType, Price -> Cost
        query = """
            INSERT INTO service (ServiceType, Description, Cost)
            VALUES (%s, %s, %s)
        """
        last_id, rowcount = self.execute_query_simple(query, (
            service.service_name,  # Maps to ServiceType
            service.description,
            service.price  # Maps to Cost
        ))

        if last_id:
            print(f"✅ Service '{service.service_name}' created! ID: {last_id}")
        return last_id

    def get_by_id(self, service_id: int) -> Optional[Service]:
        """Get service by ID"""
        query = "SELECT * FROM service WHERE ServiceID = %s"
        result = self.execute_query(query, (service_id,), fetch_one=True)

        if result:
            return Service.from_dict(result)
        return None

    def get_all(self) -> List[Service]:
        """Get all services"""
        query = "SELECT * FROM service"
        results = self.execute_query(query, fetch_all=True)

        if not results:
            return []

        return [Service.from_dict(row) for row in results]

    def update(self, service: Service) -> bool:
        """Update service information"""
        # FIXED: Changed ServiceName -> ServiceType, Price -> Cost
        query = """
            UPDATE service 
            SET ServiceType = %s, Description = %s, Cost = %s
            WHERE ServiceID = %s
        """
        _, rowcount = self.execute_query_simple(query, (
            service.service_name,  # Maps to ServiceType
            service.description,
            service.price,  # Maps to Cost
            service.service_id
        ))

        if rowcount and rowcount > 0:
            print(f"✅ Service {service.service_id} updated")
            return True
        return False

    def delete(self, service_id: int) -> bool:
        """Delete service"""
        query = "DELETE FROM service WHERE ServiceID = %s"
        _, rowcount = self.execute_query_simple(query, (service_id,))

        if rowcount and rowcount > 0:
            print(f"✅ Service {service_id} deleted")
            return True
        return False


# Legacy functions for backward compatibility
def create_connection():
    repo = ServiceRepository()
    return repo.get_connection()


def get_db_connection():
    """Create and return database connection"""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='silvacrs',
            user='root',
            password=''
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None


def fetch_services_for_customer():
    """
    Fetch all available services from the database
    Returns: List of tuples (ServiceID, ServiceType, Description, Cost)

    FIXED: Now uses ServiceRepository and correct column names
    """
    try:
        # Use the repository to fetch services
        repo = ServiceRepository()

        # Query for services with the correct column names
        query = """
            SELECT ServiceID, ServiceType, Description, Cost
            FROM service
            ORDER BY ServiceID
        """

        # Execute query and fetch all results
        results = repo.execute_query(query, fetch_all=True)

        if not results:
            print("⚠️ fetch_services_for_customer: No services found in database")
            return []

        # Convert dict results to tuples for backward compatibility
        services = []
        for row in results:
            service_tuple = (
                row['ServiceID'],
                row['ServiceType'],
                row['Description'],
                row['Cost']
            )
            services.append(service_tuple)

        print(f"✅ fetch_services_for_customer: Retrieved {len(services)} services")

        # Debug: Print first service
        if services:
            print(f"   First service: ID={services[0][0]}, Type={services[0][1]}, Cost=₱{services[0][3]}")

        return services

    except Exception as e:
        print(f"❌ fetch_services_for_customer ERROR: {e}")
        import traceback
        traceback.print_exc()
        return []


def get_service_details(service_id):
    """
    Get detailed information about a specific service
    Returns: Dictionary with service details

    FIXED: Uses correct column names
    """
    try:
        repo = ServiceRepository()

        # Query for specific service with correct column names
        query = """
            SELECT ServiceID, ServiceType, Description, Cost
            FROM service
            WHERE ServiceID = %s
        """

        result = repo.execute_query(query, (service_id,), fetch_one=True)

        if result:
            # Return as dictionary for compatibility
            service_data = {
                'ServiceID': result['ServiceID'],
                'ServiceType': result['ServiceType'],
                'Description': result['Description'],
                'Cost': result['Cost']
            }
            print(f"✅ Found service: {service_data['ServiceType']}")
            return service_data
        else:
            print(f"❌ Service with ID {service_id} not found")
            return None

    except Exception as e:
        print(f"❌ Error in get_service_details: {e}")
        import traceback
        traceback.print_exc()
        return None


def add_service(service_type, description, cost):
    """Add a new service"""
    repo = ServiceRepository()
    service = Service(
        service_name=service_type,
        description=description,
        price=cost
    )
    return repo.create(service)


def update_service(service_id, service_type, description, cost):
    """Update an existing service"""
    repo = ServiceRepository()
    service = Service(
        service_id=service_id,
        service_name=service_type,
        description=description,
        price=cost
    )
    return repo.update(service)


def delete_service(service_id):
    """Delete a service"""
    repo = ServiceRepository()
    return repo.delete(service_id)


def get_all_services():
    """
    Get all services as a list of dictionaries
    Alternative to fetch_services_for_customer()
    """
    try:
        repo = ServiceRepository()
        query = """
            SELECT ServiceID, ServiceType, Description, Cost
            FROM service
            ORDER BY ServiceType
        """

        results = repo.execute_query(query, fetch_all=True)

        if not results:
            print("⚠️ get_all_services: No services found")
            return []

        print(f"✅ get_all_services: Retrieved {len(results)} services")
        return results

    except Exception as e:
        print(f"❌ Error in get_all_services: {e}")
        import traceback
        traceback.print_exc()
        return []


def insert_service(service_type, description, cost):
    """
    Insert a new service into the database

    Args:
        service_type (str): Type/name of the service
        description (str): Detailed description of the service
        cost (float): Cost of the service

    Returns:
        bool: True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        query = """
            INSERT INTO service (ServiceType, Description, Cost)
            VALUES (%s, %s, %s)
        """
        cursor.execute(query, (service_type, description, cost))
        connection.commit()
        print(f"✅ Service '{service_type}' registered successfully with ID: {cursor.lastrowid}")
        return True
    except Error as e:
        print(f"❌ Error inserting service: {e}")
        return False
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def get_service_by_id(service_id):
    """
    Get service details by ID

    Args:
        service_id (int): Service ID

    Returns:
        dict: Service data or None
    """
    connection = get_db_connection()
    if not connection:
        return None

    try:
        cursor = connection.cursor(dictionary=True)
        query = """
            SELECT ServiceID, ServiceType, Description, Cost
            FROM service
            WHERE ServiceID = %s
        """
        cursor.execute(query, (service_id,))
        service = cursor.fetchone()
        return service
    except Error as e:
        print(f"❌ Error fetching service: {e}")
        return None
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def search_services(search_term):
    """
    Search services by type or description

    Args:
        search_term (str): Search keyword

    Returns:
        list: List of matching services
    """
    connection = get_db_connection()
    if not connection:
        return []

    try:
        cursor = connection.cursor()
        query = """
            SELECT ServiceID, ServiceType, Description, Cost
            FROM service
            WHERE ServiceType LIKE %s OR Description LIKE %s
            ORDER BY ServiceType
        """
        search_pattern = f"%{search_term}%"
        cursor.execute(query, (search_pattern, search_pattern))
        services = cursor.fetchall()
        return services
    except Error as e:
        print(f"❌ Error searching services: {e}")
        return []
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def register_service(service_name, description, price, duration=None):
    """
    Register a new service in the database
    This function is called by the RegisterServiceGui

    Args:
        service_name (str): Name/type of the service
        description (str): Service description
        price (float): Service price/cost
        duration (str): Estimated duration (optional, not stored in DB)

    Returns:
        bool: True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        query = """
            INSERT INTO service (ServiceType, Description, Cost)
            VALUES (%s, %s, %s)
        """
        cursor.execute(query, (service_name, description, price))
        connection.commit()
        print(f"✅ Service '{service_name}' registered successfully with ID: {cursor.lastrowid}")
        return True
    except Error as e:
        print(f"❌ Error registering service: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


# For testing
if __name__ == "__main__":
    print("="*60)
    print("Testing service.py functions...")
    print("="*60)

    print("\n1. Testing fetch_services_for_customer():")
    services = fetch_services_for_customer()
    print(f"   Retrieved {len(services)} services")
    if services:
        for i, svc in enumerate(services[:3]):
            print(f"   {i+1}. ID={svc[0]}, Type='{svc[1]}', Cost=₱{svc[3]}")

    print("\n2. Testing get_service_details(1):")
    details = get_service_details(1)
    if details:
        print(f"   Service: {details['ServiceType']}")
        print(f"   Description: {details['Description'][:50]}...")
        print(f"   Cost: ₱{details['Cost']}")

    print("\n3. Testing get_all_services():")
    all_services = get_all_services()
    print(f"   Retrieved {len(all_services)} services")

    print("\n" + "="*60)