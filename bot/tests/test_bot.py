import pytest
from unittest.mock import AsyncMock, patch, ANY
from aiogram.types import Message, CallbackQuery
from dialogs.windows import (
    start_router,
    get_task_list,
    collect_info_new_task_text,
    collect_data_for_change_task_text,
    delete_task,
    MainStates,
)
@pytest.mark.asyncio
async def test_start_command():
    """Тест хэндлера /start"""
    message = AsyncMock(spec=Message)
    dialog_manager = AsyncMock()

    # ищем хэндлер /start
    handler = None
    for h in start_router.message_handlers:
        if h.filters[0].command == ["start"]:
            handler = h
            break
    assert handler is not None
    # вызываем хэндлер
    await handler.callback(message, dialog_manager)
    # проверяем, что FSM стартовал
    dialog_manager.start.assert_called_once_with(MainStates.START, mode=ANY)

@pytest.mark.asyncio
async def test_get_task_list():
    """Тест кнопки 'Показать задачи'"""
    callback = AsyncMock(spec=CallbackQuery)
    callback.from_user.id = 123
    dialog_manager = AsyncMock()

    with patch("dialogs.windows.api_client.get_all_tasks", new_callable=AsyncMock) as mock_get_tasks:
        mock_get_tasks.return_value = [{"title": "Test Task", "pk_task": "1"}]
        with patch("dialogs.windows.api_client.convert_list_tasks") as mock_convert:
            mock_convert.return_value = [{"title": "Test Task", "pk_task": "1"}]

            await get_task_list(callback, None, dialog_manager)

    dialog_manager.start.assert_called_once_with(
        MainStates.LIST, data={"tasks": [{"title": "Test Task", "pk_task": "1"}]}
    )

@pytest.mark.asyncio
async def test_collect_info_new_task_text():
    """Тест текстового ввода новой задачи"""
    message = AsyncMock(spec=Message)
    message.from_user.id = 123
    dialog_manager = AsyncMock()

    fake_find = AsyncMock()
    fake_find.get_value.side_effect = ["Title", "Description", "tag1,tag2"]
    dialog_manager.find.return_value = fake_find
    dialog_manager.start_data = {}

    with patch("dialogs.windows.api_client.create_new_task", new_callable=AsyncMock) as mock_create:
        await collect_info_new_task_text(message, None, dialog_manager, "2025-11-03 15:00")

    dialog_manager.start.assert_called_once_with(MainStates.START, mode=ANY, data={"created": True})
@pytest.mark.asyncio
async def test_delete_task():
    """Тест удаления задачи"""
    callback = AsyncMock(spec=CallbackQuery)
    callback.from_user.id = 123
    dialog_manager = AsyncMock()
    dialog_manager.start_data = {"info_task": {"pk_task": "1"}}

    with patch("dialogs.windows.api_client.delete_task", new_callable=AsyncMock) as mock_delete:
        await delete_task(callback, None, dialog_manager)

    mock_delete.assert_called_once_with("1")
    dialog_manager.start.assert_called_once_with(MainStates.START, data={"deleted": True})

@pytest.mark.asyncio
async def test_collect_data_for_change_task_text():
    """Тест изменения задачи через текстовый ввод"""
    message = AsyncMock(spec=Message)
    message.from_user.id = 123
    dialog_manager = AsyncMock()
    dialog_manager.start_data = {"pk_task": "1"}

    fake_find = AsyncMock()
    fake_find.get_value.side_effect = ["New Title", "New Description", "tag1,tag2"]
    dialog_manager.find.return_value = fake_find

    with patch("dialogs.windows.api_client.change_task", new_callable=AsyncMock) as mock_change:
        await collect_data_for_change_task_text(message, None, dialog_manager, "2025-11-03 16:00")

    mock_change.assert_called_once()
    dialog_manager.start.assert_called_once_with(MainStates.START, mode=ANY, data={"changed": True})