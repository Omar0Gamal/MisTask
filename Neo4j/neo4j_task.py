from neo4j import GraphDatabase
import warnings

warnings.filterwarnings('ignore', message='.*property names.*')

# Connection details
URI = "bolt://localhost:7687"
AUTH = ("neo4j", "password123")

# Create driver
driver = GraphDatabase.driver(URI, auth=AUTH)

def create_graph(tx):
    """Create nodes and relationships with properties"""
    # Create Person nodes with properties
    tx.run("""
        CREATE (p1:Person {name: 'Alice', age: 28, city: 'New York'})
        CREATE (p2:Person {name: 'Bob', age: 32, city: 'Los Angeles'})
        CREATE (p3:Person {name: 'Charlie', age: 25, city: 'Chicago'})
        CREATE (p4:Person {name: 'Diana', age: 30, city: 'Boston'})
        CREATE (p5:Person {name: 'Eve', age: 27, city: 'Seattle'})
    """)
    
    # Create FRIENDS_WITH relationships with properties
    tx.run("""
        MATCH (p1:Person {name: 'Alice'}), (p2:Person {name: 'Bob'})
        CREATE (p1)-[:FRIENDS_WITH {since: 2020, strength: 'strong'}]->(p2)
    """)
    
    tx.run("""
        MATCH (p1:Person {name: 'Alice'}), (p3:Person {name: 'Charlie'})
        CREATE (p1)-[:FRIENDS_WITH {since: 2019, strength: 'medium'}]->(p3)
    """)
    
    tx.run("""
        MATCH (p2:Person {name: 'Bob'}), (p4:Person {name: 'Diana'})
        CREATE (p2)-[:FRIENDS_WITH {since: 2021, strength: 'weak'}]->(p4)
    """)
    
    tx.run("""
        MATCH (p3:Person {name: 'Charlie'}), (p5:Person {name: 'Eve'})
        CREATE (p3)-[:FRIENDS_WITH {since: 2022, strength: 'strong'}]->(p5)
    """)
    
    tx.run("""
        MATCH (p4:Person {name: 'Diana'}), (p5:Person {name: 'Eve'})
        CREATE (p4)-[:FRIENDS_WITH {since: 2018, strength: 'strong'}]->(p5)
    """)

def delete_operations(tx):
    """Delete some nodes, relationships, and properties"""
    # Delete a property from a node
    tx.run("""
        MATCH (p:Person {name: 'Eve'})
        REMOVE p.city
    """)
    print("✓ Deleted 'city' property from Eve")
    
    # Delete a relationship
    tx.run("""
        MATCH (p1:Person {name: 'Bob'})-[r:FRIENDS_WITH]->(p2:Person {name: 'Diana'})
        DELETE r
    """)
    print("✓ Deleted FRIENDS_WITH relationship between Bob and Diana")
    
    # Delete a node (Charlie) - first delete its relationships
    tx.run("""
        MATCH (p:Person {name: 'Charlie'})
        DETACH DELETE p
    """)
    print("✓ Deleted Charlie node and all its relationships")

def update_operations(tx):
    """Update properties of nodes and relationships"""
    # Update node properties
    tx.run("""
        MATCH (p:Person {name: 'Alice'})
        SET p.age = 29, p.occupation = 'Engineer'
    """)
    print("✓ Updated Alice's age to 29 and added occupation property")
    
    # Update relationship properties
    tx.run("""
        MATCH (p1:Person {name: 'Alice'})-[r:FRIENDS_WITH]->(p2:Person {name: 'Bob'})
        SET r.strength = 'very strong', r.last_contact = '2025-11-26'
    """)
    print("✓ Updated FRIENDS_WITH relationship between Alice and Bob")

def find_nodes_by_condition(tx):
    """Find nodes based on conditions"""
    # Find all people older than 27
    result = tx.run("""
        MATCH (p:Person)
        WHERE p.age > 27
        RETURN p.name, p.age, p.city
    """)
    print("\n--- People older than 27 ---")
    for record in result:
        print(f"Name: {record['p.name']}, Age: {record['p.age']}, City: {record['p.city']}")
    
    # Find people from specific cities
    result = tx.run("""
        MATCH (p:Person)
        WHERE p.city IN ['New York', 'Boston']
        RETURN p.name, p.city
    """)
    print("\n--- People from New York or Boston ---")
    for record in result:
        print(f"Name: {record['p.name']}, City: {record['p.city']}")

def find_relationships_by_condition(tx):
    """Find relationships based on conditions"""
    # Find strong friendships
    result = tx.run("""
        MATCH (p1:Person)-[r:FRIENDS_WITH]->(p2:Person)
        WHERE r.strength CONTAINS 'strong'
        RETURN p1.name, p2.name, r.strength, r.since
    """)
    print("\n--- Strong friendships ---")
    for record in result:
        print(f"{record['p1.name']} -[FRIENDS_WITH since {record['r.since']}]-> {record['p2.name']} (Strength: {record['r.strength']})")
    
    # Find friendships created after 2020
    result = tx.run("""
        MATCH (p1:Person)-[r:FRIENDS_WITH]->(p2:Person)
        WHERE r.since >= 2020
        RETURN p1.name, p2.name, r.since
    """)
    print("\n--- Friendships created after 2020 ---")
    for record in result:
        print(f"{record['p1.name']} -> {record['p2.name']} (Since: {record['r.since']})")

def display_all_data(tx):
    """Display all remaining nodes and relationships"""
    result = tx.run("""
        MATCH (p:Person)
        RETURN p.name, p.age, p.city, p.occupation
        ORDER BY p.name
    """)
    print("\n--- All People ---")
    for record in result:
        occupation = record['p.occupation'] if record['p.occupation'] else 'N/A'
        city = record['p.city'] if record['p.city'] else 'N/A'
        print(f"Name: {record['p.name']}, Age: {record['p.age']}, City: {city}, Occupation: {occupation}")
    
    result = tx.run("""
        MATCH (p1:Person)-[r:FRIENDS_WITH]->(p2:Person)
        RETURN p1.name, p2.name, r.strength, r.since
    """)
    print("\n--- All Friendships ---")
    for record in result:
        print(f"{record['p1.name']} -> {record['p2.name']} (Strength: {record['r.strength']}, Since: {record['r.since']})")

try:
    with driver.session() as session:
        # Clear existing data
        session.run("MATCH (n) DETACH DELETE n")
        print("✓ Cleared existing data\n")
        
        # 1. Create the graph
        print("=== 1. Creating Graph ===")
        session.execute_write(create_graph)
        print("✓ Created 5 Person nodes with properties")
        print("✓ Created 5 FRIENDS_WITH relationships with properties\n")
        
        # Display initial state
        session.execute_read(display_all_data)
        
        # 2. Delete operations
        print("\n=== 2. Delete Operations ===")
        session.execute_write(delete_operations)
        
        # 3. Update operations
        print("\n=== 3. Update Operations ===")
        session.execute_write(update_operations)
        
        # Display after updates
        session.execute_read(display_all_data)
        
        # 4. Find nodes based on conditions
        print("\n=== 4. Find Nodes by Condition ===")
        session.execute_read(find_nodes_by_condition)
        
        # 5. Find relationships based on conditions
        print("\n=== 5. Find Relationships by Condition ===")
        session.execute_read(find_relationships_by_condition)
        
        print("\n✓ All Neo4j tasks completed successfully!")

finally:
    driver.close()
