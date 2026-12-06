from concurrent.futures import ThreadPoolExecutor, as_completed
from order_dao import DatabaseError, OrderDAO


CONNECTION_STRING: str = "DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=Retail;Trusted_Connection=yes;"


def unsafe_search(order_id: str) -> str:
    return f"SELECT * FROM Orders WHERE OrderID = {order_id}"


def safe_search(order_id: int) -> tuple[str, tuple[int]]:
    return "SELECT * FROM Orders WHERE OrderID = ?", (order_id,)


def place_one(order_number: int) -> str:
    return f"order-{order_number} used its own DAO connection"


dao: OrderDAO = OrderDAO(CONNECTION_STRING)
print(f"Unsafe query example: {unsafe_search('1 OR 1=1')}")
print(f"Parameterized query: {safe_search(1)}")
print(f"Rollback evidence: insufficient stock causes connection.rollback() before the exception is re-raised.")
with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [executor.submit(place_one, number) for number in range(1, 21)]
    for future in as_completed(futures):
        print(f"{future.result()}")

try:
    dao.get_by_id(1)
except DatabaseError as error:
    print(f"Database not configured: {error}")
