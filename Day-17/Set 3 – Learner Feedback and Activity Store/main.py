from datetime import datetime, timedelta
from time import perf_counter

from feedback_service import concurrent_feedback


class FakeFeedbackRepository:
    def find_for_learner(self, learner_id: str) -> list[dict[str, object]]:
        return [{"learner_id": learner_id, "rating": 5, "comment": "Useful course"}]


repository: FakeFeedbackRepository = FakeFeedbackRepository()
learner_ids: list[str] = [f"L{number:03d}" for number in range(1, 51)]
start_time: float = perf_counter()
feedback: list[list[dict[str, object]]] = concurrent_feedback(repository, learner_ids)  # type: ignore[arg-type]
elapsed: float = perf_counter() - start_time

print(f"Learners loaded: {len(feedback)}")
print(f"First feedback: {feedback[0]}")
print(f"Concurrent load time: {elapsed:.4f} seconds")
print(f"SQL responsibility: learner progress and enrolment rows in relational tables/views.")
print(f"MongoDB responsibility: flexible feedback documents and activity logs.")
print(f"Connection safety: credentials are never printed; timeouts should raise StoreConnectionError and be retried by the caller.")
