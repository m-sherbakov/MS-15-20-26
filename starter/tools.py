import json
from pathlib import Path

SCHEDULE = json.loads(Path(__file__).with_name("schedule.json").read_text(encoding="utf-8"))


def ping() -> str:
    """Проверить связь с сервером"""
    return "pong"


def lookup_club_room(club_id: str) -> str:
    """Найти аудиторию клуба по точному идентификатору"""
    ans = "Клуб не найден"
    for i in range(len(SCHEDULE)):
        if SCHEDULE[i]["club_id"] == club_id:
            ans = SCHEDULE[i]["room"]
            break
    return ans