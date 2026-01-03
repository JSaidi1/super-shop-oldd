from datetime import datetime
from super_shop.config.settings import settings
from super_shop.repositories.customer_repository_imp import PostgresCustomerRepository
from super_shop.repositories.product_repository_imp import PostgresProductRepository
from super_shop.repositories.order_repository_imp import PostgresOrderRepository
from super_shop.repositories.product_repository import ProductRepository
from super_shop.repositories.customer_repository import CustomerRepository
from super_shop.repositories.order_repository import OrderRepository
from super_shop.services.product_service import ProductService
from super_shop.services.customer_service import CustomerService
from super_shop.services.order_service import OrderService


# =================================================================================================================
#                                                  CONFIG.                            
# =================================================================================================================
# ———— DATA SOURCE NAME ——————————————
DSN = settings.DSN
# ———— REPOSITORIES ——————————————————
CUSTOMER_REPO: CustomerRepository = PostgresCustomerRepository(DSN)
PRODUCT_REPO: ProductRepository = PostgresProductRepository(DSN)
ORDER_REPO: OrderRepository = PostgresOrderRepository(DSN)
# ———— SERVICES ——————————————————————
CUSTOMER_SERVICE = CustomerService(CUSTOMER_REPO)
PRODUCT_SERVICE = ProductService(PRODUCT_REPO)
ORDER_SERVICE = OrderService(ORDER_REPO)

# =================================================================================================================
#                                                 FUNCTIONS                            
# =================================================================================================================
def menu():
    return """
    ===================================================== SUPER SHOP ======================================================
    --------------------------------
    ------ Basic SQL Queries -------
    --------------------------------
    1. List all customers ordered by account creation date (from oldest to newest).
    2. List all products (product name and price) ordered by descending price.
    3. List all orders placed between two dates (for example, between March 1st and March 15th, 2024).
    4. List all products whose price is strictly greater than €50.
    5. List all products belonging to a given category (for example, “Electronic”).
    --------------------------------
    --------- Simple Joins ---------
    --------------------------------
    6. List all products with their category name.
    7. List all orders with the customer's full name (first name + last name).
    8. List all order items with: customer name, product name, quantity, billed unit price.
    9. List all orders whose status is PAID or SHIPPED.
    --------------------------------
    -------- Advanced Joins --------
    --------------------------------
    10. Display the complete details of each order, including: order date, customer name, list of products,
        quantity, billed unit price, total line amount (quantity x unit price).
    11. Calculate the total amount of each order and display only: the order ID, the customer name, the total order amount.
    12. Display orders whose total amount exceeds €100.
    13. List all categories with their total revenue (sum of line amounts for all products in that category).
    --------------------------------
    ---------- Subqueries ----------
    --------------------------------
    14. List products that have been sold at least once.
    15. List products that have never been sold.
    16. Find the customer who has spent the most (TOP 1 by total revenue).
    17. Display the top 3 best-selling products in terms of total quantity sold.
    18. List orders whose total amount is strictly greater than the average of all orders.
    --------------------------------
    --- Statistics & Aggregates ----
    --------------------------------
    19. Calculate the total revenue (all orders combined, optionally excluding cancelled orders).
    20. Calculate the average basket value (average amount per order).
    21. Calculate the total quantity sold per category.
    22. Calculate the monthly revenue (based on the provided data).
    23. Format monetary amounts to display only two decimal places.
    --------------------------------
    --- Conditional Logic (CASE) ---
    --------------------------------
    24. For each order, display: order ID, customer, order date, status, a human-readable version of the status using CASE:
        PAID → “Paid”, SHIPPED → “Shipped”, PENDING → “Pending”, CANCELLED → “Cancelled”
    25. For each customer, calculate the total amount spent and classify them into segments: < €100 → “Bronze”,
        €100-300 → “Silver”, > €300 → “Gold”
        Display: first name, last name, total amount spent, segment.
    --------------------------------
    ------- Final Challenge --------
    --------------------------------
    26. Propose and write 5 additional advanced analytical queries, for example:
    27. Top 5 most active customers (number of orders).
    28. Top 5 customers by total spending.
    29. Top 3 most profitable categories.
    30. Products that generated less than €10 in total revenue.
    31. Customers who placed only one order.
    32. Products included in cancelled orders, with the corresponding “lost” revenue.
    33. Generate a Text Report with: 'Total revenue', 'Average basket value', 'Most ordered product (by total quantity)',
        'Top 3 customers by total spending', 'Revenue by category'.
    =======================================================================================================================
    """

