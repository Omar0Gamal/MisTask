from pymongo import MongoClient

def main():
    # -----------------------------
    # CONNECT TO MONGODB
    # -----------------------------
    client = MongoClient("mongodb://localhost:27017/")
    db = client["TaskDB"]

    col1 = db["Students"]
    col2 = db["Teachers"]

    # -----------------------------
    # CLEAN COLLECTIONS (for repeated runs)
    # -----------------------------
    col1.drop()
    col2.drop()

    # -----------------------------
    # CREATE DOCUMENTS
    # -----------------------------
    col1.insert_many([
        {"_id": 1, "name": "Omar", "age": 22},
        {"_id": 2, "name": "Sara", "age": 21},
        {"_id": 3, "name": "Ali", "age": 20}
    ])

    col2.insert_many([
        {"_id": 1, "name": "Dr. Ahmed", "subject": "Math"},
        {"_id": 2, "name": "Dr. Mona", "subject": "Physics"},
        {"_id": 3, "name": "Dr. Samir", "subject": "CS"}
    ])

    print("Inserted documents in both collections.")

    # -----------------------------
    # DELETE ONE DOCUMENT FROM EACH
    # -----------------------------
    col1.delete_one({"_id": 3})
    col2.delete_one({"_id": 3})

    print("Deleted one document from each collection.")

    # -----------------------------
    # UPDATE AT LEAST 2 DOCUMENTS WITH Score ARRAY
    # -----------------------------
    col1.update_many({"_id": {"$in": [1, 2]}}, {"$set": {"Score": [1, 2, 3, 4]}})
    col2.update_many({"_id": {"$in": [1, 2]}}, {"$set": {"Score": [10, 20, 30, 40]}})

    print("Updated documents with Score array.")

    # -----------------------------
    # CONDITIONAL UPDATE
    # If _id == 1 -> put number 5 in Score[2]
    # Else         -> put number 6 in Score[3]
    # -----------------------------
    for col in [col1, col2]:
        for doc in col.find():
            if doc["_id"] == 1:
                col.update_one({"_id": doc["_id"]}, {"$set": {"Score.2": 5}})
            else:
                col.update_one({"_id": doc["_id"]}, {"$set": {"Score.3": 6}})

    print("Conditional updates applied.")

    # -----------------------------
    # MULTIPLY EACH ELEMENT IN Score BY 20
    # -----------------------------
    for col in [col1, col2]:
        for doc in col.find():
            if "Score" in doc:
                new_scores = [x * 20 for x in doc["Score"]]
                col.update_one({"_id": doc["_id"]}, {"$set": {"Score": new_scores}})

    print("Multiplied Score values by 20.")

    # -----------------------------
    # CREATE ONE-TO-MANY RELATIONSHIP
    # -----------------------------
    col1.update_one({"_id": 1}, {"$set": {"teacher_id": 1}})
    col1.update_one({"_id": 2}, {"$set": {"teacher_id": 1}})

    print("Created One-to-Many relationship (Students -> Teacher).")

    # -----------------------------
    # SHOW RESULTS
    # -----------------------------
    print("\nStudents Collection:")
    for doc in col1.find():
        print(doc)

    print("\nTeachers Collection:")
    for doc in col2.find():
        print(doc)

if __name__ == "__main__":
    main()
