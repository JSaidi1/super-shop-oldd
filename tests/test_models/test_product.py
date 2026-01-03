import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "src"))) # .../src/*
import pytest
from super_shop.models.product import Product

# === Constructor test ===
# name:str, price:Decimal, available_stock:int, category_id:int, product_id:int=None
def test_product_invalid_name():
    # === Test: 'name' must not be Null:
    with pytest.raises(ValueError) as excinfo:
        Product("", 20.5, 200, 1, 1)
    assert str(excinfo.value) == "Error: Product name cannot be empty."
    # === Test: 'name' must not be Null empty:
    with pytest.raises(ValueError) as excinfo:
        Product(None, 20.5, 200, 1, 1)
    assert str(excinfo.value) == "Error: Product name cannot be empty."
    # === Test: 'name' must be a string:
    with pytest.raises(ValueError) as excinfo:
        Product(1, 20.5, 200, 1, 1)
    assert str(excinfo.value) == "Error: Product name must be a string."
    with pytest.raises(ValueError) as excinfo:
        Product(1.5, 20.5, 200, 1, 1)
    assert str(excinfo.value) == "Error: Product name must be a string."
    with pytest.raises(ValueError) as excinfo:
        Product(-2, 20.5, 200, 1, 1)
    assert str(excinfo.value) == "Error: Product name must be a string."
    # === Test: Name length must be 50 or less:
    with pytest.raises(ValueError) as excinfo:
        Product("lllllllllllllllllllllllllllllllllllllllllllllllllll", 20.5, 200, 1, 1) # 51
    assert str(excinfo.value) == "Error: Product name length must not exceed 50 chars."
    






