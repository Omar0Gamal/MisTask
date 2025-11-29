from cassandra.cluster import Cluster
from cassandra.query import SimpleStatement

# Connect to Cassandra
cluster = Cluster(['127.0.0.1'], port=9042)
session = cluster.connect()

# Create keyspace
session.execute("""
    CREATE KEYSPACE IF NOT EXISTS student_db
    WITH replication = {'class': 'SimpleStrategy', 'replication_factor': '1'}
""")

# Use the keyspace
session.set_keyspace('student_db')

# Create table with composite primary key
# Composite key: (student_id, course_id) where student_id is partition key
session.execute("""
    CREATE TABLE IF NOT EXISTS enrollments (
        student_id int,
        course_id int,
        student_name text,
        grade float,
        PRIMARY KEY (student_id, course_id)
    )
""")

print("✓ Created table 'enrollments' with composite primary key (student_id, course_id)")

# Insert 5 rows
enrollments_data = [
    (1, 101, "Alice Johnson", 3.8),
    (1, 102, "Alice Johnson", 3.5),
    (2, 101, "Bob Smith", 3.9),
    (2, 103, "Bob Smith", 4.0),
    (3, 102, "Charlie Brown", 3.2)
]

for student_id, course_id, name, grade in enrollments_data:
    session.execute(
        """
        INSERT INTO enrollments (student_id, course_id, student_name, grade)
        VALUES (%s, %s, %s, %s)
        """,
        (student_id, course_id, name, grade)
    )

print(f"✓ Inserted {len(enrollments_data)} rows into enrollments table")

# Display all rows
print("\n--- All Enrollments ---")
rows = session.execute("SELECT * FROM enrollments")
for row in rows:
    print(f"Student ID: {row.student_id}, Course ID: {row.course_id}, Name: {row.student_name}, Grade: {row.grade}")

# Update a column value (update grade for student_id=1, course_id=101)
session.execute("""
    UPDATE enrollments
    SET grade = 4.0
    WHERE student_id = 1 AND course_id = 101
""")

print("\n✓ Updated grade for student_id=1, course_id=101 to 4.0")

# Display after update
print("\n--- After Update ---")
rows = session.execute("SELECT * FROM enrollments WHERE student_id = 1 AND course_id = 101")
for row in rows:
    print(f"Student ID: {row.student_id}, Course ID: {row.course_id}, Name: {row.student_name}, Grade: {row.grade}")

# Delete a row (delete student_id=3, course_id=102)
session.execute("""
    DELETE FROM enrollments
    WHERE student_id = 3 AND course_id = 102
""")

print("\n✓ Deleted row for student_id=3, course_id=102")

# Display final state
print("\n--- Final Enrollments ---")
rows = session.execute("SELECT * FROM enrollments")
for row in rows:
    print(f"Student ID: {row.student_id}, Course ID: {row.course_id}, Name: {row.student_name}, Grade: {row.grade}")

print("\n✓ Part 1 (IDE) completed successfully!")

# Close connection
cluster.shutdown()
