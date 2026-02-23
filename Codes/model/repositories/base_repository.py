"""
Base Repository - Handles database connections
All repositories inherit from this class
"""
import mysql.connector
from mysql.connector import Error
from typing import Optional


class BaseRepository:
    """
    Base class for all repositories
    Provides database connection management
    """
    
    # Database configuration (centralized)
    DB_CONFIG = {
        'host': 'localhost',
        'database': 'silvacrs',
        'user': 'root',
        'password': ''
    }
    
    def get_connection(self):
        """
        Create and return a database connection
        :return: MySQL connection object or None if failed
        """
        try:
            connection = mysql.connector.connect(**self.DB_CONFIG)
            if connection.is_connected():
                return connection
        except Error as e:
            print(f"❌ Database connection error: {e}")
            return None
    
    def execute_query(self, query: str, params: tuple = None, fetch_one: bool = False, 
                     fetch_all: bool = False, commit: bool = False):
        """
        Execute a database query with automatic connection management
        
        :param query: SQL query string
        :param params: Query parameters
        :param fetch_one: Return single result
        :param fetch_all: Return all results
        :param commit: Commit the transaction
        :return: Query result or None
        """
        connection = self.get_connection()
        if connection is None:
            return None
        
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            
            if commit:
                connection.commit()
                result = cursor.rowcount
            elif fetch_one:
                result = cursor.fetchone()
            elif fetch_all:
                result = cursor.fetchall()
            else:
                result = None
            
            return result
            
        except Error as e:
            print(f"❌ Query execution error: {e}")
            return None
            
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def execute_query_simple(self, query: str, params: tuple = None):
        """
        Simple query execution without dictionary cursor
        Used for INSERT operations that need lastrowid
        """
        connection = self.get_connection()
        if connection is None:
            return None, None
        
        try:
            cursor = connection.cursor()
            cursor.execute(query, params or ())
            connection.commit()
            
            last_id = cursor.lastrowid
            rowcount = cursor.rowcount
            
            return last_id, rowcount
            
        except Error as e:
            print(f"❌ Query execution error: {e}")
            return None, None
            
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
