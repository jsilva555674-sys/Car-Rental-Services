"""
service_database_functions.py
Database functions for service management (CRUD operations)
Add these functions to your existing service.py controller or create a new service.py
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


def get_service_by_id(service_id):
    """
    Get service details by ServiceID
    Returns: Dictionary with service data or None if not found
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
        result = cursor.fetchone()
        return result

    except Error as e:
        print(f"Error fetching service: {e}")
        return None

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def get_all_services():
    """
    Get all available services
    Returns: List of tuples with service data including Actions column
    """
    connection = get_db_connection()
    if not connection:
        return []

    try:
        cursor = connection.cursor()
        query = """
            SELECT ServiceID, ServiceType, Description, Cost, 'Actions' as Actions
            FROM service
            ORDER BY ServiceID
        """
        cursor.execute(query)
        results = cursor.fetchall()
        return results

    except Error as e:
        print(f"Error fetching services: {e}")
        return []

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def insert_service(service_type, description, cost):
    """
    Insert new service into database
    
    Args:
        service_type: Type of service (e.g., "Oil Change")
        description: Detailed description of the service
        cost: Service cost
    
    Returns:
        True if successful, False otherwise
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
        values = (service_type, description, cost)
        cursor.execute(query, values)
        connection.commit()
        
        print(f"✅ Service '{service_type}' registered successfully")
        return True

    except Error as e:
        print(f"❌ Error inserting service: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def update_service(service_id, service_type, description, cost):
    """
    Update service details in database
    
    Args:
        service_id: Service ID to update
        service_type: Type of service
        description: Service description
        cost: Service cost
    
    Returns:
        True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        query = """
            UPDATE service 
            SET ServiceType = %s, Description = %s, Cost = %s
            WHERE ServiceID = %s
        """
        values = (service_type, description, cost, service_id)
        cursor.execute(query, values)
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"✅ Service ID {service_id} updated successfully")
            return True
        else:
            print(f"⚠️ Service ID {service_id} not found")
            return False

    except Error as e:
        print(f"❌ Error updating service: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def delete_service(service_id):
    """
    Delete service from database
    
    Args:
        service_id: Service ID to delete
    
    Returns:
        True if successful, False otherwise
    
    Note: This will fail if there are foreign key references (service bookings)
    You may want to implement soft delete or handle cascade deletion
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        
        # Check if service has any bookings
        check_query = "SELECT COUNT(*) FROM service_booking WHERE ServiceID = %s"
        cursor.execute(check_query, (service_id,))
        booking_count = cursor.fetchone()[0]
        
        if booking_count > 0:
            print(f"⚠️ Cannot delete Service ID {service_id}: has {booking_count} existing booking(s)")
            return False
        
        # If no bookings, proceed with deletion
        query = "DELETE FROM service WHERE ServiceID = %s"
        cursor.execute(query, (service_id,))
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"✅ Service ID {service_id} deleted successfully")
            return True
        else:
            print(f"⚠️ Service ID {service_id} not found")
            return False

    except Error as e:
        print(f"❌ Error deleting service: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


# ============= SERVICE BOOKING FUNCTIONS =============

def get_pending_service_bookings():
    """
    Get all pending service bookings
    Returns: List of tuples with booking data
    """
    connection = get_db_connection()
    if not connection:
        return []

    try:
        cursor = connection.cursor()
        query = """
            SELECT 
                sb.BookingID,
                CONCAT(a.FirstName, ' ', a.LastName) as CustomerName,
                s.ServiceType,
                sb.BookingDate,
                sb.Status,
                'Actions' as Actions
            FROM service_booking sb
            JOIN account a ON sb.AccountID = a.AccountID
            JOIN service s ON sb.ServiceID = s.ServiceID
            WHERE sb.Status = 'Pending'
            ORDER BY sb.BookingDate DESC
        """
        cursor.execute(query)
        results = cursor.fetchall()
        return results

    except Error as e:
        print(f"Error fetching pending service bookings: {e}")
        return []

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def get_confirmed_service_bookings():
    """
    Get all confirmed service bookings
    Returns: List of tuples with booking data
    """
    connection = get_db_connection()
    if not connection:
        return []

    try:
        cursor = connection.cursor()
        query = """
            SELECT 
                sb.BookingID,
                CONCAT(a.FirstName, ' ', a.LastName) as CustomerName,
                s.ServiceType,
                sb.BookingDate,
                sb.Status,
                'Actions' as Actions
            FROM service_booking sb
            JOIN account a ON sb.AccountID = a.AccountID
            JOIN service s ON sb.ServiceID = s.ServiceID
            WHERE sb.Status = 'Confirmed'
            ORDER BY sb.BookingDate DESC
        """
        cursor.execute(query)
        results = cursor.fetchall()
        return results

    except Error as e:
        print(f"Error fetching confirmed service bookings: {e}")
        return []

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def accept_service_booking(booking_id):
    """
    Accept/confirm a service booking
    
    Args:
        booking_id: Booking ID to accept
    
    Returns:
        True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        query = "UPDATE service_booking SET Status = 'Confirmed' WHERE BookingID = %s"
        cursor.execute(query, (booking_id,))
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"✅ Service booking ID {booking_id} confirmed")
            return True
        else:
            print(f"⚠️ Service booking ID {booking_id} not found")
            return False

    except Error as e:
        print(f"❌ Error confirming service booking: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def reject_service_booking(booking_id):
    """
    Reject a service booking
    
    Args:
        booking_id: Booking ID to reject
    
    Returns:
        True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        query = "UPDATE service_booking SET Status = 'Rejected' WHERE BookingID = %s"
        cursor.execute(query, (booking_id,))
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"✅ Service booking ID {booking_id} rejected")
            return True
        else:
            print(f"⚠️ Service booking ID {booking_id} not found")
            return False

    except Error as e:
        print(f"❌ Error rejecting service booking: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def complete_service_booking(booking_id):
    """
    Mark a service booking as completed
    
    Args:
        booking_id: Booking ID to complete
    
    Returns:
        True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False

    try:
        cursor = connection.cursor()
        query = "UPDATE service_booking SET Status = 'Completed' WHERE BookingID = %s"
        cursor.execute(query, (booking_id,))
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"✅ Service booking ID {booking_id} completed")
            return True
        else:
            print(f"⚠️ Service booking ID {booking_id} not found")
            return False

    except Error as e:
        print(f"❌ Error completing service booking: {e}")
        if connection:
            connection.rollback()
        return False

    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
