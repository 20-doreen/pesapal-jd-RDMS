from rdbms import Database

db = Database()

# Create demo tables if not exist
try:
    db.execute("CREATE TABLE users (id INT PRIMARY KEY, name TEXT);")
except: pass
try:
    db.execute("CREATE TABLE orders (id INT PRIMARY KEY, user_id INT, item TEXT);")
except: pass

# Sample data
try:
    db.execute("INSERT INTO users VALUES (1, 'Doreen');")
    db.execute("INSERT INTO users VALUES (2, 'John');")
    db.execute("INSERT INTO orders VALUES (1, 1, 'Laptop');")
    db.execute("INSERT INTO orders VALUES (2, 2, 'Phone');")
except: pass

def main():
    print("Mini-RDBMS REPL (type 'exit' to quit)")
    while True:
        query = input("RDBMS> ").strip()
        if query.lower() in ("exit", "quit"):
            break
        if not query:
            continue
        try:
            result = db.execute(query)
            if isinstance(result, list):
                if result:
                    headers = result[0].keys()
                    print(" | ".join(headers))
                    print("-" * (len(" | ".join(headers)) + 5))
                    for row in result:
                        print(" | ".join(str(row[h]) for h in headers))
                else:
                    print("No rows found.")
            else:
                print(result)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
