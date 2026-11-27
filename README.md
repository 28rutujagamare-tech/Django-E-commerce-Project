# Django E-Commerce Web Application

## Project Overview

A full-stack E-Commerce Web Application developed using Python and Django. The application allows customers to browse products, manage their shopping carts, place orders, and make online payments.

It also provides shopkeeper functionality for managing products and handling customer orders.

## Features

### Customer Features
- User registration and login
- Browse and search products
- View product details
- Add products to shopping cart
- Manage product quantities
- Place orders
- Online payment integration using Razorpay
- View order details and order history
- Manage customer profile

### Shopkeeper Features
- Shopkeeper dashboard
- Add, update, and manage products
- Upload product images
- Manage customer orders
- View order information

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, Bootstrap, JavaScript
- **Database:** MySQL
- **Payment Gateway:** Razorpay
- **Tools:** VS Code, Git, GitHub

## Project Setup

### 1. Clone the Repository

```bash
git clone https://github.com/28rutujagamare-tech/Django-E-commerce-Project.git
```

### 2. Navigate to the Project Directory

```bash
cd Django-E-commerce-Project
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```
### 6. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE ecommerce_db;


Never upload your actual credentials to GitHub.

### 7. Apply Migrations

```bash
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/

## Payment Integration

The application integrates Razorpay to support online payments.

- Razorpay payment checkout
- Payment order creation
- Payment verification

## Future Improvements

- Add product reviews and ratings
- Improve product filtering and sorting
- Integrate order tracking
- Deploy the application to a cloud platform

## Author

**Rutuja Gamare**

Python Developer | Django | Web Application Development

GitHub: https://github.com/28rutujagamare-tech
