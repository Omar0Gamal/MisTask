-- Part 2: Shell Commands

-- Select specific rows in descending order based on partition key (student_id)
-- Note: In Cassandra, we can only order by clustering columns within a partition
-- To get descending order of course_id within each student_id:
SELECT * FROM student_db.enrollments WHERE student_id = 1 ORDER BY course_id DESC;
SELECT * FROM student_db.enrollments WHERE student_id = 2 ORDER BY course_id DESC;

-- Create a materialized view to query by non-primary key attribute (student_name)
CREATE MATERIALIZED VIEW IF NOT EXISTS student_db.enrollments_by_name AS
    SELECT student_id, course_id, student_name, grade
    FROM student_db.enrollments
    WHERE student_name IS NOT NULL AND student_id IS NOT NULL AND course_id IS NOT NULL
    PRIMARY KEY (student_name, student_id, course_id);

-- Query the materialized view by student_name
SELECT * FROM student_db.enrollments_by_name WHERE student_name = 'Alice Johnson';
