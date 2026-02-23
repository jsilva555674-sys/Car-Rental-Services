"""
Car Repository - Handles all database operations for cars
"""
from typing import Optional, List
from Codes.model.repositories.base_repository import BaseRepository
from Codes.model.entities.car import Car


class CarRepository(BaseRepository):
    """
    Repository for Car database operations
    All database queries related to cars are here
    """
    
    def create(self, car: Car) -> Optional[int]:
        """
        Register a new car
        
        :param car: Car object with all details
        :return: Car ID if successful, None otherwise
        """
        # Convert AC boolean to int
        ac_value = 1 if car.ac else 0
        
        query = """
            INSERT INTO cartable 
            (Brand, Transmission, FuelType, AC, Seats, Luggage, 
             FuelEfficiency, PricePerDay, availability, Image) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        last_id, rowcount = self.execute_query_simple(query, (
            car.brand,
            car.transmission,
            car.fuel_type,
            ac_value,
            car.seats,
            car.luggage,
            car.fuel_efficiency,
            car.price_per_day,
            car.availability or "available",
            car.image
        ))
        
        if last_id:
            print(f"✅ Car '{car.brand}' registered successfully! (ID: {last_id})")
            return last_id
        else:
            print(f"❌ Failed to register car '{car.brand}'")
            return None
    
    def get_by_id(self, car_id: int) -> Optional[Car]:
        """
        Get car details by ID
        
        :param car_id: Car ID
        :return: Car object or None
        """
        query = """
            SELECT CarID, Brand, Transmission, FuelType, AC, Seats, 
                   Luggage, FuelEfficiency, PricePerDay, availability, Image
            FROM cartable 
            WHERE CarID = %s
        """
        
        result = self.execute_query(query, (car_id,), fetch_one=True)
        
        if result:
            return Car(
                car_id=result['CarID'],
                brand=result['Brand'],
                transmission=result['Transmission'],
                fuel_type=result['FuelType'],
                ac=bool(result['AC']),
                seats=result['Seats'],
                luggage=result['Luggage'],
                fuel_efficiency=result['FuelEfficiency'],
                price_per_day=float(result['PricePerDay']),
                availability=result['availability'],
                image=result['Image']
            )
        
        return None
    
    def get_all(self, availability: str = None) -> List[Car]:
        """
        Get all cars (optionally filtered by availability)
        
        :param availability: Filter by status (available, rented, maintenance) or None for all
        :return: List of Car objects
        """
        if availability:
            query = """
                SELECT CarID, Brand, Transmission, FuelType, AC, Seats, 
                       Luggage, FuelEfficiency, PricePerDay, availability, Image
                FROM cartable 
                WHERE availability = %s
            """
            results = self.execute_query(query, (availability,), fetch_all=True)
        else:
            query = """
                SELECT CarID, Brand, Transmission, FuelType, AC, Seats, 
                       Luggage, FuelEfficiency, PricePerDay, availability, Image
                FROM cartable
            """
            results = self.execute_query(query, fetch_all=True)
        
        if not results:
            return []
        
        cars = []
        for row in results:
            car = Car(
                car_id=row['CarID'],
                brand=row['Brand'],
                transmission=row['Transmission'],
                fuel_type=row['FuelType'],
                ac=bool(row['AC']),
                seats=row['Seats'],
                luggage=row['Luggage'],
                fuel_efficiency=row['FuelEfficiency'],
                price_per_day=float(row['PricePerDay']),
                availability=row['availability'],
                image=row['Image']
            )
            cars.append(car)
        
        return cars
    
    def get_available_cars(self) -> List[Car]:
        """
        Get all available cars for customer view
        
        :return: List of available Car objects
        """
        return self.get_all(availability="available")
    
    def update(self, car: Car) -> bool:
        """
        Update car information
        
        :param car: Car object with updated information
        :return: True if successful, False otherwise
        """
        ac_value = 1 if car.ac else 0
        
        if car.image:
            query = """
                UPDATE cartable 
                SET Brand = %s, Transmission = %s, FuelType = %s, 
                    AC = %s, Seats = %s, Luggage = %s, 
                    FuelEfficiency = %s, PricePerDay = %s, 
                    availability = %s, Image = %s
                WHERE CarID = %s
            """
            params = (
                car.brand, car.transmission, car.fuel_type,
                ac_value, car.seats, car.luggage,
                car.fuel_efficiency, car.price_per_day,
                car.availability, car.image, car.car_id
            )
        else:
            query = """
                UPDATE cartable 
                SET Brand = %s, Transmission = %s, FuelType = %s, 
                    AC = %s, Seats = %s, Luggage = %s, 
                    FuelEfficiency = %s, PricePerDay = %s, 
                    availability = %s
                WHERE CarID = %s
            """
            params = (
                car.brand, car.transmission, car.fuel_type,
                ac_value, car.seats, car.luggage,
                car.fuel_efficiency, car.price_per_day,
                car.availability, car.car_id
            )
        
        _, rowcount = self.execute_query_simple(query, params)
        
        if rowcount and rowcount > 0:
            print(f"✅ Car ID {car.car_id} updated successfully")
            return True
        else:
            print(f"⚠️ No car found with ID {car.car_id}")
            return False
    
    def update_availability(self, car_id: int, status: str) -> bool:
        """
        Update car availability status
        
        :param car_id: Car ID
        :param status: New status (available, rented, maintenance, removed)
        :return: True if successful, False otherwise
        """
        query = "UPDATE cartable SET availability = %s WHERE CarID = %s"
        
        _, rowcount = self.execute_query_simple(query, (status, car_id))
        
        if rowcount and rowcount > 0:
            print(f"✅ Car ID {car_id} status updated to '{status}'")
            return True
        else:
            print(f"⚠️ No car found with ID {car_id}")
            return False
    
    def delete(self, car_id: int) -> bool:
        """
        Soft delete a car (mark as removed)
        
        :param car_id: Car ID to delete
        :return: True if successful, False otherwise
        """
        return self.update_availability(car_id, "removed")
    
    def hard_delete(self, car_id: int) -> bool:
        """
        Permanently delete a car from database
        WARNING: This cannot be undone!
        
        :param car_id: Car ID to delete
        :return: True if successful, False otherwise
        """
        # Check for active rentals first
        check_query = """
            SELECT COUNT(*) as count 
            FROM rental 
            WHERE CarID = %s AND Status IN ('pending', 'renting')
        """
        result = self.execute_query(check_query, (car_id,), fetch_one=True)
        
        if result and result['count'] > 0:
            print(f"⚠️ Cannot delete car {car_id}: has active rentals")
            return False
        
        # Delete the car
        delete_query = "DELETE FROM cartable WHERE CarID = %s"
        _, rowcount = self.execute_query_simple(delete_query, (car_id,))
        
        if rowcount and rowcount > 0:
            print(f"✅ Car ID {car_id} permanently deleted")
            return True
        else:
            print(f"⚠️ No car found with ID {car_id}")
            return False
    
    def set_to_maintenance(self, car_id: int) -> bool:
        """Set car status to maintenance"""
        return self.update_availability(car_id, "maintenance")
    
    def set_to_available(self, car_id: int) -> bool:
        """Set car status to available"""
        return self.update_availability(car_id, "available")
    
    def set_to_rented(self, car_id: int) -> bool:
        """Set car status to rented"""
        return self.update_availability(car_id, "rented")
    
    def get_maintenance_cars(self) -> List[Car]:
        """Get all cars currently in maintenance"""
        return self.get_all(availability="maintenance")
    
    def get_count(self, query: str) -> int:
        """
        Execute a count query
        
        :param query: SQL COUNT query
        :return: Count result
        """
        result = self.execute_query(query, fetch_one=True)
        if result:
            # Get first value from dict
            return list(result.values())[0]
        return 0


# Legacy functions for backward compatibility
def create_connection():
    """Legacy function"""
    repo = CarRepository()
    return repo.get_connection()


def register_car(brand, transmission, fuel_type, ac, seats, luggage, 
                fuel_efficiency, price_per_day, image_filename=None):
    """Legacy function"""
    repo = CarRepository()
    car = Car(
        brand=brand,
        transmission=transmission,
        fuel_type=fuel_type,
        ac=ac,
        seats=seats,
        luggage=luggage,
        fuel_efficiency=fuel_efficiency,
        price_per_day=price_per_day,
        image=image_filename
    )
    return repo.create(car) is not None


def fetch_cars_for_customer():
    """Legacy function"""
    repo = CarRepository()
    cars = repo.get_available_cars()
    return [(c.car_id, c.brand, c.price_per_day, c.availability, c.image) for c in cars]


def fetch_cars(availability=None):
    """Legacy function"""
    repo = CarRepository()
    cars = repo.get_all(availability)
    # Return as tuples for backward compatibility
    result = []
    for c in cars:
        result.append((
            c.car_id, c.brand, c.transmission, c.fuel_type,
            c.ac, c.seats, c.luggage, c.fuel_efficiency,
            c.price_per_day, c.availability, c.image
        ))
    return result


def get_car_details(car_id):
    """Legacy function"""
    repo = CarRepository()
    car = repo.get_by_id(car_id)
    if car:
        return car.to_dict()
    return None


def delete_car(car_id):
    """Legacy function"""
    repo = CarRepository()
    return repo.delete(car_id)


def update_car_availability(car_id, new_status):
    """Legacy function"""
    repo = CarRepository()
    return repo.update_availability(car_id, new_status)


def get_all_cars():
    """
    Legacy function - Get all cars excluding maintenance (for manage table)
    Returns: (car_id, brand, availability) - 3 columns only
    """
    repo = CarRepository()
    cars = repo.get_all()

    result = []
    for c in cars:
        # Only exclude cars with empty/blank status or maintenance status
        if c.availability and c.availability.strip() and c.availability != 'maintenance':
            result.append((c.car_id, c.brand, c.availability))

    return result


def get_maint_cars():
    """Legacy function"""
    repo = CarRepository()
    cars = repo.get_maintenance_cars()
    return [(c.car_id, c.brand, c.availability) for c in cars]


def get_count(query):
    """Legacy function"""
    repo = CarRepository()
    return repo.get_count(query)


def set_car_to_maintenance(car_id):
    """Legacy function"""
    repo = CarRepository()
    return repo.set_to_maintenance(car_id)


def set_car_to_available(car_id):
    """Legacy function"""
    repo = CarRepository()
    return repo.set_to_available(car_id)


def get_car_by_id(car_id):
    """Legacy function"""
    repo = CarRepository()
    car = repo.get_by_id(car_id)
    if car:
        return car.to_dict()
    return None


def update_car(car_id, brand, transmission, fuel, seats, luggage, ac,
               fuel_efficiency, cost, image=None):
    """Legacy function"""
    repo = CarRepository()
    car = Car(
        car_id=car_id,
        brand=brand,
        transmission=transmission,
        fuel_type=fuel,
        ac=ac == "Yes",
        seats=seats,
        luggage=luggage,
        fuel_efficiency=fuel_efficiency,
        price_per_day=cost,
        image=image
    )
    return repo.update(car)