# ===== Flask版 SQLite ToDoアプリ =====
# ブラウザでタスクの一覧表示・追加・完了・削除・検索ができます。
# データは tasks.db というSQLiteデータベースに保存されます。

import os
import sqlite3
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for


BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "tasks.db"

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)


def get_connection():
    """SQLiteに接続する"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """tasksテーブルがなければ作成する"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            completed INTEGER NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def get_tasks(keyword=""):
    """タスク一覧を取得する。keywordがあれば部分一致で検索する"""
    conn = get_connection()
    cursor = conn.cursor()

    if keyword:
        cursor.execute(
            "SELECT id, name, completed FROM tasks WHERE name LIKE ? ORDER BY id",
            (f"%{keyword}%",),
        )
    else:
        cursor.execute("SELECT id, name, completed FROM tasks ORDER BY id")

    tasks = cursor.fetchall()
    conn.close()
    return tasks


@app.route("/")
def index():
    """トップページ。タスク一覧と検索結果を表示する"""
    keyword = request.args.get("q", "").strip()
    tasks = get_tasks(keyword)
    return render_template("index.html", tasks=tasks, keyword=keyword)


@app.route("/add", methods=["POST"])
def add_task():
    """入力されたタスクを追加する"""
    name = request.form.get("name", "").strip()
    if name:
        conn = get_connection()
        conn.execute(
            "INSERT INTO tasks (name, completed) VALUES (?, ?)",
            (name, 0),
        )
        conn.commit()
        conn.close()

    return redirect(url_for("index"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    """指定されたタスクを完了にする"""
    conn = get_connection()
    conn.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    """指定されたタスクを削除する"""
    conn = get_connection()
    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


init_db()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
