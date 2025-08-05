import pytest
from pages.product_selection import select_product_and_checkout

@pytest.mark.parametrize("email, country, first_name, last_name, address, street, city, postal_code, phone", [
    ("khurram@gmail.com", "Oman", "Khurram", "Khan", "House no ABC Karachi", "Street 3", "Oman", "756564", "0123456789"),
    ("testuser@example.com", "United Arab Emirates", "Ali", "Raza", "Villa 12 Dubai", "Main Road", "Dubai", "12345", "0501234567")
])
def test_checkout_data_driven(setup, email, country, first_name, last_name, address, street, city, postal_code, phone):
    select_product_and_checkout(
        setup, email, country, first_name, last_name, address, street, city, postal_code, phone
    )