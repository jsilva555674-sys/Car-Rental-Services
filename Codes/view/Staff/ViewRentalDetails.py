"""
ServiceBooking Repository - All database operations for service bookings
FIXED to match your EXACT database structure from silvacrs.sql
ADDED: Missing functions for StaffGui
"""
from typing import Optional, List
from datetime import datetime
from Codes.model.repositories.base_repository import BaseRepository


class ServiceBookingRepository(BaseRepository):
    """Repository for ServiceBooking database operations"""

    def create_booking(self, customer_id, service_id, service_date, total_cost, status='pending'):
        """
        Create a new service booking

        FIXED: Uses correct columns from your database:
        - ServiceDate (not ScheduledDate)
        - No Notes column
        - BookingDate is auto-generated
        """
        query = """
            INSERT INTO service_booking
            (CustomerID, ServiceID, ServiceDate, TotalCost, Status)
            VALUES (%s, %s, %s, %s, %s)
        """
        last_id, rowcount = self.execute_query_simple(query, (
            customer_id,
            service_id,
            service_date,
            total_cost,
            status
        ))

        if last_id:
            print(f"✅ Service booking created! ID: {last_id}")
        return last_id

    def get_by_id(self, booking_id: int):
        """Get booking by ID"""
        query = "SELECT * FROM service_booking WHERE BookingID = %s"
        result = self.execute_query(query, (booking_id,), fetch_one=True)
        return result

    def get_customer_bookings(self, customer_id: int):
        """Get all bookings for a customer"""
        query = """
            SELECT sb.*, s.ServiceType, s.Cost, s.Description
            FROM service_booking sb
            JOIN service s ON sb.ServiceID = s.ServiceID
            WHERE sb.CustomerID = %s
            ORDER BY sb.BookingDate DESC
        """
        results = self.execute_query(query, (customer_id,), fetch_all=True)
        return results if results else []

    def get_all(self):
        """Get all service bookings"""
        query = """
            SELECT sb.*, c.FullName, s.ServiceType
            FROM service_booking sb
            JOIN customer c ON sb.CustomerID = c.CustomerID
            JOIN service s ON sb.ServiceID = s.ServiceID
            ORDER BY sb.BookingDate DESC
        """
        results = self.execute_query(query, fetch_all=True)
        return results if results else []

    def get_pending(self):
        """Get pending service bookings"""
        query = """
            SELECT sb.*, c.FullName, c.PhoneNumber, s.ServiceType, s.Cost
            FROM service_booking sb
            JOIN customer c ON sb.CustomerID = c.CustomerID
            JOIN service s ON sb.ServiceID = s.ServiceID
            WHERE sb.Status = 'pending'
            ORDER BY sb.ServiceDate ASC
        """
        results = self.execute_query(query, fetch_all=True)
        return results if results else []

    def get_confirmed(self):
        """Get confirmed service bookings"""
        query = """
            SELECT sb.*, c.FullName, c.PhoneNumber, s.ServiceType, s.Cost
            FROM service_booking sb
            JOIN customer c ON sb.CustomerID = c.CustomerID
            JOIN service s ON sb.ServiceID = s.ServiceID
            WHERE sb.Status = 'confirmed'
            ORDER BY sb.ServiceDate ASC
        """
        results = self.execute_query(query, fetch_all=True)
        return results if results else []

    def update_status(self, booking_id: int, status: str, processed_by: int = None) -> bool:
        """Update booking status"""
        query = """
            UPDATE service_booking 
            SET Status = %s, ProcessedBy = %s, ProcessedDate = NOW()
            WHERE BookingID = %s
        """
        _, rowcount = self.execute_query_simple(query, (status, processed_by, booking_id))

        if rowcount and rowcount > 0:
            print(f"✅ Booking {booking_id} status updated to {status}")
            return True
        return False

    def accept(self, booking_id: int, staff_id: int = None) -> bool:
        """Accept a pending booking (change to confirmed)"""
        return self.update_status(booking_id, "confirmed", staff_id)

    def reject(self, booking_id: int, staff_id: int = None) -> bool:
        """Reject a pending booking"""
        return self.update_status(booking_id, "rejected", staff_id)

    def complete(self, booking_id: int, staff_id: int = None) -> bool:
        """Complete a booking"""
        return self.update_status(booking_id, "completed", staff_id)

    def cancel(self, booking_id: int) -> bool:
        """Cancel a booking"""
        return self.update_status(booking_id, "cancelled")

    def delete(self, booking_id: int) -> bool:
        """Delete booking"""
        query = "DELETE FROM service_booking WHERE BookingID = %s"
        _, rowcount = self.execute_query_simple(query, (booking_id,))

        if rowcount and rowcount > 0:
            print(f"✅ Booking {booking_id} deleted")
            return True
        return False


