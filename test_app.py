import pytest
from app import app

# Фикстура для создания тестового клиента Flask
@pytest.fixture
def client():
    with app.test_client() as client:
        # На время тестов можно изменить конфигурацию, если нужно
        yield client

def test_index_page(client):
    """Тест: Главная страница должна открываться и возвращать статус 200."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'DevOps To-Do List' in response.data

def test_health_endpoint(client):
    """Тест: Эндпоинт здоровья должен всегда возвращать 'OK'."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.data == b'OK'

def test_add_todo(client):
    """Тест: Добавление новой задачи через POST-запрос."""
    test_task_content = "Протестировать приложение"
    response = client.post('/add', data={'todo_content': test_task_content}, follow_redirects=True)
    assert response.status_code == 200
    assert test_task_content.encode() in response.data  # Ищем нашу задачу на отрендеренной странице

# Запуск тестов: pytest test_app.py -v