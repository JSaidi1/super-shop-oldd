from typing import List
from super_shop.repositories.product_repository import ProductRepository
from super_shop.models.product import Product


class ProductService:
    """
    A service class responsible for handling business logic related to `products`.
    The `ProductService` interacts with the `ProductRepository` to manage the CRUD/Custom queries
    operations for `products`, such as adding, updating, ...
    It also includes some basic business logic.
    Attributes:
        product_repository (`ProductRepository`): An instance of the ProductRepository
                                                used to access and manipulate product data.
    """
    def __init__(self, product_repository: ProductRepository):
        self.product_repository = product_repository

    def list_products_names_and_prices_sorted_by_price(self) -> list[tuple[str, float]] | None:
        return self.product_repository.list_products_names_and_prices_sorted_by_price()
    
    def list_products_with_price_above(self, min_price: float) -> List[Product] | None:
        return self.product_repository.list_products_with_price_above(min_price)

    def list_products_by_category(self, category_name: str, ignore_case: bool=False) -> List[Product] | None:
        return self.product_repository.list_products_by_category(category_name, ignore_case)
    
    def list_products_name(self) -> List[str] | None:
        return self.product_repository.list_products_name()
    
    def list_products_id(self) -> List[int] | None:
        return self.product_repository.list_products_ids()