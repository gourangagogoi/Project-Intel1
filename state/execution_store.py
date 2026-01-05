from state.db import cursor, conn

def save_execution(exec_id, step, status, output):
    cursor.execute(
        "INSERT INTO executions VALUES (?, ?, ?, ?)",
        (exec_id, step, status, output)
    )
    conn.commit()
