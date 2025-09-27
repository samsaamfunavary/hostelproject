# Hostel Finder MVP - Database Migrations Guide

## 🎯 Overview

This project uses **Alembic** for database migrations, allowing you to manage database schema changes in a version-controlled, reversible way.

## 📁 Migration Structure

```
alembic/
├── versions/                    # Migration files
│   ├── 1f051f653377_initial_migration_hostel_finder_mvp_.py
│   └── 0260720498f7_create_hostel_finder_mvp_tables.py
├── env.py                      # Alembic environment configuration
└── README                      # Alembic documentation

alembic.ini                     # Alembic configuration
migrate.py                      # Migration management script
```

## 🚀 Quick Start

### 1. **Initialize Database**
```bash
# Create database and populate with demo data
python migrate.py init
```

### 2. **Check Migration Status**
```bash
# Show current database revision
python migrate.py current

# Show migration history
python migrate.py history
```

### 3. **Create New Migration**
```bash
# After making model changes
python migrate.py create "Add new field to users table"
```

### 4. **Apply Migrations**
```bash
# Upgrade to latest migration
python migrate.py upgrade

# Downgrade to previous migration
python migrate.py downgrade

# Downgrade to specific revision
python migrate.py downgrade 1f051f653377
```

## 📋 Available Commands

### **Migration Management Script (`migrate.py`)**

| Command | Description | Example |
|---------|-------------|---------|
| `init` | Initialize database with demo data | `python migrate.py init` |
| `create <message>` | Create new migration | `python migrate.py create "Add user preferences"` |
| `upgrade` | Apply all pending migrations | `python migrate.py upgrade` |
| `downgrade [rev]` | Rollback migrations | `python migrate.py downgrade base` |
| `history` | Show migration history | `python migrate.py history` |
| `current` | Show current revision | `python migrate.py current` |

### **Direct Alembic Commands**

| Command | Description |
|---------|-------------|
| `alembic upgrade head` | Apply all migrations |
| `alembic downgrade base` | Rollback all migrations |
| `alembic revision --autogenerate -m "message"` | Create auto-generated migration |
| `alembic revision -m "message"` | Create empty migration |
| `alembic current` | Show current revision |
| `alembic history` | Show migration history |

## 🔄 Migration Workflow

### **1. Making Schema Changes**

1. **Modify your models** in `app/models/`
2. **Create migration**:
   ```bash
   python migrate.py create "Description of changes"
   ```
3. **Review the generated migration** in `alembic/versions/`
4. **Apply the migration**:
   ```bash
   python migrate.py upgrade
   ```

### **2. Example: Adding a New Field**

```python
# In app/models/user.py
class User(Base):
    # ... existing fields ...
    last_login = Column(DateTime, nullable=True)  # New field
```

```bash
# Create migration
python migrate.py create "Add last_login field to users"

# Apply migration
python migrate.py upgrade
```

### **3. Example: Creating a New Table**

```python
# In app/models/notification.py
class Notification(Base):
    __tablename__ = "notifications"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    message = Column(Text, nullable=False)
    read = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
```

```bash
# Create migration
python migrate.py create "Add notifications table"

# Apply migration
python migrate.py upgrade
```

## 🗃️ Current Database Schema

### **Tables Created by Migrations**

1. **users** - User accounts with roles (student/owner/admin)
2. **hostels** - Hostel listings with verification status
3. **rooms** - Room details within hostels
4. **reviews** - User reviews and ratings
5. **interaction_log** - Student-hostel interaction tracking
6. **reports** - Hostel reports by students
7. **verification_requests** - Hostel verification requests
8. **favorites** - User favorite hostels

### **Key Features**
- **Foreign Key Constraints** - Proper relationships between tables
- **Indexes** - Optimized queries on frequently accessed columns
- **Enums** - Type-safe gender and role fields
- **Timestamps** - Automatic created_at tracking
- **Nullable Fields** - Flexible optional fields

## 🔧 Configuration

### **Database URL**
The migration system uses the database URL from `app/core/config.py`:
```python
DATABASE_URL: str = "sqlite:///./hostel_finder.db"
```

### **Alembic Configuration**
- **File**: `alembic.ini`
- **Environment**: `alembic/env.py`
- **Auto-imports**: Models are automatically imported for autogeneration

## 🚨 Important Notes

### **1. Always Review Migrations**
- Check generated migration files before applying
- Ensure foreign key constraints are correct
- Verify data type changes won't cause data loss

### **2. Backup Before Major Changes**
```bash
# Backup current database
cp hostel_finder.db hostel_finder_backup.db

# Apply migration
python migrate.py upgrade
```

### **3. Test Migrations**
```bash
# Test on development database first
python migrate.py upgrade

# Verify with test script
python test_db.py
```

### **4. Production Deployment**
```bash
# On production server
alembic upgrade head
```

## 🐛 Troubleshooting

### **Migration Conflicts**
```bash
# Check current state
python migrate.py current

# Show history
python migrate.py history

# Resolve conflicts manually
# Edit migration files as needed
```

### **Failed Migration**
```bash
# Rollback to previous state
python migrate.py downgrade

# Fix the issue
# Recreate migration
python migrate.py create "Fixed migration"
```

### **Database Lock Issues**
```bash
# Ensure no connections are open
# Restart application
# Try migration again
```

## 📚 Best Practices

1. **Descriptive Messages** - Use clear, descriptive migration messages
2. **Small Changes** - Keep migrations focused and small
3. **Test First** - Always test migrations on development data
4. **Backup Data** - Backup before major schema changes
5. **Review Code** - Always review auto-generated migrations
6. **Document Changes** - Update documentation for schema changes

## 🎉 Ready to Use!

Your migration system is now fully configured and ready for development. You can safely make database schema changes and manage them through version control.

### **Next Steps**
1. Make your first schema change
2. Create a migration with `python migrate.py create "Your change"`
3. Apply it with `python migrate.py upgrade`
4. Continue developing with confidence!

## 📞 Support

If you encounter any issues with migrations, check:
1. Database connection settings
2. Model imports in `alembic/env.py`
3. Migration file syntax
4. Foreign key constraint dependencies
