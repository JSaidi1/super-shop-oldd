from typing import List
import psycopg2
from super_shop.models.customer import Customer
from super_shop.repositories.customer_repository import CustomerRepository



class PostgresCustomerRepository(CustomerRepository):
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
                        CREATE TABLE IF NOT EXISTS super_shop_schema.customers (
                            customer_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                            first_name VARCHAR(50) NOT NULL,
                            last_name VARCHAR(50) NOT NULL,
                            email VARCHAR(100) NOT NULL UNIQUE,
                            created_at TIMESTAMP NOT NULL DEFAULT NOW()
                        );
                    """)
        except Exception as e:
            print(f"[KO]: Error when trying to create the 'customers' table: {e}")
        finally:
            conn.close()

    # ======================================================================================
    #                       ---------- Custom queries ----------
    # ======================================================================================
    def list_customers_by_creation_date(self) -> List[Customer] | None:
        conn = self._get_connection()
        try:
            with conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT * 
                        FROM super_shop_schema.customers 
                        ORDER BY created_at ASC
                        """
                    )                        
                    rows = cur.fetchall()
                    if rows:
                        return [Customer(customer_id=r[0], first_name=r[1], last_name=r[2], email=r[3], created_at=r[4]) for r in rows]
                    return None
        except Exception as e:
            print(f"[KO]: Error when trying to 'List all customers ordered by account creation date (from oldest to newest)': {e}")
            return None
        finally:
            conn.close()




