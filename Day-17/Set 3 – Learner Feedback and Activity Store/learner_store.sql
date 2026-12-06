SELECT LearnerID, CourseCode, CompletionPercent
FROM dbo.vw_learner_progress
WHERE LearnerID = ?;
