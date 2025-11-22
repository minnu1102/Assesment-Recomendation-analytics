-- Example SQL to aggregate assessment question counts by topic/difficulty
SELECT topic, difficulty, COUNT(*) AS n_questions
FROM assessments
GROUP BY topic, difficulty
ORDER BY topic, difficulty;

-- Example: create a table of question lengths and average token counts
SELECT question_id, CHAR_LENGTH(text) AS char_len
FROM assessments;
