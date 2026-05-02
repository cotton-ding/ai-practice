# ===== コマンドラインToDoアプリ =====
# タスク管理ができるシンプルなアプリです

import json
import os

# ===== 設定 =====
TASKS_FILE = "tasks.json"  # タスク保存ファイル

# ===== ファイルからタスクを読み込む =====
def load_tasks():
    """保存されたタスクをファイルから読み込む"""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# ===== ファイルにタスクを保存する =====
def save_tasks(tasks):
    """タスクをファイルに保存する"""
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

# ===== タスクを追加する =====
def add_task(tasks):
    """新しいタスクを追加する"""
    task_name = input("新しいタスクを入力: ")
    if task_name.strip() == "":
        print("エラー！タスク名が空です\n")
        return
    
    # 新しいタスクを作成（id, 名前, 完了状態）
    new_task = {
        "id": len(tasks) + 1,
        "name": task_name,
        "completed": False
    }
    tasks.append(new_task)
    print(f"✓ タスク「{task_name}」を追加しました\n")

# ===== タスク一覧を表示する =====
def show_tasks(tasks):
    """全タスクを表示する"""
    if len(tasks) == 0:
        print("タスクはありません\n")
        return
    
    print("\n=== タスク一覧 ===")
    for task in tasks:
        status = "✓ 完了" if task["completed"] else "  未完了"
        print(f"[{task['id']}] {status} : {task['name']}")
    print()

# ===== タスクを完了にする =====
def complete_task(tasks):
    """指定したタスクを完了にする"""
    show_tasks(tasks)
    
    try:
        task_id = int(input("完了にするタスクのIDを入力: "))
        
        # IDが存在するか確認
        for task in tasks:
            if task["id"] == task_id:
                task["completed"] = True
                print(f"✓ 「{task['name']}」を完了にしました\n")
                return
        
        print("エラー！そのIDのタスクは見つかりません\n")
    except ValueError:
        print("エラー！数字を入力してください\n")

# ===== タスクを削除する =====
def delete_task(tasks):
    """指定したタスクを削除する"""
    show_tasks(tasks)
    
    try:
        task_id = int(input("削除するタスクのIDを入力: "))
        
        # IDが存在するか確認して削除
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                deleted_name = task["name"]
                tasks.pop(i)
                print(f"✓ 「{deleted_name}」を削除しました\n")
                return
        
        print("エラー！そのIDのタスクは見つかりません\n")
    except ValueError:
        print("エラー！数字を入力してください\n")

# ===== メニューを表示して操作を受け付ける =====
def show_menu():
    """メニューを表示する"""
    print("===== ToDoアプリ =====")
    print("(1) タスク追加")
    print("(2) タスク一覧表示")
    print("(3) タスク完了")
    print("(4) タスク削除")
    print("(5) 終了")
    print("=" * 20)
    choice = input("選んでください (1-5): ")
    return choice

# ===== メインプログラム =====
def main():
    """メインプログラム"""
    print("ToDoアプリを起動しました\n")
    
    # 保存されたタスクを読み込む
    tasks = load_tasks()
    
    # メインループ
    while True:
        choice = show_menu()
        
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("タスクを保存しました。終了します")
            break
        else:
            print("エラー！1～5の数字を入力してください\n")
        
        # 毎回タスクを保存
        save_tasks(tasks)

# ===== プログラム開始 =====
if __name__ == "__main__":
    main()