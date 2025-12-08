# Execute Cassandra CQL commands in Docker container

Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 59) -ForegroundColor Cyan
Write-Host "Executing Cassandra Queries" -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Cyan

# Query 1: Get enrollments for student_id = 1
Write-Host "`n1. Enrollments for student_id = 1 (ordered by course_id DESC):" -ForegroundColor Yellow
Write-Host ("-" * 60) -ForegroundColor Gray
docker exec -it cassandra cqlsh -e "SELECT * FROM student_db.enrollments WHERE student_id = 1 ORDER BY course_id DESC;"

# Query 2: Get enrollments for student_id = 2
Write-Host "`n2. Enrollments for student_id = 2 (ordered by course_id DESC):" -ForegroundColor Yellow
Write-Host ("-" * 60) -ForegroundColor Gray
docker exec -it cassandra cqlsh -e "SELECT * FROM student_db.enrollments WHERE student_id = 2 ORDER BY course_id DESC;"

# Create materialized view
Write-Host "`n3. Creating materialized view 'enrollments_by_name':" -ForegroundColor Yellow
Write-Host ("-" * 60) -ForegroundColor Gray
docker exec -it cassandra cqlsh -e "CREATE MATERIALIZED VIEW IF NOT EXISTS student_db.enrollments_by_name AS SELECT student_id, course_id, student_name, grade FROM student_db.enrollments WHERE student_name IS NOT NULL AND student_id IS NOT NULL AND course_id IS NOT NULL PRIMARY KEY (student_name, student_id, course_id);"

# Query the materialized view
Write-Host "`n4. Query materialized view by student_name = 'Alice Johnson':" -ForegroundColor Yellow
Write-Host ("-" * 60) -ForegroundColor Gray
docker exec -it cassandra cqlsh -e "SELECT * FROM student_db.enrollments_by_name WHERE student_name = 'Alice Johnson';"

Write-Host "`n" -NoNewline
Write-Host ("=" * 60) -ForegroundColor Cyan
Write-Host "All queries executed successfully!" -ForegroundColor Green
Write-Host ("=" * 60) -ForegroundColor Cyan
