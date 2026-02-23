"""
Customer Repository - All database operations for customers
Migrated from Codes/model/database/customer.py
"""
from typing import Optional, List
import re
from Codes.model.repositories.base_repository import BaseRepository
from Codes.model.entities.customer import Customer


class CustomerRepository(BaseRepository):
    """Repository for Customer database operations"""
    
    def register(self, customer: Customer) -> Optional[int]:
        """Register a new customer"""
        query = """
            INSERT INTO customer 
            (FullName, Address, PhoneNumber, Email, LicenseNumber, AccountID) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        last_id, rowcount = self.execute_query_simple(query, (
            customer.full_name,
            customer.address,
            customer.phone_number,
            customer.email,
            customer.license_number,
            customer.account_id
        ))
        
        if last_id:
            print(f"✅ Customer '{customer.full_name}' registered! ID: {last_id}")
        return last_id
    
    def get_by_id(self, customer_id: int) -> Optional[Customer]:
        """Get customer by ID"""
        query = "SELECT * FROM customer WHERE CustomerID = %s"
        result = self.execute_query(query, (customer_id,), fetch_one=True)
        
        if result:
            return Customer(
                customer_id=result['CustomerID'],
                full_name=result['FullName'],
                address=result['Address'],
                phone_number=result['PhoneNumber'],
                email=result['Email'],
                license_number=result['LicenseNumber'],
                account_id=result.get('AccountID')
            )
        return None
    
    def get_by_license(self, license_number: str) -> Optional[Customer]:
        """Get customer by license number"""
        query = "SELECT * FROM customer WHERE LicenseNumber = %s"
        result = self.execute_query(query, (license_number,), fetch_one=True)
        
        if result:
            return Customer.from_dict(result)
        return None
    
    def get_by_email(self, email: str) -> Optional[Customer]:
        """Get customer by email"""
        query = "SELECT * FROM customer WHERE Email = %s"
        result = self.execute_query(query, (email,), fetch_one=True)
        
        if result:
            return Customer.from_dict(result)
        return None
    
    def update(self, customer: Customer) -> bool:
        """Update customer information"""
        update_fields = []
        values = []
        
        if customer.full_name:
            update_fields.append("FullName = %s")
            values.append(customer.full_name)
        if customer.address:
            update_fields.append("Address = %s")
            values.append(customer.address)
        if customer.phone_number:
            update_fields.append("PhoneNumber = %s")
            values.append(customer.phone_number)
        if customer.email:
            update_fields.append("Email = %s")
            values.append(customer.email)
        if customer.license_number:
            update_fields.append("LicenseNumber = %s")
            values.append(customer.license_number)
        
        if not update_fields:
            return False
        
        values.append(customer.customer_id)
        query = f"UPDATE customer SET {', '.join(update_fields)} WHERE CustomerID = %s"
        
        _, rowcount = self.execute_query_simple(query, tuple(values))
        return rowcount and rowcount > 0
    
    def delete(self, customer_id: int) -> bool:
        """Delete customer"""
        query = "DELETE FROM customer WHERE CustomerID = %s"
        _, rowcount = self.execute_query_simple(query, (customer_id,))
        return rowcount and rowcount > 0
    
    def get_all(self) -> List[Customer]:
        """Get all customers"""
        query = "SELECT * FROM customer"
        results = self.execute_query(query, fetch_all=True)
        
        if not results:
            return []
        
        return [Customer.from_dict(row) for row in results]
    
    def exists(self, email: str = None, license_number: str = None) -> bool:
        """Check if customer exists by email or license"""
        if email:
            query = "SELECT COUNT(*) as count FROM customer WHERE Email = %s"
            result = self.execute_query(query, (email,), fetch_one=True)
        elif license_number:
            query = "SELECT COUNT(*) as count FROM customer WHERE LicenseNumber = %s"
            result = self.execute_query(query, (license_number,), fetch_one=True)
        else:
            return False
        
        return result and result['count'] > 0
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone format"""
        pattern = r'^\+?1?\d{9,15}$'
        return re.match(pattern, phone) is not None


# Legacy functions for backward compatibility
def create_connection():
    repo = CustomerRepository()
    return repo.get_connection()

def register_customer(full_name, address, phone_number, email, license_number):
    repo = CustomerRepository()
    customer = Customer(
        full_name=full_name,
        address=address,
        phone_number=phone_number,
        email=email,
        license_number=license_number
    )
    return repo.register(customer)

def get_customer_by_id(customer_id):
    repo = CustomerRepository()
    customer = repo.get_by_id(customer_id)
    return customer.to_dict() if customer else None

def get_customer_by_license(license_number):
    repo = CustomerRepository()
    customer = repo.get_by_license(license_number)
    return customer.to_dict() if customer else None

def get_customer_by_email(email):
    repo = CustomerRepository()
    customer = repo.get_by_email(email)
    return customer.to_dict() if customer else None

def update_customer(customer_id, full_name=None, address=None, phone_number=None, email=None, license_number=None):
    repo = CustomerRepository()
    customer = Customer(
        customer_id=customer_id,
        full_name=full_name or "",
        address=address or "",
        phone_number=phone_number or "",
        email=email or "",
        license_number=license_number or ""
    )
    return repo.update(customer)

def delete_customer(customer_id):
    repo = CustomerRepository()
    return repo.delete(customer_id)

def fetch_all_customers():
    repo = CustomerRepository()
    customers = repo.get_all()
    return [c.to_dict() for c in customers]

def customer_exists(email=None, license_number=None):
    repo = CustomerRepository()
    return repo.exists(email, license_number)

def validate_email(email):
    return CustomerRepository.validate_email(email)

def validate_phone(phone):
    return CustomerRepository.validate_phone(phone)
