from abc import ABC, abstractmethod
import datetime
from typing import List
from super_shop.models.order import Order

class OrderRepository(ABC):

    # ======================================================================================
    #                       ---------- Custom queries ----------
    # ======================================================================================
    @abstractmethod
    def list_orders_between_dates(start_date: datetime.date, end_date: datetime.date) -> List[Order] | None:
        """
        List all orders placed between two dates (for example, between March 1st and March 15th, 2024).
        
        Args:
            start_date (datetime)
            end_date (datetime)
        Returns:
            List[Order]: A list of orders or None if no order found or if no success.
        """
        pass
