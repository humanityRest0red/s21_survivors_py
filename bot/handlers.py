import json
import os
import time
from pathlib import Path
from service import MyService
from utils import participants_from_json, slices_diff

def participant_seat_info(ms: MyService, login: str) -> str:
    workstation = ms.participants_workstation(login)
    if workstation is None:
        return f"Ошибка: Не удалось получить данные о рабочем месте для {login}"

    msg = f"{login}: {workstation['cluster_name']}-{workstation['row']}{workstation['number']}\n"
    return msg

def survivors(ms: MyService) -> str:
    etalon_class_name = "23_10_MSK"
    msg = f"{etalon_class_name}\n\n"
    count = 0
    participants = ms.participants()
    levels = {}

    for participant in participants:
        if participant.class_name == etalon_class_name:
            msg += f"{participant.login}: {participant.level} lvl\n"
            levels[participant.level] = levels.get(participant.level, 0) + 1
            count += 1

    msg += f"\n{count} students survived from {etalon_class_name}\n"

    for level, cnt in levels.items():
        msg += f"\n{cnt} students have level {level}"

    return msg

def all4msk_tribes_logins(ms: MyService) -> tuple:
    tribes = {
        156: "Саламандры",
        157: "Медоеды",
        158: "Альпаки",
        159: "Капибары",
    }

    all_logins = []
    msg = ""
    sum_count = 0

    for coalition_id, coalition_name in tribes.items():
        logins = ms.tribe_logins(coalition_id)
        all_logins.extend(logins)

        count = len(logins)
        sum_count += count
        msg += f"{coalition_name}: {count}\n"

    msg += f"\nВсего: {sum_count}\n"
    data = json.dumps({"participants": all_logins})

    old_logins = participants_from_json()
    diff = slices_diff(old_logins, all_logins)

    for login in diff:
        msg += f"\n{login}"
        # time.sleep(0.5)

    json_path = Path("jsons") / "participants_new.json"
    json_path.write_text(data)

    return msg, all_logins
