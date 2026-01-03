import datetime
from typing import List
from super_shop.repositories.order_repository import OrderRepository
from super_shop.models.order import Order


class OrderService:
    """
    A service class responsible for handling business logic related to `orders`.
    The `OrderService` interacts with the `OrderRepository` to manage the CRUD/Custom queries
    operations for `orders`, such as adding, updating, ...
    It also includes some basic business logic.
    Attributes:
        order_repository (`OrderRepository`): An instance of the OrderRepository
                                                used to access and manipulate order data.
    """
    def __init__(self, order_repository: OrderRepository):
        self.order_repository = order_repository

    def list_orders_between_dates(self, start_date: datetime.date, end_date: datetime.date) -> List[Order] | None:
        return self.order_repository.list_orders_between_dates(start_date, end_date)