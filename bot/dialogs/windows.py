from datetime import datetime, date
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram_dialog import Dialog, Window, DialogManager, StartMode
from aiogram_dialog.widgets.kbd import Button, Back, Select, Row, Next
from aiogram_dialog.widgets.input import TextInput
from aiogram_dialog.widgets.text import Const, Format
from aiogram.fsm.state import State, StatesGroup
from .getters import getter_start, getter_tasks_list, getter_task_info
from utils import api_client


# ======== FSM STATES ========
class MainStates(StatesGroup):
    START = State()
    LIST = State()
    INFO_TASK = State()


class CreateTask(StatesGroup):
    TITLE = State()
    DESCRIPTION = State()
    TAGS = State()
    DATE_END = State()


class ChangeTask(StatesGroup):
    TITLE = State()
    DESCRIPTION = State()
    TAGS = State()
    DATE_END = State()


# ======== ROUTER ========
start_router = Router()


@start_router.message(CommandStart())
async def start(message: Message, dialog_manager: DialogManager):
    await dialog_manager.start(MainStates.START, mode=StartMode.RESET_STACK)


# ======== CALLBACK HANDLERS ========
async def get_task_list(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    result = await api_client.get_all_tasks(callback.from_user.id)
    tasks = api_client.convert_list_tasks(result)
    await dialog_manager.start(MainStates.LIST, data={"tasks": tasks})


async def create_task(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    await dialog_manager.start(CreateTask.TITLE, mode=StartMode.RESET_STACK)


# ======== текстовый ввод даты ========
async def collect_info_new_task_text(message: Message, widget, dialog_manager: DialogManager, input_data: str):
    title = dialog_manager.find("task_title").get_value()
    description = dialog_manager.find("task_description").get_value()
    tags: str = dialog_manager.find("task_tags").get_value()
    date_str = input_data.strip()

    try:
        convert_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
    except ValueError:
        await message.answer(
            "Неверный формат даты/времени.\n"
            "Введите в формате: ГГГГ-ММ-ДД ЧЧ:ММ\n"
            "Пример: 2025-10-26 14:30"
        )
        return

    data = {
        "tg_id": message.from_user.id,
        "title": title,
        "description": description,
        "tags": [{"name": tag.strip()} for tag in tags.split(",") if tag.strip()],
        "date_end": convert_date.isoformat(),
    }

    await api_client.create_new_task(data)
    await dialog_manager.start(MainStates.START, mode=StartMode.RESET_STACK, data={"created": True})


# ======== TASK INFO ========
async def get_info_task(callback: CallbackQuery, button: Button, dialog_manager: DialogManager, item_id: str):
    result = await api_client.get_info_task(item_id)
    task_data = api_client.convert_info_task(result)
    await dialog_manager.start(MainStates.INFO_TASK, data={"info_task": task_data})


# ======== также текстовый ввод даты ========
async def collect_data_for_change_task_text(message: Message, widget, dialog_manager: DialogManager, input_data: str):
    pk_task = dialog_manager.start_data["pk_task"]
    title = dialog_manager.find("task_title").get_value()
    description = dialog_manager.find("task_description").get_value()
    tags: str = dialog_manager.find("task_tags").get_value()
    date_str = input_data.strip()

    try:
        convert_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
    except ValueError:
        await message.answer(
            "Неверный формат даты/времени.\n"
            "Введите в формате: ГГГГ-ММ-ДД ЧЧ:ММ\n"
            "Пример: 2025-10-26 14:30"
        )
        return

    data = {
        "tg_id": message.from_user.id,
        "title": title,
        "description": description,
        "tags": [{"name": tag.strip()} for tag in tags.split(",") if tag.strip()],
        "date_end": convert_date.isoformat(),
    }

    await api_client.change_task(data, pk_task)
    await dialog_manager.start(MainStates.START, mode=StartMode.RESET_STACK, data={"changed": True})


async def change_task(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    pk_task = dialog_manager.start_data["info_task"]["pk_task"]
    await dialog_manager.start(ChangeTask.TITLE, mode=StartMode.RESET_STACK, data={"pk_task": pk_task})


# ======== DELETE TASK ========
async def delete_task(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    task_id = dialog_manager.start_data["info_task"]["pk_task"]
    await api_client.delete_task(task_id)
    await dialog_manager.start(MainStates.START, data={"deleted": True})


# ======== DIALOG WINDOWS ========
start_window = Window(
    Const("ToDo бот запущен"),
    Const("Задача создана!", when="created"),
    Const("Задача удалена!", when="deleted"),
    Const("Изменения сохранены!", when="changed"),
    Button(Const("Показать задачи"), id="list_tasks", on_click=get_task_list),
    Button(Const("Добавить задачу"), id="create_task", on_click=create_task),
    state=MainStates.START,
    getter=getter_start,
)

create_dialog = Dialog(
    Window(
        Const("Введите название"),
        TextInput(id="task_title", on_success=Next()),
        Back(Const("Назад")),
        state=CreateTask.TITLE,
    ),
    Window(
        Const("Введите описание"),
        TextInput(id="task_description", on_success=Next()),
        state=CreateTask.DESCRIPTION,
    ),
    Window(
        Const("Введите категории (через запятую)"),
        TextInput(id="task_tags", on_success=Next()),
        state=CreateTask.TAGS,
    ),
    Window(
        Const("Введите дату и время в формате ГГГГ-ММ-ДД ЧЧ:ММ (пример: 2025-10-26 14:30)"),
        TextInput(id="task_date_end", on_success=collect_info_new_task_text),
        state=CreateTask.DATE_END,
    ),
)

change_dialog = Dialog(
    Window(
        Const("Введите новое название"),
        TextInput(id="task_title", on_success=Next()),
        Back(Const("Назад")),
        state=ChangeTask.TITLE,
    ),
    Window(
        Const("Введите новое описание"),
        TextInput(id="task_description", on_success=Next()),
        state=ChangeTask.DESCRIPTION,
    ),
    Window(
        Const("Введите новые категории (через запятую)"),
        TextInput(id="task_tags", on_success=Next()),
        state=ChangeTask.TAGS,
    ),
    Window(
        Const("Введите новую дату и время в формате ГГГГ-ММ-ДД ЧЧ:ММ (пример: 2025-10-26 14:30)"),
        TextInput(id="task_date_end", on_success=collect_data_for_change_task_text),
        state=ChangeTask.DATE_END,
    ),
)

list_window = Window(
    Const("Список задач:"),
    Select(
        Format("{item[title]}"),
        id="select_task",
        item_id_getter=lambda item: item["pk_task"],
        items="tasks",
        on_click=get_info_task,
    ),
    Back(Const("Назад")),
    getter=getter_tasks_list,
    state=MainStates.LIST,
)

info_window = Window(
    Format(
        "{title}\n"
        "Создана: {created_at}\n\n"
        "Описание: {description}\n"
        "Дата выполнения: {date_end}\n\n"
        "Теги: {tags}"
    ),
    Row(
        Button(Const("Удалить"), id="delete_btn", on_click=delete_task),
        Button(Const("Изменить"), id="change_btn", on_click=change_task),
    ),
    Back(Const("Назад")),
    state=MainStates.INFO_TASK,
    getter=getter_task_info,
)

start_dialog = Dialog(start_window, list_window, info_window)
