"""
Script to create an admin user for the Genetic Disorder Prediction System
Run this script once to create the default admin account
"""

import os
import sys
import django

# Setup Django environment
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Monogenic_Genetic_Disorder.settings')
django.setup()

from admins.models import AdminModel

def create_admin():
    """Create default admin user"""
    try:
        # Check if admin already exists
        if AdminModel.objects.filter(username='admin').exists():
            print("Admin user already exists!")
            admin = AdminModel.objects.get(username='admin')
            print(f"Username: {admin.username}")
            print(f"Email: {admin.email}")
            return

        # Create new admin
        admin = AdminModel.objects.create(
            username='admin',
            password='admin',  # Will be hashed automatically by the model
            email='admin@geneticdisorder.com'
        )

        print("SUCCESS: Admin user created successfully!")
        print(f"Username: admin")
        print(f"Password: admin")
        print(f"Email: {admin.email}")
        print("\nPlease login with these credentials and change the password.")

    except Exception as e:
        print(f"ERROR: Error creating admin user: {e}")

if __name__ == '__main__':
    create_admin()
