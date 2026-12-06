db.feedback.createIndex({ learner_id: 1 }, { unique: true });
db.activity_logs.createIndex({ created_at: 1 }, { expireAfterSeconds: 7776000 });
db.feedback.insertOne({ learner_id: "L001", rating: 5, comment: "Useful course", created_at: new Date() });
db.feedback.find({ learner_id: "L001" }, { _id: 0, learner_id: 1, rating: 1, comment: 1 });
db.feedback.updateOne({ learner_id: "L001" }, { $set: { rating: 4 } });
db.feedback.deleteOne({ learner_id: "L001" });
