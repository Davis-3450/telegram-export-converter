from pathlib import Path

from app.models import Chat, Message


class TeleChat(Chat):
    def __add__(self, new_msg: Message):
        self.messages.append(new_msg)


class Scraper:
    def __init__(self, root: Path, id: int, name: str) -> None:
        self.root = root
        self.chat = TeleChat(
            id=id if id else 0, name=name if name else "None", messages=[]
        )

    def _iter_files():
        yield

    def _iter_conv():
        yield
