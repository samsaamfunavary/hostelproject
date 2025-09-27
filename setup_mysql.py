#!/usr/bin/env python3
"""
MySQL Database Setup Script for Hostel Finder MVP
"""
import pymysql
import sys
from app.core.config import settings

def test_mysql_connection(host, port, user, password, database):
    """Test MySQL connection with given credentials"""
    try:
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database
        )
        print(f"✅ MySQL connection successful!")
        print(f"   Host: {host}:{port}")
        print(f"   User: {user}")
        print(f"   Database: {database}")
        connection.close()
        return True
    except Exception as e:
        print(f"❌ MySQL connection failed: {e}")
        return False

def create_database(host, port, user, password, database):
    """Create database if it doesn't exist"""
    try:
        # Connect without specifying database
        connection = pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password
        )
        cursor = connection.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
        print(f"✅ Database '{database}' created successfully!")
        cursor.close()
        connection.close()
        return True
    except Exception as e:
        print(f"❌ Failed to create database: {e}")
        return False

def main():
    """Main setup function"""
    print("🔧 MySQL Database Setup for Hostel Finder MVP")
    print("=" * 50)
    
    # Get current settings
    db_url = settings.DATABASE_URL
    print(f"Current DATABASE_URL: {db_url}")
    
    # Parse the database URL
    if db_url.startswith("mysql+pymysql://"):
        # Extract components from URL
        url_parts = db_url.replace("mysql+pymysql://", "").split("@")
        if len(url_parts) == 2:
            user_pass = url_parts[0].split(":")
            host_db = url_parts[1].split("/")
            
            if len(user_pass) == 2 and len(host_db) == 2:
                user = user_pass[0]
                password = user_pass[1]
                host_port = host_db[0].split(":")
                host = host_port[0]
                port = int(host_port[1]) if len(host_port) > 1 else 3306
                database = host_db[1]
                
                print(f"\n📋 Parsed connection details:")
                print(f"   Host: {host}")
                print(f"   Port: {port}")
                print(f"   User: {user}")
                print(f"   Password: {'*' * len(password)}")
                print(f"   Database: {database}")
                
                # Test connection
                print(f"\n🔌 Testing MySQL connection...")
                if test_mysql_connection(host, port, user, password, database):
                    print(f"\n🎉 MySQL is ready! You can now run migrations.")
                    return True
                else:
                    print(f"\n❌ Connection failed. Please check your MySQL credentials.")
                    print(f"\n💡 Common solutions:")
                    print(f"   1. Make sure MySQL server is running")
                    print(f"   2. Check username and password")
                    print(f"   3. Verify host and port")
                    print(f"   4. Create the database manually")
                    return False
            else:
                print("❌ Invalid database URL format")
                return False
        else:
            print("❌ Invalid database URL format")
            return False
    else:
        print("❌ Not a MySQL database URL")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
