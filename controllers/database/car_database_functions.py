"""
car_database_functions.py
Database functions for car management (CRUD operations)
Add these functions to your existing car.py controller
"""
import mysql.connector
from mysql.connector import Error


def get_db_connection():
    """Create and return database connection"""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='your_database_name',  # UPDATE THIS
            user='your_username',           # UPDATE THIS
            password='your_password'        # UPDATE THIS
        )
        return connection
    except Error as e:
        print(f"Error connecting to database: {e}")
        return None


def get_car_by_id(car_id):
    """
    Get car details by CarID
    Returns: Dictionary with car data or None if not found
    """
    connection = get_db_connection()
    if not connection:
        return None

    try:
        cursor = connection.cursor(dictionary=True)
        query = """
            SELECT CarID, Brand, Transmission, Fuel, Seats, Luggage, 
                   FuelEfficiency, Cost, AC, Status, Image
            FROM car
            WHERE CarID = %s
        """
        cursor.execute(query, (car_id,))
        result = cursor.fetchone()
        return result

    except Error as e:
        print(f"Error fetching car: {e}")
        return None

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def update_car(car_id, brand, transmission, fuel, seats, luggage, 
               fuel_efficiency, cost, ac, image=None):
    """
    Update car details in database
    
    Args:
        car_id: Car ID to update
        brand: Car brand/model
        transmission: Transmission type
        fuel: Fuel type
        seats: Number of seats
        luggage: Luggage capacity
        fuel_efficiency: Fuel efficiency
        cost: Rental cost
        ac: A/C availability (Yes/No)
        image: Image filename (optional)
    
    Returns:
        True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        
        if image:
            query = """
                UPDATE car 
                SET Brand = %s, Transmission = %s, Fuel = %s, Seats = %s, 
                    Luggage = %s, FuelEfficiency = %s, Cost = %s, AC = %s, Image = %s
                WHERE CarID = %s
            """
            values = (brand, transmission, fuel, seats, luggage, 
                     fuel_efficiency, cost, ac, image, car_id)
        else:
            # Don't update image if not provided
            query = """
                UPDATE car 
                SET Brand = %s, Transmission = %s, Fuel = %s, Seats = %s, 
                    Luggage = %s, FuelEfficiency = %s, Cost = %s, AC = %s
                WHERE CarID = %s
            """
            values = (brand, transmission, fuel, seats, luggage, 
                     fuel_efficiency, cost, ac, car_id)

        cursor.execute(query, values)
        connection.commit()
        
        print(f"✅ Car ID {car_id} updated successfully")
        return True

    except Error as e:
        print(f"❌ Error updating car: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def delete_car(car_id):
    """
    Delete car from database
    
    Args:
        car_id: Car ID to delete
    
    Returns:
        True if successful, False otherwise
    
    Note: This will fail if there are foreign key references (rentals, etc.)
    You may want to implement soft delete (Status='Deleted') instead
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        
        # Option 1: Hard delete (will fail if foreign keys exist)
        query = "DELETE FROM car WHERE CarID = %s"
        
        # Option 2: Soft delete (recommended)
        # query = "UPDATE car SET Status = 'Deleted' WHERE CarID = %s"
        
        cursor.execute(query, (car_id,))
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"✅ Car ID {car_id} deleted successfully")
            return True
        else:
            print(f"⚠️ Car ID {car_id} not found")
            return False

    except Error as e:
        print(f"❌ Error deleting car: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def get_all_cars():
    """
    Get all cars with their details
    Returns: List of tuples with car data including Actions column
    """
    connection = get_db_connection()
    if not connection:
        return []

    try:
        cursor = connection.cursor()
        query = """
            SELECT CarID, Brand, Transmission, Fuel, Seats, Cost, Status, 
                   'Actions' as Actions
            FROM car
            WHERE Status != 'Deleted'
            ORDER BY CarID
        """
        cursor.execute(query)
        results = cursor.fetchall()
        return results

    except Error as e:
        print(f"Error fetching cars: {e}")
        return []

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def get_maint_cars():
    """
    Get cars in maintenance
    Returns: List of tuples with car data
    """
    connection = get_db_connection()
    if not connection:
        return []

    try:
        cursor = connection.cursor()
        query = """
            SELECT CarID, Brand, Transmission, Fuel, Seats, Cost, 
                   'Actions' as Actions
            FROM car
            WHERE Status = 'Maintenance'
            ORDER BY CarID
        """
        cursor.execute(query)
        results = cursor.fetchall()
        return results

    except Error as e:
        print(f"Error fetching maintenance cars: {e}")
        return []

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def set_car_to_maintenance(car_id):
    """
    Set car status to Maintenance
    
    Args:
        car_id: Car ID to update
    
    Returns:
        True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        query = "UPDATE car SET Status = 'Maintenance' WHERE CarID = %s"
        cursor.execute(query, (car_id,))
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"✅ Car ID {car_id} set to maintenance")
            return True
        else:
            print(f"⚠️ Car ID {car_id} not found")
            return False

    except Error as e:
        print(f"❌ Error setting car to maintenance: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def set_car_to_available(car_id):
    """
    Set car status to Available
    
    Args:
        car_id: Car ID to update
    
    Returns:
        True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        query = "UPDATE car SET Status = 'Available' WHERE CarID = %s"
        cursor.execute(query, (car_id,))
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"✅ Car ID {car_id} set to available")
            return True
        else:
            print(f"⚠️ Car ID {car_id} not found")
            return False

    except Error as e:
        print(f"❌ Error setting car to available: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def get_count():
    """
    Get counts for dashboard
    Returns: Dictionary with counts
    """
    connection = get_db_connection()
    if not connection:
        return {}

    try:
        cursor = connection.cursor()
        
        # Count pending rentals
        cursor.execute("SELECT COUNT(*) FROM rental WHERE Status = 'Pending'")
        pending_rentals = cursor.fetchone()[0]
        
        # Count pending services
        cursor.execute("SELECT COUNT(*) FROM service_booking WHERE Status = 'Pending'")
        pending_services = cursor.fetchone()[0]
        
        # Count total cars
        cursor.execute("SELECT COUNT(*) FROM car WHERE Status != 'Deleted'")
        total_cars = cursor.fetchone()[0]
        
        # Count maintenance cars
        cursor.execute("SELECT COUNT(*) FROM car WHERE Status = 'Maintenance'")
        maintenance_cars = cursor.fetchone()[0]
        
        return {
            'pending_rentals': pending_rentals,
            'pending_services': pending_services,
            'total_cars': total_cars,
            'maintenance_cars': maintenance_cars
        }

    except Error as e:
        print(f"Error getting counts: {e}")
        return {}

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
