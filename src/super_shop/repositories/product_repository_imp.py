from typing import List
import psycopg2
from super_shop.repositories.product_repository import ProductRepository
from super_shop.models.product import Product


class PostgresProductRepository(ProductRepository):
    def __init__(self, dsn: str):
        self.dsn = dsn
        self._init_table()

    def _get_connection(self):
        return psycopg2.connect(self.dsn)

    def _init_table(self):
        try:
            conn = self._get_connection()
            with conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        CREATE TABLE IF NOT EXISTS super_shop_schema.products (
                            product_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                            name VARCHAR(50) NOT NULL UNIQUE,
                            price NUMERIC(10, 2) NOT NULL CHECK (price > 0),
                            available_stock INT NOT NULL CHECK (available_stock >= 0),
                            category_id INT NOT NULL,
                            CONSTRAINT fk_category_id FOREIGN KEY(category_id)
                                REFERENCES super_shop_schema.categories(category_id)
                                ON DELETE CASCADE
                        );
                    """)
        except Exception as e:
            print(f"[KO]: Error when trying to create the 'products' table: {e}")
        finally:
            conn.close()

    # ======================================================================================
    #                       ---------- Custom queries ----------
    # ======================================================================================
    def list_products_names_and_prices_sorted_by_price(self) -> list[tuple[str, float]] | None:
        try:
            conn = self._get_connection()
            with conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT name, price 
                        FROM super_shop_schema.products
                        ORDER BY price DESC
                        """
                    )
                    rows = cur.fetchall()
                    if rows:
                        return [(r[0], r[1]) for r in rows]
                    return None
        except Exception as e:
            print(f"[KO]: Error when trying to 'List all products (product name and price) ordered by descending price': {e}")
            return None
        finally:
            conn.close()

    def list_products_with_price_above(self, min_price: float) -> List[Product] | None:
        try:
            conn = self._get_connection()
            with conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT * 
                        FROM super_shop_schema.products
                        WHERE price > %s
                        """,
                        (min_price,)
                    )
                    rows = cur.fetchall()
                    if rows:
                        return [Product(product_id=r[0], name=r[1], price=r[2], available_stock=r[3], category_id=r[4]) for r in rows]
                    return None
        except Exception as e:
            print(f"[KO]: Error when trying to 'list products which price is above {min_price}': {e}")
            return None
        finally:
            conn.close()

    def list_products_by_category(self, category_name: str, ignore_case: bool=False) -> List[Product] | None:
        try:
            conn = self._get_connection()
            with conn:
                with conn.cursor() as cur:
                    if ignore_case:
                        cur.execute(
                            """
                            SELECT *
                            FROM super_shop_schema.products
                            WHERE category_id IN (
                                SELECT category_id
                                FROM super_shop_schema.categories
                                WHERE name ILIKE %s
                            );
                            """,
                            (category_name,)
                        )
                    else:
                        cur.execute(
                            """
                            SELECT p.*
                            FROM super_shop_schema.products p
                            LEFT JOIN super_shop_schema.categories c
                                ON p.category_id = c.category_id
                            WHERE c.name = %s
                            """,
                            (category_name,)
                        )
                    rows = cur.fetchall()
                    if rows:
                        return [Product(product_id=r[0], name=r[1], price=r[2], available_stock=r[3], category_id=r[4])
                                for r in rows]
                    return None
        except Exception as e:
            print(f"[KO]: Error when trying to 'list products which category is {category_name}': {e}")
            return None
        finally:
            conn.close()

    def list_products_name(self) -> List[str] | None:
        try:
            conn = self._get_connection()
            with conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT name
                        FROM super_shop_schema.products
                        );
                        """
                    )
                    rows = cur.fetchall()
                    if rows:
                        return [r[1] for r in rows]
                    return None
        except Exception as e:
            print(f"[KO]: Error when trying to 'list products name': {e}")
            return None
        finally:
            conn.close()

    def list_products_id(self) -> List[int] | None:
        try:
            conn = self._get_connection()
            with conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        SELECT product_id
                        FROM super_shop_schema.products
                        );
                        """
                    )
                    rows = cur.fetchall()
                    if rows:
                        return [r[0] for r in rows]
                    return None
        except Exception as e:
            print(f"[KO]: Error when trying to 'list products ids': {e}")
            return None
        finally:
            conn.close()

