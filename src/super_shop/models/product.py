from decimal import Decimal
from super_shop.validators.product_validator import validate_product_available_stock, validate_product_category_id_fk, validate_product_id, validate_product_name, validate_product_price

class Product:
    """
    Represents a product record in the database.

    This class models the `products` table and encapsulates the data
    and behavior related to a product.
    """
    def __init__(self, name:str, price:Decimal, available_stock:int, category_id:int, product_id:int=None): # product_id is optional (auto-generated primary key in DB)
        if validate_product_id(product_id):
            self._product_id = product_id
        if validate_product_name(name):
            self._name = name
        if validate_product_price(price):
            self._price = price
        if validate_product_available_stock(available_stock):
            self._available_stock = available_stock
        if validate_product_category_id_fk(category_id):
            self._category_id = category_id
        
    @property
    def product_id(self):
        return self.product_id
    
    @product_id.setter
    def product_id(self, value):
        if validate_product_id(value):
            self._product_id = value

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if validate_product_name(value):
            self._name = value        

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value): 
        if validate_product_price(value):
            self._price = value
    
    @property
    def available_stock(self):
        return self._available_stock
    
    @available_stock.setter
    def available_stock(self, value): 
        if validate_product_available_stock(value):
            self._available_stock = value
    
    @property
    def category_id(self):
        return self._category_id
    
    @category_id.setter
    def category_id(self, value): 
        if validate_product_category_id_fk(value):
            self._category_id = value


    def __str__(self):
        return f"Product(product_id={self._product_id}, name={self._name}, price={self._price}, available_stock={self._available_stock}, category_id={self._category_id})"



