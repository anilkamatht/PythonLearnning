import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

# ---------- Sample tables ----------
cur.executescript("""
CREATE TABLE departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT
);
CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT,
    salary REAL,
    dept_id INTEGER,
    manager_id INTEGER
);
CREATE TABLE projects (
    project_id INTEGER PRIMARY KEY,
    project_name TEXT,
    emp_id INTEGER
);

INSERT INTO departments VALUES (1,'HR'),(2,'IT'),(3,'Sales'),(4,'Finance');
INSERT INTO employees VALUES
 (1,'Anil',90000,2,NULL),
 (2,'Priya',60000,1,1),
 (3,'Ravi',75000,2,1),
 (4,'Sara',50000,3,1),
 (5,'John',65000,3,4),
 (6,'Meena',55000,NULL,1);
INSERT INTO projects VALUES
 (1,'Website',3),(2,'Payroll',2),(3,'CRM',4),(4,'Migration',3);
""")


def run(title, sql):
    print(f"\n--- {title} ---")
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    print(cols)
    for row in cur.fetchall():
        print(row)


# ---------- Basic queries ----------
run("Select with WHERE / ORDER BY",
    "SELECT name, salary FROM employees WHERE salary > 60000 ORDER BY salary DESC")
run("GROUP BY + HAVING",
    "SELECT dept_id, COUNT(*) AS cnt, AVG(salary) AS avg_sal "
    "FROM employees GROUP BY dept_id HAVING COUNT(*) > 1")

# ---------- JOINs ----------
run("INNER JOIN",
    "SELECT e.name, d.dept_name FROM employees e "
    "INNER JOIN departments d ON e.dept_id = d.dept_id")
run("LEFT JOIN (employees without a department show NULL)",
    "SELECT e.name, d.dept_name FROM employees e "
    "LEFT JOIN departments d ON e.dept_id = d.dept_id")
run("LEFT JOIN to find departments with no employees",
    "SELECT d.dept_name FROM departments d "
    "LEFT JOIN employees e ON d.dept_id = e.dept_id WHERE e.emp_id IS NULL")
run("RIGHT-style JOIN (swap tables; works in all SQLite versions)",
    "SELECT d.dept_name, e.name FROM departments d "
    "LEFT JOIN employees e ON d.dept_id = e.dept_id")
run("SELF JOIN (employee and manager)",
    "SELECT e.name AS employee, m.name AS manager FROM employees e "
    "LEFT JOIN employees m ON e.manager_id = m.emp_id")
run("Multi-table JOIN",
    "SELECT e.name, d.dept_name, p.project_name FROM employees e "
    "JOIN departments d ON e.dept_id = d.dept_id "
    "JOIN projects p ON p.emp_id = e.emp_id")
run("CROSS JOIN",
    "SELECT d.dept_name, p.project_name FROM departments d CROSS JOIN projects p LIMIT 5")

# ---------- Subqueries ----------
run("Subquery in WHERE (above average salary)",
    "SELECT name, salary FROM employees "
    "WHERE salary > (SELECT AVG(salary) FROM employees)")
run("Subquery with IN (employees on projects)",
    "SELECT name FROM employees WHERE emp_id IN (SELECT emp_id FROM projects)")
run("Subquery with NOT IN",
    "SELECT name FROM employees WHERE emp_id NOT IN (SELECT emp_id FROM projects)")
run("Correlated subquery (highest paid per department)",
    "SELECT name, dept_id, salary FROM employees e "
    "WHERE salary = (SELECT MAX(salary) FROM employees WHERE dept_id = e.dept_id)")
run("EXISTS",
    "SELECT dept_name FROM departments d "
    "WHERE EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.dept_id)")
run("Subquery in FROM (derived table)",
    "SELECT dept_id, avg_sal FROM "
    "(SELECT dept_id, AVG(salary) AS avg_sal FROM employees GROUP BY dept_id) "
    "WHERE avg_sal > 60000")
run("Subquery in SELECT",
    "SELECT name, (SELECT COUNT(*) FROM projects p WHERE p.emp_id = e.emp_id) "
    "AS project_count FROM employees e")
run("CTE (WITH)",
    "WITH dept_avg AS (SELECT dept_id, AVG(salary) AS avg_sal FROM employees GROUP BY dept_id) "
    "SELECT d.dept_name, a.avg_sal FROM dept_avg a JOIN departments d ON a.dept_id = d.dept_id")
run("2nd highest salary",
    "SELECT MAX(salary) AS second_highest FROM employees "
    "WHERE salary < (SELECT MAX(salary) FROM employees)")

conn.close()
