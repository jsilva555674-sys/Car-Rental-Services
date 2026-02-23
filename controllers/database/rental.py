"""
FIXED rental.py - Now returns proper formatted data for StaffGui tables

The issue: get_rentconf_cars() and get_renting_cars() returned ALL database columns,
but the StaffGui table only expects 4 columns: [Rental ID, Car Brand, Customer, Status]

Solution: Join with car and customer tables to get the proper display data
"""
from typing import Optional, List
from datetime import datetime
from Codes.model.repositories.base_repository import BaseRepository
from Codes.model.entities.rental import Rental


class RentalRepository(BaseRepository):
    """Repository for Rental database operations"""

    def create(self, rental: Rental) -> Optional[int]:
        """Create a new rental"""
        query = """
            INSERT INTO rental
            (CustomerID, CarID, DateRented, DueDate, TotalPrice, Status)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        last_id, rowcount = self.execute_query_simple(query, (
            rental.customer_id,
            rental.car_id,
            rental.date_rented,
            rental.due_date,
            rental.total_price,
            rental.status or "pending"
        ))

        if last_id:
            print(f"✅ Rental created! ID: {last_id}")
        return last_id

    def get_by_id(self, rental_id: int) -> Optional[Rental]:
        """Get rental by ID"""
        query = "SELECT * FROM rental WHERE RentalID = %s"
        result = self.execute_query(query, (rental_id,), fetch_one=True)

        if result:
            return Rental.from_dict(result)
        return None

    def get_customer_active_rentals(self, customer_id: int) -> List[Rental]:
        """Get all active rentals for a customer"""
        query = """
            SELECT * FROM rental 
            WHERE CustomerID = %s AND Status IN ('pending', 'renting')
        """
        results = self.execute_query(query, (customer_id,), fetch_all=True)

        if not results:
            return []

        return [Rental.from_dict(row) for row in results]

    def get_all(self) -> List[Rental]:
        """Get all rentals"""
        query = "SELECT * FROM rental"
        results = self.execute_query(query, fetch_all=True)

        if not results:
            return []

        return [Rental.from_dict(row) for row in results]

    def get_returned_rentals(self) -> List[Rental]:
        """Get all returned rentals"""
        query = "SELECT * FROM rental WHERE Status = 'returned'"
        results = self.execute_query(query, fetch_all=True)

        if not results:
            return []

        return [Rental.from_dict(row) for row in results]

    def get_conf_cars(self) -> List[dict]:
        """
        Get confirmed rental cars for display in StaffGui
        Returns: List of dicts with RentalID, Brand, FullName, Status

        FIXED: Now returns only 4 columns needed for the table display
        """
        query = """
            SELECT 
                r.RentalID,
                c.Brand,
                cust.FullName,
                r.Status
            FROM rental r
            JOIN cartable c ON r.CarID = c.CarID
            JOIN customer cust ON r.CustomerID = cust.CustomerID
            WHERE r.Status = 'pending'
            ORDER BY r.RentalID DESC
        """
        results = self.execute_query(query, fetch_all=True)
        return results if results else []

    def get_renting_cars(self) -> List[dict]:
        """
        Get currently renting cars for display in StaffGui
        Returns: List of dicts with RentalID, Brand, FullName, Status

        FIXED: Now returns only 4 columns needed for the table display
        """
        query = """
            SELECT 
                r.RentalID,
                c.Brand,
                cust.FullName,
                r.Status
            FROM rental r
            JOIN cartable c ON r.CarID = c.CarID
            JOIN customer cust ON r.CustomerID = cust.CustomerID
            WHERE r.Status = 'renting'
            ORDER BY r.RentalID DESC
        """
        results = self.execute_query(query, fetch_all=True)
        return results if results else []

    def accept_rental(self, rental_id: int, staff_id: int = None) -> bool:
        """Accept a pending rental"""
        query = "UPDATE rental SET Status = 'renting' WHERE RentalID = %s"
        _, rowcount = self.execute_query_simple(query, (rental_id,))

        if rowcount and rowcount > 0:
            print(f"✅ Rental {rental_id} accepted")
            return True
        return False

    def reject_rental(self, rental_id: int, staff_id: int = None) -> bool:
        """Reject a pending rental"""
        query = "UPDATE rental SET Status = 'cancelled' WHERE RentalID = %s"
        _, rowcount = self.execute_query_simple(query, (rental_id,))

        if rowcount and rowcount > 0:
            print(f"✅ Rental {rental_id} rejected")
            return True
        return False

    def complete_rental(self, rental_id: int, staff_id: int = None) -> bool:
        """Complete a rental (mark as returned)"""
        query = """
            UPDATE rental 
            SET Status = 'returned', DateReturned = %s 
            WHERE RentalID = %s
        """
        _, rowcount = self.execute_query_simple(query, (datetime.now(), rental_id))

        if rowcount and rowcount > 0:
            print(f"✅ Rental {rental_id} completed")
            return True
        return False

    def update_status(self, rental_id: int, status: str) -> bool:
        """Update rental status"""
        query = "UPDATE rental SET Status = %s WHERE RentalID = %s"
        _, rowcount = self.execute_query_simple(query, (status, rental_id))
        return rowcount and rowcount > 0


# Legacy functions for backward compatibility
def create_connection():
    repo = RentalRepository()
    return repo.get_connection()

def create_rental(customer_id, car_id, date_rented, due_date, total_price=None):
    repo = RentalRepository()
    rental = Rental(
        customer_id=customer_id,
        car_id=car_id,
        date_rented=date_rented,
        due_date=due_date,
        total_price=total_price or 0,
        status="pending"
    )
    return repo.create(rental)

def get_customer_active_rentals(customer_id):
    repo = RentalRepository()
    rentals = repo.get_customer_active_rentals(customer_id)
    return [r.to_dict() for r in rentals]

def get_retruned_rentals():
    repo = RentalRepository()
    rentals = repo.get_returned_rentals()
    return [r.to_dict() for r in rentals]

def get_all_rentals():
    repo = RentalRepository()
    rentals = repo.get_all()
    return [r.to_dict() for r in rentals]

def get_rentconf_cars():
    """
    Get pending rentals for StaffGui confirmation table
    Returns: List of tuples (RentalID, Brand, FullName, Status)

    FIXED: Now returns data in tuple format for backwards compatibility
    """
    repo = RentalRepository()
    results = repo.get_conf_cars()

    # Convert dict results to tuples for the table
    return [(r['RentalID'], r['Brand'], r['FullName'], r['Status']) for r in results]

def get_renting_cars():
    """
    Get currently renting cars for StaffGui renting table
    Returns: List of tuples (RentalID, Brand, FullName, Status)

    FIXED: Now returns data in tuple format for backwards compatibility
    """
    repo = RentalRepository()
    results = repo.get_renting_cars()

    # Convert dict results to tuples for the table
    return [(r['RentalID'], r['Brand'], r['FullName'], r['Status']) for r in results]

def accept_rental(rental_id, staff_id):
    repo = RentalRepository()
    return repo.accept_rental(rental_id, staff_id)

def reject_rental(rental_id, staff_id):
    repo = RentalRepository()
    return repo.reject_rental(rental_id, staff_id)

def complete_rental(rental_id, staff_id):
    repo = RentalRepository()
    return repo.complete_rental(rental_id, staff_id)

def get_rental_with_staff_info(rental_id):
    repo = RentalRepository()
    rental = repo.get_by_id(rental_id)
    return rental.to_dict() if rental else None

def get_rental_by_id(rental_id):
    """
    Get a rental by ID - returns dict for ViewRentalDetails compatibility
    """
    repo = RentalRepository()
    rental = repo.get_by_id(rental_id)
    return rental.to_dict() if rental else None