# Legacy functions for backward compatibility
def create_connection():
    repo = ServiceBookingRepository()
    return repo.get_connection()


def create_service_booking(customer_id, service_id, service_date, total_cost):
    """
    Create a new service booking

    Args:
        customer_id: ID of the customer
        service_id: ID of the service
        service_date: Date for the service (YYYY-MM-DD format)
        total_cost: Total cost of the service

    Returns:
        int: Booking ID if successful, None if failed

    FIXED: Now matches your exact database structure
    """
    try:
        repo = ServiceBookingRepository()
        booking_id = repo.create_booking(
            customer_id=customer_id,
            service_id=service_id,
            service_date=service_date,
            total_cost=total_cost,
            status='pending'
        )

        if booking_id:
            print(f"✅ Service booking created successfully with ID: {booking_id}")
        return booking_id

    except Exception as e:
        print(f"❌ Error creating service booking: {e}")
        import traceback
        traceback.print_exc()
        return None


def get_booking_details(booking_id):
    """Get booking details by ID"""
    try:
        repo = ServiceBookingRepository()
        booking = repo.get_by_id(booking_id)
        return booking
    except Exception as e:
        print(f"❌ Error getting booking details: {e}")
        return None


def get_customer_bookings(customer_id):
    """Get all bookings for a customer"""
    try:
        repo = ServiceBookingRepository()
        bookings = repo.get_customer_bookings(customer_id)
        return bookings
    except Exception as e:
        print(f"❌ Error getting customer bookings: {e}")
        return []


def get_all_bookings():
    """Get all bookings"""
    try:
        repo = ServiceBookingRepository()
        bookings = repo.get_all()
        return bookings
    except Exception as e:
        print(f"❌ Error getting all bookings: {e}")
        return []


def get_pending_service_bookings():
    """
    Get pending service bookings for StaffGui
    Returns: List of tuples (BookingID, ServiceType, CustomerName, Status)
    """
    try:
        repo = ServiceBookingRepository()
        bookings = repo.get_pending()

        # Convert to format expected by StaffGui
        result = []
        for booking in bookings:
            result.append((
                booking['BookingID'],
                booking['ServiceType'],
                booking['FullName'],
                booking['Status']
            ))
        return result
    except Exception as e:
        print(f"❌ Error getting pending bookings: {e}")
        import traceback
        traceback.print_exc()
        return []


def get_confirmed_service_bookings():
    """
    Get confirmed service bookings for StaffGui
    Returns: List of tuples (BookingID, ServiceType, CustomerName, Status)
    """
    try:
        repo = ServiceBookingRepository()
        bookings = repo.get_confirmed()

        # Convert to format expected by StaffGui
        result = []
        for booking in bookings:
            result.append((
                booking['BookingID'],
                booking['ServiceType'],
                booking['FullName'],
                booking['Status']
            ))
        return result
    except Exception as e:
        print(f"❌ Error getting confirmed bookings: {e}")
        import traceback
        traceback.print_exc()
        return []


