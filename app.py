from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
# Для простоты используем список в памяти. При перезапуске сервера задачи сбросятся.
todos = []

@app.route('/')
def index():
    """Главная страница: отображает список задач."""
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add_todo():
    """Обрабатывает добавление новой задачи из формы."""
    todo_content = request.form.get('todo_content')
    if todo_content and todo_content.strip():  # Проверяем, что задача не пустая
        todos.append({'content': todo_content.strip(), 'done': False})
    return redirect(url_for('index'))

@app.route('/toggle/<int:todo_id>')
def toggle_todo(todo_id):
    """Изменяет статус задачи (выполнена/не выполнена)."""
    if 0 <= todo_id < len(todos):
        todos[todo_id]['done'] = not todos[todo_id]['done']
    return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>')
def delete_todo(todo_id):
    """Удаляет задачу по её ID."""
    if 0 <= todo_id < len(todos):
        todos.pop(todo_id)
    return redirect(url_for('index'))

@app.route('/health')
def health_check():
    """Простой эндпоинт для проверки здоровья приложения (пригодится для DevOps)."""
    return 'OK', 200

if __name__ == '__main__':
    # Запускаем сервер на всех доступных интерфейсах (0.0.0.0) для работы внутри Docker
    app.run(debug=True, host='0.0.0.0', port=5000)