from typing import Dict, Any
from aiogram_dialog import DialogManager

async def getter_start(dialog_manager: DialogManager, **kwargs) -> Dict[str, Any]:
    # возвращает отображения если в start_data есть данные и это ключи
    if dialog_manager.start_data:
        if "deleted" in dialog_manager.start_data:
            return {"deleted": dialog_manager.start_data["deleted"]}
        if "created" in dialog_manager.start_data:
            return {"created": dialog_manager.start_data["created"]}
        if "changed" in dialog_manager.start_data:
            return {"changed": dialog_manager.start_data["changed"]}
    return {}

# возвращает словарь для лист_виндовс, данные берутся из списка задач из start_data
async def getter_tasks_list(dialog_manager: DialogManager, **kwargs) -> Dict[str, Any]:
    tasks = dialog_manager.start_data["tasks"]
    return {"tasks": tasks}

# возвращает к. задачу в виде словаря
async def getter_task_info(dialog_manager: DialogManager, **kwargs) -> Dict[str, Any]:
    info: dict = dialog_manager.start_data["info_task"]
    return info
