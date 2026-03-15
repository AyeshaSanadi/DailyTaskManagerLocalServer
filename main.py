from fastmcp import FastMCP
import sqlite3
import os

mcp = FastMCP(name="DailyTaskManager")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "tasks.db")

conn = sqlite3.connect(db_path, check_same_thread=False)
cursor = conn.cursor()


# create a table if not exists
cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        status TEXT DEFAULT 'Pending',
        priority TEXT
    )
""") 
conn.commit()


@mcp.tool
def addTask(name: str, priorty:str, status="Pending"):
    cursor.execute(
        "INSERT INTO tasks (name, status, priority) VALUES (?, ?, ?)",
        (name, status, priorty)
    )
    conn.commit()
    return "Task Added Successfully"


@mcp.tool
def listAllTasks():
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    tasks = []
    for r in rows:
        tasks.append({
            "id": r[0],
            "name": r[1],
            "status": r[2],
            "priority": r[3]
        })
    return tasks


@mcp.tool
def listCompletedTasks():
    cursor.execute("SELECT * FROM tasks where status='Completed'")
    rows = cursor.fetchall()
    tasks = []
    for r in rows:
        tasks.append({
            "id": r[0],
            "name": r[1],
            "status": r[2],
            "priority": r[3]
        })
    return tasks


@mcp.tool
def listPendingTasks():
    cursor.execute("SELECT * FROM tasks where status='Pending'")
    rows = cursor.fetchall()
    tasks = []
    for r in rows:
        tasks.append({
            "id": r[0],
            "name": r[1],
            "status": r[2],
            "priority": r[3]
        })
    return tasks


@mcp.tool()
def completeTask(task_id: int):
    """Mark a task as completed"""
    
    cursor.execute(
        "UPDATE tasks SET status = 'Completed' WHERE id = ?",
        (task_id,)
    )
    
    conn.commit()

    return f"Task {task_id} marked as completed"


@mcp.tool()
def removeTask(task_id: int):
    """Delete a task from the list"""
    
    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )
    
    conn.commit()

    return f"Task {task_id} removed successfully"


if __name__ == "__main__":
    mcp.run()
