# Django Inventory System

This is a Django REST Framework project for managing an inventory with two apps:

- **Suppliers**: Manage supplier information
- **Purchase**: Manage purchase entries linked to suppliers

## Features
- CRUD APIs for suppliers and purchases
- Uses Django REST Framework
- Includes `requirements.txt` for easy package installation

## Installation
1. Clone the repo:
git clone https://github.com/nee800/inventory-drf.git
2. Create a virtual environment and activate it
3. Install dependencies: **pip install -r requirements.txt**
4. Run migrations: **python manage.py migrate**
5. Run the server: **python manage.py runserver**