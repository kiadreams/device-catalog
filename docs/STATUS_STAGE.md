# Статус разработки: Каталог устройств (CustomTkinter + MVVM)

## Текущий прогресс

- **Текущий этап:** Этап 3 — Навигатор окон (`core/router.py`)
- **Статус:** В работе (Задача 3: Реализация `WindowRouter`)

## План и чек-лист этапов

- [x] **Этап 1. Реактивное ядро (`core/observable.py`)**
  - Реализация обобщенного класса `Observable[T]` (паттерн Observer).
- [x] **Этап 2. Слой данных (`models/`)**
  - Создание сущности `Device` (`entities.py`).
  - Создание контракта `IDeviceRepository(Protocol)` и реализации `InMemoryDeviceRepository` (`repository.py`).
- [ ] **Этап 3. Навигатор окон (`core/router.py`)**
  - Реализация `WindowRouter` для управления `CTk` и модальными `CTkToplevel` (паттерн Coordinator).
- [ ] **Этап 4. Логика представлений (`viewmodels/`)**
  - Реализация `MainViewModel` (список, удаление, вызов навигации).
  - Реализация `EditorViewModel` (валидация полей, сохранение).
- [ ] **Этап 5. Интерфейс на CustomTkinter (`views/`)**
  - Создание переиспользуемого компонента карточки устройства (`views/components/`).
  - Верстка главного окна (`main_window.py`) и биндинг к `MainViewModel`.
  - Верстка модального окна редактора (`editor_window.py`) и биндинг к `EditorViewModel`.
- [ ] **Этап 6. Точка входа и DI (`main.py`)**
  - Сборка зависимостей (Composition Root) и запуск цикла событий.
- [ ] **Этап 7. Рефакторинг и SQLite (Бонус)**
  - Замена `InMemoryDeviceRepository` на `SqliteDeviceRepository` без изменения кода UI и ViewModel.

## Принятые архитектурные решения

* **Типизация:** Используем строгую аннотацию типов (синтаксис дженериков PEP 695 `class Foo[T]`, `typing.Protocol`, `collections.abc.Callable`, `TYPE_CHECKING` для разрыва циклических зависимостей).
* **Изоляция слоев:** `models` и `viewmodels` не импортируют `customtkinter` или `tkinter`.
* **Навигация:** Окна не инстанцируют друг друга напрямую, всё идет через `WindowRouter`.

## Заметки / Что нужно доработать

- `models/repository.py`: При желании убрать блок `if TYPE_CHECKING:` и импортировать `Device` напрямую на уровне модуля.
