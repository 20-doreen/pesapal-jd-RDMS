# Mini-RDBMS with Web Interface and JOIN Support

This project is a **mini relational database management system (RDBMS)** with a **web interface** and **interactive REPL**. It demonstrates the key features of an RDBMS including:

- Creating tables with columns and data types
- CRUD operations (Create, Read, Update, Delete)
- Primary key enforcement
- Simple **INNER JOIN** queries
- Inline editing in web table (hover to update/delete)
- Interactive REPL to run SQL-like commands

This project is built with **Python and Flask**, with separate **CSS** and **JavaScript** for styling and interactivity.

---

## **Features**

### RDBMS Core

- `CREATE TABLE table_name (...)`
- `INSERT INTO table_name VALUES (...)`
- `SELECT * FROM table_name [JOIN ... ON ...]`
- `UPDATE table_name SET col=val WHERE col=val`
- `DELETE FROM table_name WHERE col=val`
- Primary key uniqueness enforcement
- INT and TEXT data types

### Web Interface

- Users table with editable ID and Name
- Hover buttons for **Update** and **Delete**
- Press **Enter** to save updates inline
- View JOIN table combining `users` and `orders`

### REPL Interface

- Interactive command-line interface (`repl.py`)
- Supports the same SQL-like commands as the web interface
- Can run JOIN queries like:

```sql
SELECT * FROM users JOIN orders ON users.id=orders.user_id;
```
