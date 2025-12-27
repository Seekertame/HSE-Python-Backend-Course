from typing import Iterable
from models.user import User

def select_top_users_by_rate(users: Iterable[User], top_size: int) -> list[User]:
    ordered = sorted(users, key=lambda u: u.rate, reverse=True)
    return ordered[:top_size]