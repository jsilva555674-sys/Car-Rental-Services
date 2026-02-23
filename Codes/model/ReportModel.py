"""
ReportModel.py - Handles all data fetching and processing with DB connection
"""
from datetime import datetime
import mysql.connector

class ReportModel:
    """Model for handling report data from database"""

    def __init__(self, db_connection=None):
        """
        Initialize ReportModel with database connection
        :param db_connection: Existing MySQL connection or None to create new one
        """
        if db_connection:
            self.db = db_connection
            self.should_close_connection = False
            print("✅ ReportModel: Using provided database connection")
        else:
            # Create new connection
            try:
                self.db = self._create_connection()
                self.should_close_connection = True
                print("✅ ReportModel: Created new database connection")
            except Exception as e:
                print(f"❌ ReportModel: Failed to create database connection: {e}")
                self.db = None
                self.should_close_connection = False

    def _create_connection(self):
        """Create a new MySQL database connection"""
        try:
            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="antocarrental"
            )
            print("✅ Database connection established successfully")
            return connection
        except mysql.connector.Error as e:
            print(f"❌ Error connecting to database: {e}")
            raise

    def __del__(self):
        """Close database connection when object is destroyed"""
        if self.should_close_connection and self.db:
            try:
                self.db.close()
                print("✅ Database connection closed")
            except:
                pass

    def get_rental_data(self):
        """Fetch all rental data with related information"""
        if not self.db:
            print("⚠️ No database connection - returning empty data")
            return []

        try:
            cursor = self.db.cursor()
            query = """
                SELECT 
                    r.RentalID,
                    c.FullName,
                    car.Brand,
                    r.DateRented,
                    r.DueDate,
                    r.DateReturned,
                    r.TotalPrice,
                    r.Status,
                    COALESCE(a.Username, 'N/A') as ProcessedBy
                FROM rental r
                JOIN customer c ON r.CustomerID = c.CustomerID
                JOIN cartable car ON r.CarID = car.CarID
                LEFT JOIN accounts a ON r.ProcessedBy = a.AccountID
                ORDER BY r.DateRented DESC
            """
            cursor.execute(query)
            results = cursor.fetchall()
            cursor.close()
            print(f"✅ Fetched {len(results)} rental records from database")
            return results if results else []
        except Exception as e:
            print(f"❌ Error fetching rental data: {e}")
            import traceback
            traceback.print_exc()
            return []

    def get_service_data(self):
        """Fetch all service booking data with related information"""
        if not self.db:
            print("⚠️ No database connection - returning empty data")
            return []

        try:
            cursor = self.db.cursor()
            query = """
                SELECT 
                    sb.BookingID,
                    c.FullName,
                    s.ServiceType,
                    sb.ServiceDate,
                    sb.TotalCost,
                    sb.Status,
                    COALESCE(a.Username, 'N/A') as ProcessedBy
                FROM service_booking sb
                JOIN customer c ON sb.CustomerID = c.CustomerID
                JOIN service s ON sb.ServiceID = s.ServiceID
                LEFT JOIN accounts a ON sb.ProcessedBy = a.AccountID
                ORDER BY sb.ServiceDate DESC
            """
            cursor.execute(query)
            results = cursor.fetchall()
            cursor.close()
            print(f"✅ Fetched {len(results)} service booking records from database")
            return results if results else []
        except Exception as e:
            print(f"❌ Error fetching service data: {e}")
            import traceback
            traceback.print_exc()
            return []

    def get_rental_monthly_stats(self, start_date=None, end_date=None):
        """Get monthly rental statistics with optional date filter"""
        if not self.db:
            print("⚠️ No database connection - returning empty monthly stats")
            return []

        try:
            cursor = self.db.cursor()

            if start_date and end_date:
                query = """
                    SELECT 
                        DATE_FORMAT(DateRented, '%Y-%m') as month,
                        COUNT(*) as count,
                        COALESCE(SUM(TotalPrice), 0) as revenue
                    FROM rental
                    WHERE DateRented BETWEEN %s AND %s
                    GROUP BY DATE_FORMAT(DateRented, '%Y-%m')
                    ORDER BY month
                """
                cursor.execute(query, (start_date, end_date))
            else:
                query = """
                    SELECT 
                        DATE_FORMAT(DateRented, '%Y-%m') as month,
                        COUNT(*) as count,
                        COALESCE(SUM(TotalPrice), 0) as revenue
                    FROM rental
                    WHERE DateRented >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
                    GROUP BY DATE_FORMAT(DateRented, '%Y-%m')
                    ORDER BY month
                """
                cursor.execute(query)

            results = cursor.fetchall()
            cursor.close()
            print(f"✅ Fetched {len(results)} months of rental statistics")
            return results if results else []
        except Exception as e:
            print(f"❌ Error fetching rental monthly stats: {e}")
            import traceback
            traceback.print_exc()
            return []

    def get_service_monthly_stats(self, start_date=None, end_date=None):
        """Get monthly service statistics with optional date filter"""
        if not self.db:
            print("⚠️ No database connection - returning empty monthly stats")
            return []

        try:
            cursor = self.db.cursor()

            if start_date and end_date:
                query = """
                    SELECT 
                        DATE_FORMAT(ServiceDate, '%Y-%m') as month,
                        COUNT(*) as count,
                        COALESCE(SUM(TotalCost), 0) as revenue
                    FROM service_booking
                    WHERE ServiceDate BETWEEN %s AND %s
                    GROUP BY DATE_FORMAT(ServiceDate, '%Y-%m')
                    ORDER BY month
                """
                cursor.execute(query, (start_date, end_date))
            else:
                query = """
                    SELECT 
                        DATE_FORMAT(ServiceDate, '%Y-%m') as month,
                        COUNT(*) as count,
                        COALESCE(SUM(TotalCost), 0) as revenue
                    FROM service_booking
                    WHERE ServiceDate >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH)
                    GROUP BY DATE_FORMAT(ServiceDate, '%Y-%m')
                    ORDER BY month
                """
                cursor.execute(query)

            results = cursor.fetchall()
            cursor.close()
            print(f"✅ Fetched {len(results)} months of service statistics")
            return results if results else []
        except Exception as e:
            print(f"❌ Error fetching service monthly stats: {e}")
            import traceback
            traceback.print_exc()
            return []

    def calculate_rental_summary(self, data):
        """Calculate summary statistics for rentals"""
        total = len(data)
        completed = sum(1 for r in data if str(r[7]).lower() == 'completed')
        active = sum(1 for r in data if str(r[7]).lower() in ['active', 'pending', 'renting'])
        revenue = sum(float(r[6]) for r in data if r[6] is not None)

        return {
            'total': total,
            'completed': completed,
            'active': active,
            'revenue': revenue
        }

    def calculate_service_summary(self, data):
        """Calculate summary statistics for services"""
        total = len(data)
        completed = sum(1 for s in data if str(s[5]).lower() == 'completed')
        pending = sum(1 for s in data if str(s[5]).lower() in ['pending', 'confirmed'])
        revenue = sum(float(s[4]) for s in data if s[4] is not None)

        return {
            'total': total,
            'completed': completed,
            'pending': pending,
            'revenue': revenue
        }