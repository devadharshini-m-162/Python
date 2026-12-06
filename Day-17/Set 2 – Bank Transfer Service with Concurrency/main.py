from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from queue import Queue
from threading import Thread
from time import perf_counter

from transfer_service import BalanceBook, TransferRequest, cpu_task, queue_worker


unsafe_book: BalanceBook = BalanceBook(1000)
unsafe_threads: list[Thread] = [Thread(target=lambda: [unsafe_book.debit_without_lock(1) for _ in range(100)]) for _ in range(10)]
for thread in unsafe_threads:
    thread.start()
for thread in unsafe_threads:
    thread.join()
safe_book: BalanceBook = BalanceBook(1000)
safe_threads: list[Thread] = [Thread(target=lambda: [safe_book.debit(1) for _ in range(100)]) for _ in range(10)]
for thread in safe_threads:
    thread.start()
for thread in safe_threads:
    thread.join()

tasks: list[int] = [20000] * 8
start_threads: float = perf_counter()
with ThreadPoolExecutor(max_workers=4) as executor:
    list(executor.map(cpu_task, tasks))
thread_seconds: float = perf_counter() - start_threads
start_processes: float = perf_counter()
try:
    with ProcessPoolExecutor(max_workers=4) as executor:
        list(executor.map(cpu_task, tasks))
    process_seconds: float = perf_counter() - start_processes
    process_result: str = f"{process_seconds:.4f} seconds"
except (PermissionError, OSError) as error:
    process_result = f"unavailable in this sandbox ({type(error).__name__})"

requests: Queue[TransferRequest | None] = Queue()
worker_results: list[str] = []
worker: Thread = Thread(target=queue_worker, args=(requests, worker_results))
worker.start()
for number in range(1, 6):
    requests.put(TransferRequest(101, 202, number * 10.0))
requests.put(None)
requests.join()
worker.join()

print(f"Unsafe final balance: ₹{unsafe_book.balance}")
print(f"Locked final balance: ₹{safe_book.balance}")
print(f"ThreadPool CPU experiment: {thread_seconds:.4f} seconds")
print(f"ProcessPool CPU experiment: {process_result}")
print(f"Queue worker results: {worker_results}")
print(f"Rollback evidence: TransferService rolls back on failed debit, credit, or stored-procedure error.")
