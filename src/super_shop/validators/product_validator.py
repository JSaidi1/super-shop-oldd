from decimal import Decimal

#from config import settings
from super_shop.utils.utils_string_fncs import is_integer, is_number, is_string

# from repositories.product_repository import ProductRepository
# from repositories.product_repository_imp import PostgresProductRepository
# from services.product_service import ProductService

# ====================================================================
#                             CONFIG.
# ====================================================================
# # ———— DATA SOURCE NAME ——————————————
# DSN = settings.DSN
# # ———— REPOSITORIE ———————————————————
# PRODUCT_REPO: ProductRepository = PostgresProductRepository(DSN)
# # ———— SERVICE ———————————————————————
# PRODUCT_SERVICE = ProductService(PRODUCT_REPO)

# ====================================================================
#                        VALIDATION FUNCTIONS
# ====================================================================
def validate_product_id(product_id, existing_ids=None):
    """
    Validate the product id based on the following conditions:
        - product id must not be Null (None).
        - product id must be integer.
        - product id must be > 0.
        - product id must be unique (if a list or set of existing ids is provided).
    Args:
        product_id (any): The id of the product to validate.
        existing_ids (list/set, optional): A collection of existing product ids. Defaults to None.
    Raises:
        ValueError: If any validation fails.
    Returns:
        bool: True if the product id is valid.
    """
    # === product id must not be Null (None):
    if not product_id:
        raise ValueError("Error: Product id cannot be Null (None).")
    # === product id must be integer:
    if not is_integer(product_id):
        raise ValueError("Error: Product id must be an integer.")
    # === product id must be > 0:
    if product_id <= 0:
        raise ValueError("Error: Product id must be > 0.")
    # === product id must be unique (if a list or set of existing ids is provided):
    # -- get existing ids list
    #existing_ids = PRODUCT_SERVICE.list_products_id()
    # -- check
    if existing_ids is not None and product_id in existing_ids:
        raise ValueError(f"Error: Product id already exists: '{product_id}'")
    return True


def validate_product_name(name, existing_names=None):
    """
    Validate the product name based on the following conditions:
        - Name must not be Null (None).
        - Name must be a string.
        - Name length must be 50 or less.
        - Name must be unique (if a list or set of existing names is provided).
    Args:
        name (any): The name of the product to validate.
        existing_names (list/set, optional): A collection of existing product names. Defaults to None.
    Raises:
        ValueError: If any validation fails.
    Returns:
        bool: True if the product name is valid.
    """
    # === Name must not be Null (None) or empty (if it s a string):
    if name is None or str(name).strip() == "":
        raise ValueError("Error: Product name cannot be empty.")
    # === Name must be a string:
    if is_string(name) == False:
        raise ValueError("Error: Product name must be a string.")
    # === Name length must be 50 or less:
    if len(name) > 50:
        raise ValueError("Error: Product name length must not exceed 50 chars.")
    # === Name must be unique (if a list or set of existing names is provided):
    # -- get existing names list
    #existing_names = PRODUCT_SERVICE.list_products_name()
    # -- check
    if existing_names is not None and name in existing_names:
        raise ValueError(f"Error: Product name already exists: '{name}'")
    return True


def validate_product_price(price):
    """
    Validate the product name based on the following conditions:
        - Price must not be Null (None).
        - Price must be a decimal (max 10 digits including max 2 digits after decimal point).
        - Price must be > 0.
    Args:
        price (any): The price of the product to validate.
    Raises:
        ValueError: If any validation fails.
    Returns:
        bool: True if the price is valid.
    """
    # === Price must not be Null (None):
    if not price:
        raise ValueError("Error: Product price cannot be Null (None).")
    # === Price must be a decimal (max 10 digits including max 2 digits after decimal point):
    # -- check if it's a number
    if is_number(price) == False:
        raise ValueError(f"Error: Product price must be a number: {price}")
    # -- convert to decimal safely
    price = Decimal(price)
    # -- checks
    sign, digits, exponent = price.as_tuple()
    digits_count = len(digits)
    decimals = -exponent if exponent < 0 else 0
    if decimals > 2:
        raise ValueError("Error: Product price precision must be 2 or less.") 
    if digits_count > 10:
        raise ValueError("Error: Product price must contain max 10 digits.")
    # === Price must be > 0:
    if price <= 0:
        raise ValueError("Error: Price must be > 0.") 
    return True
    

def validate_product_available_stock(available_stock):
    """
    Validate the product available stock based on the following conditions:
        - Available stock must not be Null (None).
        - Available stock nust be an integer.
        - Available stock must be >= 0.
    Args:
        available_stock (any): Available stock of the product to validate.
    Raises:
        ValueError: If any validation fails.
    Returns:
        bool: True if the Available stock is valid.
    """
    # === Available stock must not be Null (None):
    if not available_stock:
        raise ValueError("Error: Product available stock cannot be Null (None).")
    # === Available stock must be an integer:
    if not is_integer(available_stock):
        raise ValueError("Error: Product available stock must be an integer.")
    # === Available stock must be >= 0:
    if available_stock < 0:
        raise ValueError("Error: Product available stock must be >= 0.")
    return True


def validate_product_category_id_fk(category_id):
    """
    Validate the product category id (fk) based on the following conditions:
        - Category id must not be Null (None).
        - Category id stock nust be an integer.
        - Category id stock must be >= 0.
    Args:
        category_id (any): Category id of the product to validate.
    Raises:
        ValueError: If any validation fails.
    Returns:
        bool: True if the Available stock is valid.
    """
    # === Category id must not be None or an empty string:
    if not category_id:
        raise ValueError("Error: Product category id (fk) cannot be Null (None).")
    # === Category id nust be an integer:
    if not is_integer(category_id):
        raise ValueError("Error: Product category id (fk) must be an integer.")
    # === Category id must be >= 0:
    if category_id < 0:
        raise ValueError("Error: Product category id (fk) must be >= 0.")
    return True

if __name__ == "__main__":
    print("in product_validator.py")