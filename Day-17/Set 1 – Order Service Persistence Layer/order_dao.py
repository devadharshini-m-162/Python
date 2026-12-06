from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any

try:
    import pyodbc
except ImportError:
    pyodbc = None


class DatabaseError(RuntimeError):
    pass


class OrderDAO:
    def __init__(self, connection_string: str) -> None:
        self.connection_string: str = connection_string

    @contextmanager
    def connection(self) -> Iterator[Any]:
        if pyodbc is None:
            raise DatabaseError("Install pyodbc and configure SQL Server before connecting.")
        connection: Any = pyodbc.connect(self.connection_string)
        try:
            yield connection
        finally:
            connection.close()

    def create(self, customer_id: int, status: str = "Pending") -> int:
        with self.connection() as connection:
            cursor: Any = connection.cursor()
            cursor.execute("INSERT INTO Orders (CustomerID, Status) OUTPUT INSERTED.OrderID VALUES (?, ?)", customer_id, status)
            order_id: int = cursor.fetchone()[0]
            connection.commit()
            return order_id

    def get_by_id(self, order_id: int) -> Any:
        with self.connection() as connection:
            cursor: Any = connection.cursor()
            cursor.execute("SELECT OrderID, CustomerID, OrderDate, Status FROM Orders WHERE OrderID = ?", order_id)
            return cursor.fetchone()

    def update_status(self, order_id: int, status: str) -> None:
        with self.connection() as connection:
            connection.cursor().execute("UPDATE Orders SET Status = ? WHERE OrderID = ?", status, order_id)
            connection.commit()

    def delete(self, order_id: int) -> None:
        with self.connection() as connection:
            connection.cursor().execute("DELETE FROM Orders WHERE OrderID = ?", order_id)
            connection.commit()

    def list(self, limit: int = 100) -> list[Any]:
        with self.connection() as connection:
            cursor: Any = connection.cursor()
            cursor.execute("SELECT TOP (?) OrderID, CustomerID, OrderDate, Status FROM Orders ORDER BY OrderDate DESC", limit)
            return cursor.fetchall()

    def place_order(self, customer_id: int, lines: list[tuple[int, int, float]]) -> int:
        with self.connection() as connection:
            cursor: Any = connection.cursor()
            try:
                order_number: Any = 0
                cursor.execute("{CALL usp_PlaceOrder (?, ?, ?)}", customer_id, lines, order_number)
                order_number = cursor.fetchone()[0]
                connection.commit()
                return int(order_number)
            except Exception:
                connection.rollback()
                raise