def accept_service_booking(booking_id, staff_id):
    """
    Accept a pending service booking (change to confirmed)

    Args:
        booking_id: ID of the booking to accept
        staff_id: ID of the staff member accepting

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        repo = ServiceBookingRepository()
        success = repo.accept(booking_id, staff_id)

        if success:
            print(f"✅ Service booking {booking_id} accepted by staff {staff_id}")
        else:
            print(f"⚠️ Failed to accept service booking {booking_id}")

        return success
    except Exception as e:
        print(f"❌ Error accepting service booking: {e}")
        import traceback
        traceback.print_exc()
        return False


def reject_service_booking(booking_id, staff_id):
    """
    Reject a pending service booking

    Args:
        booking_id: ID of the booking to reject
        staff_id: ID of the staff member rejecting

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        repo = ServiceBookingRepository()
        success = repo.reject(booking_id, staff_id)

        if success:
            print(f"✅ Service booking {booking_id} rejected by staff {staff_id}")
        else:
            print(f"⚠️ Failed to reject service booking {booking_id}")

        return success
    except Exception as e:
        print(f"❌ Error rejecting service booking: {e}")
        import traceback
        traceback.print_exc()
        return False


def update_booking_status(booking_id, status, processed_by=None):
    """Update booking status"""
    try:
        repo = ServiceBookingRepository()
        return repo.update_status(booking_id, status, processed_by)
    except Exception as e:
        print(f"❌ Error updating booking status: {e}")
        return False


def complete_service_booking(booking_id, staff_id):
    """Complete a confirmed service booking"""
    try:
        repo = ServiceBookingRepository()
        success = repo.complete(booking_id, staff_id)

        if success:
            print(f"✅ Service booking {booking_id} completed by staff {staff_id}")
        else:
            print(f"⚠️ Failed to complete service booking {booking_id}")

        return success
    except Exception as e:
        print(f"❌ Error completing booking: {e}")
        import traceback
        traceback.print_exc()
        return False


def cancel_booking(booking_id):
    """Cancel a booking"""
    try:
        repo = ServiceBookingRepository()
        return repo.cancel(booking_id)
    except Exception as e:
        print(f"❌ Error cancelling booking: {e}")
        return False


def complete_booking(booking_id):
    """Complete a booking (alias)"""
    return complete_service_booking(booking_id, None)


def delete_booking(booking_id):
    """Delete a booking"""
    try:
        repo = ServiceBookingRepository()
        return repo.delete(booking_id)
    except Exception as e:
        print(f"❌ Error deleting booking: {e}")
        return False


def get_service_booking_by_id(booking_id):
    """
    Get complete service booking details by ID
    Used by ViewServiceDetails to display booking information

    Args:
        booking_id: ID of the booking to retrieve

    Returns:
        dict: Booking details including all fields from service_booking table
    """
    try:
        repo = ServiceBookingRepository()
        booking = repo.get_by_id(booking_id)

        if booking:
            print(f"✅ Found service booking ID {booking_id}")
            return booking
        else:
            print(f"❌ Service booking ID {booking_id} not found")
            return None

    except Exception as e:
        print(f"❌ Error in get_service_booking_by_id: {e}")
        import traceback
        traceback.print_exc()
        return None


# For testing
if __name__ == "__main__":
    print("=" * 60)
    print("Testing service_booking.py functions...")
    print("=" * 60)

    print("\n1. Testing create_service_booking():")
    booking_id = create_service_booking(
        customer_id=1,
        service_id=1,
        service_date="2026-01-25",
        total_cost=1500.00
    )
    if booking_id:
        print(f"   ✅ Created booking ID: {booking_id}")

    print("\n2. Testing get_booking_details():")
    if booking_id:
        booking = get_booking_details(booking_id)
        if booking:
            print(f"   ✅ Booking found: Status={booking['Status']}")

    print("\n3. Testing get_all_bookings():")
    all_bookings = get_all_bookings()
    print(f"   ✅ Found {len(all_bookings)} total bookings")

    print("\n4. Testing get_pending_service_bookings():")
    pending = get_pending_service_bookings()
    print(f"   ✅ Found {len(pending)} pending bookings")

    print("\n5. Testing get_confirmed_service_bookings():")
    confirmed = get_confirmed_service_bookings()
    print(f"   ✅ Found {len(confirmed)} confirmed bookings")

    print("\n" + "=" * 60)