from dataclasses import dataclass


@dataclass
class User:
    id: int
    username: str
    first_name: str
    last_name: str


@dataclass
class Message:
    text: str
    author: User
    date: int


@dataclass
class Chat:
    id: int
    name: str
    messages: list[Message]
