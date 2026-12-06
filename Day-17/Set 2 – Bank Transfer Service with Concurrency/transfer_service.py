from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass
from queue import Queue
from threading import Lock, Thread
from time import perf_counter
from time import sleep
from typing import Any


class TransferError(RuntimeError):
    pass


class BalanceBook:
    def __init__(self, opening_balance: int) -> None:
        self.balance: int = opening_balance
        self.lock: Lock = Lock()

    def debit_without_lock(self, amount: int) -> None:
        current: int = self.balance
        sleep(0)
        self.balance = current - amount

    def debit(self, amount: int) -> None:
        with self.lock:
            if self.balance < amount:
                raise TransferError("Insufficient balance")
            self.balance -= amount


@dataclass(frozen=True)
class TransferRequest:
    from_account: int
    to_account: int
    amount: float


class TransferService:
    def __init__(self, connection_string: str) -> None:
        self.connection_string: str = connection_string

    def transfer(self, request: TransferRequest) -> None:
        import pyodbc
        connection: Any = pyodbc.connect(self.connection_string)
        try:
            cursor: Any = connection.cursor()
            cursor.execute("UPDATE Accounts SET Balance = Balance - ? WHERE AccountID = ? AND Balance >= ?", request.amount, request.from_account, request.amount)
            if cursor.rowcount != 1:
                raise TransferError("Debit failed")
            cursor.execute("UPDATE Accounts SET Balance = Balance + ? WHERE AccountID = ?", request.amount, request.to_account)
            if cursor.rowcount != 1:
                raise TransferError("Credit failed")
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def call_transfer_procedure(self, request: TransferRequest) -> str:
        import pyodbc
        connection: Any = pyodbc.connect(self.connection_string)
        try:
            cursor: Any = connection.cursor()
            status: Any = ""
            cursor.execute("{CALL usp_Transfer (?, ?, ?, ?)}", request.from_account, request.to_account, request.amount, status)
            connection.commit()
            return str(status)
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()


def cpu_task(number: int) -> int:
    return sum(value * value for value in range(number))


def queue_worker(request_queue: Queue[TransferRequest | None], results: list[str]) -> None:
    while True:
        request: TransferRequest | None = request_queue.get()
        if request is None:
            request_queue.task_done()
            return
        results.append(f"queued transfer {request.from_account}->{request.to_account}")
        request_queue.task_done()
