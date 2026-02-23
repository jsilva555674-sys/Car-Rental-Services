"""
Customer Database Operations
FIXED: customer_exists now returns proper dictionary format
"""
from Codes.model.repositories.base_repository import BaseRepository


class CustomerRepository(BaseRepository):
    """Repository for Customer database operations"""

    def get_by_id(self, customer_id):
        """Get customer by ID"""
        query = "SELECT * FROM customer WHERE CustomerID = %s"
        result = self.execute_query(query, (customer_id,), fetch_one=True)
        return result

    def get_by_license(self, license_number):
        """Get customer by license number"""
        query = "SELECT * FROM customer WHERE LicenseNumber = %s"
        result = self.execute_query(query, (license_number,), fetch_one=True)
        return result

    def get_by_email(self, email):
        """Get customer by email"""
        query = "SELECT * FROM customer WHERE Email = %s"
        result = self.execute_query(query, (email,), fetch_one=True)
        return result

    def create(self, full_name, address, phone_number, email, license_number):
        """Create a new customer"""
        query = """
            INSERT INTO customer (FullName, Address, PhoneNumber, Email, LicenseNumber)
            VALUES (%s, %s, %s, %s, %s)
        """
        last_id, rowcount = self.execute_query_simple(query, (
            full_name,
            address,
            phone_number,
            email,
            license_number
        ))

        if last_id:
            print(f"✅ Customer '{full_name}' created! ID: {last_id}")
        return last_id


# Legacy functions for backward compatibility

def customer_exists(license_number=None, email=None):
    """
    Check if a customer exists by license number or email

    Returns:
        dict: {
            "exists": bool,
            "customer": dict or None
        }

    FIXED: Now returns proper dictionary format instead of just bool
    """
    try:
        repo = CustomerRepository()

        customer = None
        if license_number:
            customer = repo.get_by_license(license_number)
        elif email:
            customer = repo.get_by_email(email)

        if customer:
            return {
                "exists": True,
                "customer": customer
            }
        else:
            return {
                "exists": False,
                "customer": None
            }

    except Exception as e:
        print(f"❌ Error in customer_exists: {e}")
        import traceback
        traceback.print_exc()
        return {
            "exists": False,
            "customer": None
        }


def register_customer(full_name, address, phone_number, email, license_number):
    """
    Register a new customer

    Returns:
        int: Customer ID if successful, None if failed
    """
    try:
        repo = CustomerRepository()
        customer_id = repo.create(
            full_name=full_name,
            address=address,
            phone_number=phone_number,
            email=email,
            license_number=license_number
        )

        if customer_id:
            print(f"✅ Customer registered successfully with ID: {customer_id}")
        return customer_id

    except Exception as e:
        print(f"❌ Error registering customer: {e}")
        import traceback
        traceback.print_exc()
        return None


def get_customer_by_id(customer_id):
    """Get customer details by ID"""
    try:
        repo = CustomerRepository()
        customer = repo.get_by_id(customer_id)
        return customer
    except Exception as e:
        print(f"❌ Error getting customer: {e}")
        return None


def get_customer_by_license(license_number):
    """Get customer details by license number"""
    try:
        repo = CustomerRepository()
        customer = repo.get_by_license(license_number)
        return customer
    except Exception as e:
        print(f"❌ Error getting customer: {e}")
        return None


def get_all_customers():
    """Get all customers"""
    try:
        repo = CustomerRepository()
        query = "SELECT * FROM customer ORDER BY FullName"
        results = repo.execute_query(query, fetch_all=True)
        return results if results else []
    except Exception as e:
        print(f"❌ Error getting customers: {e}")
        return []


# For testing
if __name__ == "__main__":
    print("="*60)
    print("Testing customer.py functions...")
    print("="*60)

    print("\n1. Testing customer_exists (license):")
    result = customer_exists(license_number="N01-23-123456")
    print(f"   Exists: {result['exists']}")
    if result['exists']:
        print(f"   Customer: {result['customer']['FullName']}")

    print("\n2. Testing customer_exists (email):")
    result = customer_exists(email="juandelacruz@email.com")
    print(f"   Exists: {result['exists']}")
    if result['exists']:
        print(f"   Customer: {result['customer']['FullName']}")

    print("\n3. Testing customer_exists (not found):")
    result = customer_exists(license_number="XXX-00-000000")
    print(f"   Exists: {result['exists']}")
    print(f"   Customer: {result['customer']}")

    print("\n" + "="*60)