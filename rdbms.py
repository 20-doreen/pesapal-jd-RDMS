import re

class Database:
    def __init__(self):
        self.tables = {}

    def execute(self, query: str):
        query = query.strip().rstrip(';')
        q_upper = query.upper()
        if q_upper.startswith("CREATE TABLE"):
            return self._create_table(query)
        elif q_upper.startswith("INSERT INTO"):
            return self._insert(query)
        elif q_upper.startswith("SELECT"):
            return self._select(query)
        elif q_upper.startswith("UPDATE"):
            return self._update(query)
        elif q_upper.startswith("DELETE FROM"):
            return self._delete(query)
        else:
            raise Exception(f"Unsupported query: {query}")

    # --------------------- CREATE TABLE ---------------------
    def _create_table(self, query):
        m = re.match(r"CREATE TABLE (\w+) \((.+)\)", query, re.IGNORECASE)
        if not m:
            raise Exception("Invalid CREATE TABLE syntax")
        table_name, cols = m.groups()
        columns = []
        for c in cols.split(','):
            parts = c.strip().split()
            col_name = parts[0]
            col_type = parts[1]
            constraints = [p.upper() for p in parts[2:]] if len(parts) > 2 else []
            columns.append({'name': col_name, 'type': col_type.upper(), 'constraints': constraints})
        self.tables[table_name] = {'columns': columns, 'rows': []}
        return f"Table '{table_name}' created."

    # --------------------- INSERT ---------------------
    def _insert(self, query):
        m = re.match(r"INSERT INTO (\w+) VALUES \((.+)\)", query, re.IGNORECASE)
        if not m:
            raise Exception("Invalid INSERT syntax")
        table_name, values = m.groups()
        if table_name not in self.tables:
            raise Exception(f"Table '{table_name}' does not exist")
        table = self.tables[table_name]
        vals = [v.strip().strip("'\"") for v in values.split(',')]
        if len(vals) != len(table['columns']):
            raise Exception("Column count does not match value count")
        row = {}
        for col, val in zip(table['columns'], vals):
            if col['type'] == "INT":
                val = int(val)
            row[col['name']] = val
        # enforce primary key uniqueness
        for col in table['columns']:
            if "PRIMARY" in col['constraints']:
                for existing in table['rows']:
                    if existing[col['name']] == row[col['name']]:
                        raise Exception(f"Primary key {col['name']}={row[col['name']]} exists")
        table['rows'].append(row)
        return "1 row inserted."

    # --------------------- SELECT with optional JOIN ---------------------
    def _select(self, query):
        # Check for JOIN
        join_match = re.match(r"SELECT (.+) FROM (\w+) JOIN (\w+) ON (\w+\.\w+)=(\w+\.\w+)", query, re.IGNORECASE)
        if join_match:
            cols, t1, t2, left, right = join_match.groups()
            t1 = t1
            t2 = t2
            left_table, left_col = left.split('.')
            right_table, right_col = right.split('.')
            rows = []
            for r1 in self.tables[left_table]['rows']:
                for r2 in self.tables[right_table]['rows']:
                    if r1[left_col] == r2[right_col]:
                        merged = {}
                        for k,v in r1.items():
                            merged[f"{left_table}.{k}"] = v
                        for k,v in r2.items():
                            merged[f"{right_table}.{k}"] = v
                        rows.append(merged)
            # Return all columns or selected
            if cols.strip() == "*":
                return rows
            else:
                selected_cols = [c.strip() for c in cols.split(',')]
                result = []
                for row in rows:
                    result.append({c: row.get(c) for c in selected_cols})
                return result
        else:
            # Regular single-table SELECT
            m = re.match(r"SELECT (.+) FROM (\w+)", query, re.IGNORECASE)
            if not m:
                raise Exception("Invalid SELECT syntax")
            cols, table_name = m.groups()
            table_name = table_name
            if table_name not in self.tables:
                raise Exception(f"Table '{table_name}' does not exist")
            rows = self.tables[table_name]['rows']
            if cols.strip() == "*":
                return rows
            else:
                selected_cols = [c.strip() for c in cols.split(',')]
                return [{c: r.get(c) for c in selected_cols} for r in rows]

    # --------------------- UPDATE ---------------------
    def _update(self, query):
        m = re.match(r"UPDATE (\w+) SET (.+) WHERE (.+)", query, re.IGNORECASE)
        if not m:
            raise Exception("Invalid UPDATE syntax")
        table_name, set_part, where_part = m.groups()
        table = self.tables.get(table_name)
        if not table:
            raise Exception(f"Table '{table_name}' does not exist")

        # Handle multiple sets
        set_items = [s.strip() for s in set_part.split(',')]
        updates = {}
        for item in set_items:
            col, val = [x.strip() for x in item.split('=')]
            val = val.strip("'\"")
            for c in table['columns']:
                if c['name'] == col and c['type'] == "INT":
                    val = int(val)
            updates[col] = val

        # Where clause
        where_col, where_val = [x.strip() for x in where_part.split('=')]
        where_val = where_val.strip("'\"")
        for c in table['columns']:
            if c['name'] == where_col and c['type'] == "INT":
                where_val = int(where_val)

        count = 0
        for row in table['rows']:
            if row.get(where_col) == where_val:
                for col, val in updates.items():
                    row[col] = val
                count += 1
        return f"{count} row(s) updated."

    # --------------------- DELETE ---------------------
    def _delete(self, query):
        m = re.match(r"DELETE FROM (\w+) WHERE (.+)", query, re.IGNORECASE)
        if not m:
            raise Exception("Invalid DELETE syntax")
        table_name, where_part = m.groups()
        table = self.tables.get(table_name)
        if not table:
            raise Exception(f"Table '{table_name}' does not exist")

        where_col, where_val = [x.strip() for x in where_part.split('=')]
        where_val = where_val.strip("'\"")
        for c in table['columns']:
            if c['name'] == where_col and c['type'] == "INT":
                where_val = int(where_val)

        original_len = len(table['rows'])
        table['rows'] = [r for r in table['rows'] if r.get(where_col) != where_val]
        deleted_count = original_len - len(table['rows'])
        return f"{deleted_count} row(s) deleted."
