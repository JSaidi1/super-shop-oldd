from typing import List
from super_shop.repositories.customer_repository import CustomerRepository
from super_shop.models.customer import Customer


class CustomerService:
    """
    A service class responsible for handling business logic related to `customers`.
    The `CustomerService` interacts with the `CustomerRepository` to manage the CRUD/Custom queries
    operations for `customers`, such as adding, updating, ...
    It also includes some basic business logic.
    Attributes:
        customer_repository (`CustomerRepository`): An instance of the CustomerRepository
                                                used to access and manipulate customer data.
    """
    def __init__(self, customer_repository: CustomerRepository):
        self.customer_repository = customer_repository

    def list_customers_by_creation_date(self) -> List[Customer] | None:
        return self.customer_repository.list_customers_by_creation_date()