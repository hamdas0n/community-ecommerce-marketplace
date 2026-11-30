# Community E-Commerce Marketplace

A web-based, community-focused multi-vendor e-commerce platform developed as an academic Software Engineering project at Iconic Open University.

The project aims to improve the online visibility of local businesses by providing a centralised digital marketplace where vendors can showcase and manage their products while customers can discover products and place orders.

## Project Objectives

- Provide a platform where vendors can register and manage product listings.
- Enable customers to browse products and place online orders.
- Support vendor management of products and customer orders.
- Demonstrate an online checkout process using payment simulation.
- Improve accessibility between local businesses and customers through a centralised marketplace.

## Key Features

### Customer
- User registration and login.
- Browse and search available products.
- View product details.
- Add, update and remove items from the shopping cart.
- Proceed through checkout and place orders.
- Access order history.

### Vendor
- Vendor registration.
- Manage product listings.
- Add, edit and delete products.
- Manage customer orders through a vendor dashboard.

### Administrator
- Administrative management of users, vendors, products and categories.
- Access to Django's administrative interface.

### Payments
- Payment simulation to demonstrate the checkout and transaction process.
- No live payment gateway is currently integrated.

## Technology Stack

| Area | Technologies |
|---|---|
| Backend | Python, Django |
| Database | MySQL |
| Frontend | HTML5, CSS3, JavaScript, Bootstrap |
| Development tools | Git, GitHub, Figma |

## Project Structure

The application is organised into Django applications:

- `accounts/` – User accounts, authentication and role management.
- `products/` – Product and category management.
- `vendors/` – Vendor-related functionality.
- `cart/` – Shopping cart and checkout.
- `orders/` – Order management.
- `payments/` – Payment simulation and related functionality.
- `mysite/` – Main Django project configuration, templates and static files.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_DIRECTORY
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root, using `.env.example` as a reference.

Provide your own values for the Django secret key and MySQL database credentials.

Do not commit your actual `.env` file or expose database credentials.

### 5. Set up the MySQL database

Create the database specified in your `.env` configuration and ensure your MySQL server is running.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## Project Limitations and Future Improvements

The current application is a functional academic prototype rather than a commercial-scale marketplace.

Potential future improvements include:

- Integration of a live payment gateway.
- Mobile application development.
- Delivery and