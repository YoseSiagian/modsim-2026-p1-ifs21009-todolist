from entities.Todo import Todo
from repositories.TodoRepository import TodoRepository

class TodoService():
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository

    def show_todos(self):
        todos = self.todo_repository.get_all_todos()
        print("Daftar Todo:")
        if not todos:
            print("- Data todo belum tersedia!")
            return

        for counter, todo in enumerate(todos, start=1):
            print(todo)

    def add_todo(self, title: str):
        new_todo = Todo(title=title)
        self.todo_repository.add_todo(new_todo)

    def remove_todo(self, id: int):
        success = self.todo_repository.remove_todo(id)
        if not success:
            print(f"[!] Gagal menghapus todo dengan ID: {id}.")

    # ========================
    # STUDI KASUS 3.1
    # ========================

    def update_todo(self, id: int, new_title: str):
        todos = self.todo_repository.get_all_todos()

        if id < 1 or id > len(todos):
            print("[!] ID todo tidak valid.")
            return

        todos[id - 1].title = new_title
        print("[✓] Todo berhasil diperbarui.")

    def search_todos(self, keyword: str):
        todos = self.todo_repository.get_all_todos()
        results = []

        for todo in todos:
            if keyword.lower() in todo.title.lower():
                results.append(todo)

        print("Hasil Pencarian:")
        if not results:
            print("- Todo tidak ditemukan.")
            return

        for counter, todo in enumerate(results, start=1):
            print(todo)

    def sort_todos(self):
        todos = self.todo_repository.get_all_todos()
        todos.sort(key=lambda todo: todo.title.lower())
        print("[✓] Todo berhasil diurutkan (A-Z).")
