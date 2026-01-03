from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Order:
    placed_in: datetime              # NOT NULL
    customer_id: int                 # NOT NULL, FK to customers (customer_id)
    order_status: str = "PENDING"    # TEXT NOT NULL, must be 'PENDING', 'PAID', 'SHIPPED', 'CANCELLED'
    order_id: Optional[int] = None   # auto-generated primary key

