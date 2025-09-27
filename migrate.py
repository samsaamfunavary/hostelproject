#!/usr/bin/env python3
"""
Migration management script for Hostel Finder MVP
"""
import subprocess
import sys
import os

def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}")
        print(f"Error: {e.stderr}")
        return None, e.stderr

def create_migration(message):
    """Create a new migration"""
    print(f"🔄 Creating migration: {message}")
    stdout, stderr = run_command(f"alembic revision --autogenerate -m '{message}'")
    if stdout:
        print(stdout)
    if stderr:
        print(stderr)

def upgrade_database():
    """Upgrade database to latest migration"""
    print("⬆️ Upgrading database to latest migration...")
    stdout, stderr = run_command("alembic upgrade head")
    if stdout:
        print(stdout)
    if stderr:
        print(stderr)

def downgrade_database(revision="base"):
    """Downgrade database to specified revision"""
    print(f"⬇️ Downgrading database to {revision}...")
    stdout, stderr = run_command(f"alembic downgrade {revision}")
    if stdout:
        print(stdout)
    if stderr:
        print(stderr)

def show_migration_history():
    """Show migration history"""
    print("📋 Migration history:")
    stdout, stderr = run_command("alembic history")
    if stdout:
        print(stdout)
    if stderr:
        print(stderr)

def show_current_revision():
    """Show current database revision"""
    print("📍 Current database revision:")
    stdout, stderr = run_command("alembic current")
    if stdout:
        print(stdout)
    if stderr:
        print(stderr)

def main():
    """Main function"""
    if len(sys.argv) < 2:
        print("Usage: python migrate.py <command> [options]")
        print("\nCommands:")
        print("  create <message>    - Create a new migration")
        print("  upgrade            - Upgrade database to latest")
        print("  downgrade [rev]    - Downgrade database (default: base)")
        print("  history            - Show migration history")
        print("  current            - Show current revision")
        print("  init               - Initialize database with demo data")
        return

    command = sys.argv[1].lower()

    if command == "create":
        if len(sys.argv) < 3:
            print("Please provide a migration message")
            return
        message = sys.argv[2]
        create_migration(message)
    
    elif command == "upgrade":
        upgrade_database()
    
    elif command == "downgrade":
        revision = sys.argv[2] if len(sys.argv) > 2 else "base"
        downgrade_database(revision)
    
    elif command == "history":
        show_migration_history()
    
    elif command == "current":
        show_current_revision()
    
    elif command == "init":
        print("🚀 Initializing database with demo data...")
        upgrade_database()
        # Run the database initialization
        os.system("python -c 'from app.db.init_db import init_db; init_db()'")
        print("✅ Database initialized with demo data!")
    
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()
