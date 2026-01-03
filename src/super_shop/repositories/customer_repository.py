from abc import ABC, abstractmethod
from typing import List

from super_shop.models.customer import Customer


class CustomerRepository(ABC):

    # ======================================================================================
    #                       ---------- Custom queries ----------
    # ======================================================================================
    @abstractmethod
    def list_customers_by_creation_date(self) -> List[Customer] | None:
        """
        List all customers ordered by account creation date (from oldest to newest).

        Args:
            None: This method does not accept any arguments.
        Returns:
            List[Customer]: A list of customers or None if no customer found or if no success.
        """
        pass
