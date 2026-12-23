# PetalPod (Petal & Pot)

An online garden shop built with Django and Bootstrap 5.

## Features

- Product catalogue with categories and pagination
- Search by product name or description
- Session-based cart with stock limits
- Voucher codes with percentage discounts
- Checkout through Stripe (test mode)
- Sign-up, login, profile, password change and account deletion
- Order history for logged-in users
- Django admin for managing products and orders

## Run it locally

Needs Python 3.10 or newer.

1. Install the packages: `pip install -r requirements.txt`
2. Set the variables listed in `.env.example` in your terminal. The app does not load a `.env` file by itself.
3. Create the database: `python manage.py migrate`
4. Load the sample products: `python manage.py loaddata catalogue`
5. Create an admin user: `python manage.py createsuperuser`
6. Start it: `python manage.py runserver`

Checkout only works with your own Stripe test keys.

## Known issues

- There are no automated tests yet
