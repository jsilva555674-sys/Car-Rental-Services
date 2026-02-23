"""
ServiceBooking Repository - All database operations for service bookings
Migrated from Codes/model/database/service_booking.py
"""
from typing import Optional, List
from datetime import datetime
from Codes.model.repositories.base_repository import BaseRepository
from Codes.model.entities.booking import ServiceBooking


class ServiceBookingRepository(BaseRepository):
    """Repository for ServiceBooking database operations"""
    
    def create(self, booking: ServiceBooking) -> Optional[int]:
        """Create a new service booking"""
        query = """
            INSERT INTO service_bookings
            (CustomerID, ServiceID, BookingDate, ScheduledDate, TotalCost, Status, Notes)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        last_id, rowcount = self.execute_query_simple(query, (
            booking.customer_id,
            booking.service_id,
            booking.booking_date or datetime.now(),
            booking.scheduled_date,
            booking.total_cost,
            booking.status or "pending",
            booking.notes
        ))
        
        if last_id:
            print(f"✅ Service booking created! ID: {last_id}")
        return last_id
    
    def get_by_id(self, booking_id: int) -> Optional[ServiceBooking]:
        """Get booking by ID"""
        query = "SELECT * FROM service_bookings WHERE BookingID = %s"
        result = self.execute_query(query, (booking_id,), fetch_one=True)
        
        if result:
            return ServiceBooking.from_dict(result)
        return None
    
    def get_customer_bookings(self, customer_id: int) -> List[ServiceBooking]:
        """Get all bookings for a customer"""
        query = "SELECT * FROM service_bookings WHERE CustomerID = %s"
        results = self.execute_query(query, (customer_id,), fetch_all=True)
        
        if not results:
            return []
        
        return [ServiceBooking.from_dict(row) for row in results]
    
    def get_all(self) -> List[ServiceBooking]:
        """Get all service bookings"""
        query = "SELECT * FROM service_bookings"
        results = self.execute_query(query, fetch_all=True)
        
        if not results:
            return []
        
        return [ServiceBooking.from_dict(row) for row in results]
    
    def get_pending(self) -> List[ServiceBooking]:
        """Get pending service bookings"""
        query = "SELECT * FROM service_bookings WHERE Status = 'pending'"
        results = self.execute_query(query, fetch_all=True)
        
        if not results:
            return []
        
        return [ServiceBooking.from_dict(row) for row in results]
    
    def get_confirmed(self) -> List[ServiceBooking]:
        """Get confirmed service bookings"""
        query = "SELECT * FROM service_bookings WHERE Status = 'in_progress'"
        results = self.execute_query(query, fetch_all=True)
        
        if not results:
            return []
        
        return [ServiceBooking.from_dict(row) for row in results]
    
    def update_status(self, booking_id: int, status: str) -> bool:
        """Update booking status"""
        query = "UPDATE service_bookings SET Status = %s WHERE BookingID = %s"
        _, rowcount = self.execute_query_simple(query, (status, booking_id))
        
        if rowcount and rowcount > 0:
            print(f"✅ Booking {booking_id} status updated to {status}")
            return True
        return False
    
    def accept(self, booking_id: int, staff_id: int = None) -> bool:
        """Accept a pending booking"""
        return self.update_status(booking_id, "in_progress")
    
    def reject(self, booking_id: int, staff_id: int = None) -> bool:
        """Reject a pending booking"""
        return self.update_status(booking_id, "cancelled")
    
    def complete(self, booking_id: int, staff_id: int = None) -> bool:
        """Complete a booking"""
        query = """
            UPDATE service_bookings 
            SET Status = 'completed', CompletionDate = %s 
            WHERE BookingID = %s
        """
        _, rowcount = self.execute_query_simple(query, (datetime.now(), booking_id))
        
        if rowcount and rowcount > 0:
            print(f"✅ Booking {booking_id} completed")
            return True
        return False
    
    def cancel(self, booking_id: int) -> bool:
        """Cancel a booking"""
        return self.update_status(booking_id, "cancelled")
    
    def delete(self, booking_id: int) -> bool:
        """Delete booking"""
        query = "DELETE FROM service_bookings WHERE BookingID = %s"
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
    repo = ServiceBookingRepository()
    booking = ServiceBooking(
        customer_id=customer_id,
        service_id=service_id,
        scheduled_date=service_date,
        total_cost=total_cost,
        status="pending"
    )
    return repo.create(booking)

def get_booking_details(booking_id):
    repo = ServiceBookingRepository()
    booking = repo.get_by_id(booking_id)
    return booking.to_dict() if booking else None

def get_customer_bookings(customer_id):
    repo = ServiceBookingRepository()
    bookings = repo.get_customer_bookings(customer_id)
    return [b.to_dict() for b in bookings]

def get_all_bookings():
    repo = ServiceBookingRepository()
    bookings = repo.get_all()
    return [b.to_dict() for b in bookings]

def get_pending_service_bookings():
    repo = ServiceBookingRepository()
    bookings = repo.get_pending()
    return [b.to_dict() for b in bookings]

def get_confirmed_service_bookings():
    repo = ServiceBookingRepository()
    bookings = repo.get_confirmed()
    return [b.to_dict() for b in bookings]

def update_booking_status(booking_id, status):
    repo = ServiceBookingRepository()
    return repo.update_status(booking_id, status)

def accept_service_booking(booking_id, staff_id):
    repo = ServiceBookingRepository()
    return repo.accept(booking_id, staff_id)

def reject_service_booking(booking_id, staff_id):
    repo = ServiceBookingRepository()
    return repo.reject(booking_id, staff_id)

def complete_service_booking(booking_id, staff_id):
    repo = ServiceBookingRepository()
    return repo.complete(booking_id, staff_id)

def cancel_booking(booking_id):
    repo = ServiceBookingRepository()
    return repo.cancel(booking_id)

def complete_booking(booking_id):
    repo = ServiceBookingRepository()
    return repo.complete(booking_id)

def delete_booking(booking_id):
    repo = ServiceBookingRepository()
    return repo.delete(booking_id)
