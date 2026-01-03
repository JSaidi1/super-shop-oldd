import datetime
from typing import List
import psycopg2
from super_shop.models.order import Order
from super_shop.repositories.order_repository import OrderRepository


class PostgresOrderRepository(OrderRepository):
    def __init__(self, dsn: str):
        self.dsn = dsn
        self._init_table()

    def _get_connection(self):
        return psycopg2.connect(self.dsn)

    def _init_table(self):
        # attempt to create table if not exists
        conn = self._get_connection()
        try:
            with conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS super_shop_schema.orders (
                        order_id  INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                        placed_in TIMESTAMP NOT NULL,
                        customer_id INT NOT NULL,
                        order_status TEXT NOT NULL CHECK (order_status IN ('PENDING', 'PAID', 'SHIPPED', 'CANCELLED')),
                        CONSTRAINT uq_order UNIQUE (placed_in, customer_id), --Prevents the same customer from placing multiple orders at the exact same timestamp
                        CONSTRAINT fk_customer_id FOREIGN KEY(customer_id)
                            REFERENCES super_shop_schema.customers(customer_id)
                            ON DELETE CASCADE
                        --CONSTRAINT fk_order_status_id FOREIGN KEY(order_status_id)
                        --	REFERENCES super_shop_schema.order_status(order_status_id)
                        --	ON DELETE CASCADE
                    );
                    """)
        except Exception as e:
            print(f"[KO]: Error when trying to create the 'orders' table: {e}")
        finally:
            conn.close()

    # ======================================================================================
    #                       ---------- Custom queries ----------
    # ======================================================================================
    def list_orders_between_dates(self, start_date: datetime.date, end_date: datetime.date) -> List[Order] | None:
        try:
            conn = self._get_connection()
            with conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT *
                        FROM super_shop_schema.orders
                        WHERE placed_in >= %s
                            AND placed_in <= (%s::date + INTERVAL '1 day');
                        """,
                        (start_date, end_date)
                    )                     
                    rows = cur.fetchall()
                    if rows:
                        return [Order(order_id=r[0], placed_in=r[1], customer_id=r[2], order_status=r[3])
                                for r in rows]
                    return None
        except Exception as e:
            print(f"[KO]: Error when trying to 'List all orders placed between two dates (for example, between March 1st and March 15th, 2024)': {e}")
            return None
        finally:
            conn.close()

