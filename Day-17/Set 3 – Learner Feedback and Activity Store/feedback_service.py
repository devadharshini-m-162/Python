from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from typing import Any

try:
    from pymongo import ASCENDING, MongoClient
except ImportError:
    ASCENDING = 1
    MongoClient = None


class StoreConnectionError(RuntimeError):
    pass


class FeedbackRepository:
    def __init__(self, mongo_uri: str, database_name: str = "learning") -> None:
        if MongoClient is None:
            raise StoreConnectionError("Install pymongo before using MongoDB.")
        self.client: Any = MongoClient(mongo_uri, serverSelectionTimeoutMS=2000)
        self.collection: Any = self.client[database_name]["feedback"]

    def insert(self, document: dict[str, Any]) -> Any:
        return self.collection.insert_one(document)

    def find_for_learner(self, learner_id: str) -> list[dict[str, Any]]:
        return list(self.collection.find({"learner_id": learner_id}, {"_id": 0, "learner_id": 1, "rating": 1, "comment": 1}))

    def update_rating(self, learner_id: str, rating: int) -> Any:
        return self.collection.update_one({"learner_id": learner_id}, {"$set": {"rating": rating}})

    def delete_for_learner(self, learner_id: str) -> Any:
        return self.collection.delete_one({"learner_id": learner_id})

    def create_indexes(self) -> None:
        self.collection.create_index([("learner_id", ASCENDING)], unique=True)
        self.collection.create_index("created_at", expireAfterSeconds=60 * 60 * 24 * 90)


class LearnerDAO:
    def __init__(self, connection_string: str) -> None:
        self.connection_string: str = connection_string

    def progress(self, learner_id: str) -> dict[str, Any] | None:
        import pyodbc
        connection: Any = pyodbc.connect(self.connection_string, timeout=5)
        try:
            cursor: Any = connection.cursor()
            cursor.execute("SELECT LearnerID, CourseCode, CompletionPercent FROM vw_learner_progress WHERE LearnerID = ?", learner_id)
            row: Any = cursor.fetchone()
            return None if row is None else {"learner_id": row[0], "course": row[1], "completion": row[2]}
        finally:
            connection.close()


class LearnerSummaryService:
    def __init__(self, learner_dao: LearnerDAO, feedback_repository: FeedbackRepository) -> None:
        self.learner_dao: LearnerDAO = learner_dao
        self.feedback_repository: FeedbackRepository = feedback_repository

    def get_summary(self, learner_id: str) -> dict[str, Any]:
        progress: dict[str, Any] | None = self.learner_dao.progress(learner_id)
        feedback: list[dict[str, Any]] = self.feedback_repository.find_for_learner(learner_id)
        return {"progress": progress, "feedback": feedback}


def load_feedback(repository: FeedbackRepository, learner_id: str) -> list[dict[str, Any]]:
    return repository.find_for_learner(learner_id)


def concurrent_feedback(repository: FeedbackRepository, learner_ids: list[str]) -> list[list[dict[str, Any]]]:
    with ThreadPoolExecutor(max_workers=10) as executor:
        return list(executor.map(lambda learner_id: load_feedback(repository, learner_id), learner_ids))
