from abc import ABC, abstractmethod
from typing import List
from super_shop.models.product import Product

class ProductRepository(ABC):

    # ======================================================================================
    #                       ---------- Custom queries ----------
    # ======================================================================================
    @abstractmethod
    def list_products_names_and_prices_sorted_by_price(self) -> list[tuple[str, float]] | None:
        """
        List all products (product name and price) ordered by descending price.
        Args:
            None: This method does not accept any arguments.
        Returns:
            list: Sorted list of (name, price) by descending price or None if no row found or if no success.
        """
        pass
    
    @abstractmethod
    def list_products_with_price_above(self, min_price: float) -> List[Product] | None:
        """
        List all products which price is above a certain price.
        Args:
            min_price (float):
        Returns:
            List[Product]: Products which price is above a certain price or None if no product found or if no success.
        """
        pass

    @abstractmethod
    def list_products_by_category(self, category_name: str, ignore_case: bool=False) -> List[Product] | None:
        """
        List products witch belong to a certain category.
        Args:
            category_name (str): The category name
            ignore_case (bool): To search products with category in case-sensitive or not
        Returns:
            List[Product]: Products which category is on argument or None if no product found or if no success.
        """
        pass
    
    @abstractmethod
    def list_products_name(self) -> List[str] | None:
        """
        List products names.
        Args:
            None: This method does not accept any arguments.
        Returns:
            List[Product]: Products which category is on argument or None if no product found or if no success.
        """
        pass

    @abstractmethod
    def list_products_id(self) -> List[int] | None:
        """
        List products ids.
        Args:
            None: This method does not accept any arguments.
        Returns:
            List[ids]: Product ids or None if no product found or if no success.
        """
        pass

    @abstractmethod
    def list_products_id(self) -> List[int] | None:
        """
        List products names.
        Args:
            None: This method does not accept any arguments.
        Returns:
            List: Product names or None if no product found or if no success.
        """
        pass 

    # def list_products_never_sold(self) -> List[Product] | None:
    #     """
    #     List products witch never sold.
    #     Args:
    #     Returns:
    #         List[Product]: List products witch never sold or None if no product found or if no success.
    #     """
    #     pass

    # def list_products_top_best_selling(self, top_nbr: int) -> List[Product] | None:
    #     """
    #     List products witch are on top best-selling (limit is top_nbr).
    #     Args:
    #         top_nbr (int): The number of products to return
    #     Returns:
    #         List[Product]: List products witch are on top best-selling (limit is top_nbr) or None if no product found or if no success.
    #     """
    #     pass

    # def list_products_with_revenue_below(self, max_revenue: float) -> List[Tuple[int, str, float]]  | None:
    #     """
    #     List of Products that generated less than max_revenue in total revenue.
    #     Args:
    #         max_revenue (float): Search will be based on it
    #     Returns:
    #         List[Product]: List of Products that generated less than max_revenue in total revenue or None if no product found or if no success.
    #     """
    #     pass