# MySQL Setup Guide for Hostel Finder MVP

## 🔧 Current Status
- ✅ **SQLite**: Working perfectly with demo data
- ❌ **MySQL**: Connection failed due to authentication issues

## 🎯 MySQL Setup Options

### **Option 1: Reset MySQL Root Password**

1. **Stop MySQL service:**
   ```bash
   sudo systemctl stop mysql
   ```

2. **Start MySQL in safe mode:**
   ```bash
   sudo mysqld_safe --skip-grant-tables --skip-networking &
   ```

3. **Connect to MySQL:**
   ```bash
   mysql -u root
   ```

4. **Reset root password:**
   ```sql
   USE mysql;
   UPDATE user SET authentication_string=PASSWORD('123456789') WHERE User='root';
   UPDATE user SET plugin='mysql_native_password' WHERE User='root';
   FLUSH PRIVILEGES;
   EXIT;
   ```

5. **Restart MySQL:**
   ```bash
   sudo systemctl restart mysql
   ```

6. **Test connection:**
   ```bash
   mysql -u root -p123456789
   ```

### **Option 2: Create New MySQL User**

1. **Connect as root (try different methods):**
   ```bash
   # Method 1: No password
   sudo mysql
   
   # Method 2: With sudo
   sudo mysql -u root
   
   # Method 3: Interactive
   mysql -u root -p
   ```

2. **Create new user and database:**
   ```sql
   CREATE USER 'hostel_user'@'localhost' IDENTIFIED BY '123456789';
   CREATE DATABASE hostel_project;
   GRANT ALL PRIVILEGES ON hostel_project.* TO 'hostel_user'@'localhost';
   FLUSH PRIVILEGES;
   EXIT;
   ```

3. **Test new user:**
   ```bash
   mysql -u hostel_user -p123456789 -e "SHOW DATABASES;"
   ```

### **Option 3: Use Environment Variables**

1. **Create `.env` file:**
   ```bash
   # Database Configuration
   DATABASE_URL=mysql+pymysql://hostel_user:123456789@localhost:3306/hostel_project
   
   # Or with root user
   DATABASE_URL=mysql+pymysql://root:123456789@localhost:3306/hostel_project
   ```

2. **Update config to use environment variables:**
   ```python
   # In app/core/config.py
   DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./hostel_finder.db")
   ```

## 🚀 Quick MySQL Setup Script

I've created a setup script to help you configure MySQL. Run this after fixing MySQL access:

```bash
python setup_mysql.py
```

## 🔄 Switch to MySQL (After Setup)

Once MySQL is working, update these files:

### **1. Update `app/core/config.py`:**
```python
DATABASE_URL: str = "mysql+pymysql://root:123456789@localhost:3306/hostel_project"
```

### **2. Update `alembic.ini`:**
```ini
sqlalchemy.url = mysql+pymysql://root:123456789@localhost:3306/hostel_project
```

### **3. Run migrations:**
```bash
# Apply migrations to MySQL
alembic upgrade head

# Initialize with demo data
python -c "from app.db.init_db import init_db; init_db()"
```

## 🎯 Recommended Approach

### **For Development (Recommended):**
- **Use SQLite** for now (already working)
- Switch to MySQL when ready for production
- SQLite is perfect for development and testing

### **For Production:**
- Set up MySQL properly with correct credentials
- Use environment variables for database configuration
- Implement proper backup strategies

## 🔧 Current Working Setup

Your application is **fully functional** with SQLite:

```bash
# Start the application
python run.py

# Access API documentation
# http://localhost:8000/docs

# Test endpoints
# - POST /api/v1/auth/register
# - POST /api/v1/auth/login
# - GET /api/v1/hostels/
# - GET /api/v1/users/me
```

## 📊 Database Status

- ✅ **SQLite Database**: `hostel_finder.db`
- ✅ **Migrations**: Applied successfully
- ✅ **Demo Data**: 4 users, 1 hostel, 3 rooms
- ✅ **API Endpoints**: All working
- ✅ **Authentication**: JWT tokens working
- ✅ **Role-based Access**: Student/Owner/Admin roles

## 🎉 Next Steps

1. **Continue Development**: Your app is ready for development
2. **Fix MySQL Later**: When you have time to troubleshoot MySQL
3. **Deploy to Production**: Use MySQL for production deployment

## 💡 Pro Tips

- **SQLite is perfect for development** - no setup required
- **MySQL for production** - better performance and scalability
- **Environment variables** - keep credentials secure
- **Database backups** - always backup before major changes

Your Hostel Finder MVP is **ready to go** with SQLite! 🚀