def operations():
    while(1):
        print(menu())

        choosen_operation = input("Choose operation to execute (1 or 2 or ... or '0' to exit): ")

        if choosen_operation == "0":
            print("\nYou chose to exit. Bye, see you!")
            break
        elif choosen_operation == "1":
            print("\n=> You chose: '1. List all customers ordered by account creation date (from oldest to newest)':")
            list_customers = CUSTOMER_SERVICE.list_customers_by_creation_date()
            for customer in list_customers:
                print(customer)
            print("-nbr of rows:", len(list_customers))
            print("\n")
            break
        elif choosen_operation == "2":
            print("\n=> You chose: '2. List all products (product name and price) ordered by descending price':")
            list_products = PRODUCT_SERVICE.list_products_names_and_prices_sorted_by_price()
            for product in list_products:
                print(product)
            print("-nbr of rows:", len(list_products))
            print("\n")
            break
        elif choosen_operation == "3":
            print("\n=> You chose: '3. List all orders placed between two dates (for example, between March 1st and March 15th, 2024):")
            while(1):
                start_date_input = input("Set start date (or 'q' to exit): (YYYY-MM-DD): ")
                if start_date_input == "q":
                    print("You chose exit. Bye, see you!")
                    break
                end_date_input = input("Set end date (or 'q' to exit): (YYYY-MM-DD): ")
                if end_date_input == "q":
                    print("You chose exit. Bye, see you!")
                    break
                try:
                    # Convert strings to datetime objects
                    valid_start_date_input = datetime.strptime(start_date_input, "%Y-%m-%d")
                    valid_end_date_input = datetime.strptime(end_date_input, "%Y-%m-%d")
                    # Compare the dates
                    if not valid_end_date_input >= valid_start_date_input:
                        print("Error: Invalid range! End date is before start date.")
                    else:
                        orders = ORDER_SERVICE.list_orders_between_dates(valid_start_date_input, valid_end_date_input)
                        for order in orders:
                            print(order)
                        break
                except Exception as e:
                    print(f"Error: One or both dates are invalid. Please use YYYY-MM-DD format: '{e}'")            
            print("\n")
            break
        elif choosen_operation == "4":
            print("\n=> You chose: '4. List all products whose price is strictly greater than a given price (for example 50€)':")
            price_input = input("Set price: ")
            if is_number_string(price_input):
                products = PRODUCT_SERVICE.list_products_with_price_above(50)
                for product in products:
                    print(product)
            else:
                print("Error: price must be a number")
            print()
            print("\n")
            break
        elif choosen_operation == "5":
            print("\n=> You chose: '5. List all products belonging to a given category (for example, “Electronic”):")
            category_input = input("Set category: ")
            while(1):
                ignore_case_input = input("Do you want ignore case? (yes or no): ").lower()
                if ignore_case_input == "yes":
                    ignore_case_input = True
                    break
                elif ignore_case_input == "no":
                    ignore_case_input = False
                    break
                else:
                    print(f"Invalid choice: {ignore_case_input}")
            print(PRODUCT_REPO.list_products_by_category(category_input, ignore_case_input))
            print("\n")
            break
        else:
            print(f"\nError: choice not valid (or not exists yet): '{choosen_operation}'")


# =================================================================================================================
#                                                   MAIN                            
# =================================================================================================================
def main():
    operations()
    

if __name__ == "__main__":
    main()



    # #===tests to delete:
    print("in main.py")
    # 
    


    

    # try:
    #     # obj.price = "6"
    #     obj.name = "titi"
    #     print(obj)
    # except Exception as e:
    #     print(e)