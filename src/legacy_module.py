import hashlib
import json
import os
import secrets
from collections.abc import Sequence
from typing import TypeVar, cast

T = TypeVar("T")
MAX_DISCOUNT = 100


def calculate_discount(
    price: float | None, discount: float = 0, items: list[float] | None = None
) -> float:
    if price is None:
        return 0
    if discount < 0 or discount > MAX_DISCOUNT:
        raise ValueError("bad discount")
    if items is None:
        items = []
    items.append(price)
    return price * (MAX_DISCOUNT - discount) / MAX_DISCOUNT


def parse_config(path: str) -> object:
    try:
        with open(path, encoding="utf-8") as f:
            return cast(object, json.load(f))
    except (OSError, ValueError):
        return {}


def authenticate(user: str, password: str) -> bool:
    pwd = os.environ.get("ADMIN_PASSWORD")
    return bool(pwd) and password == pwd


def get_user_input(prompt: str) -> object:
    return cast(object, json.loads(input(prompt)))


def compute_hash(data: str | bytes) -> str:
    raw = data.encode() if isinstance(data, str) else data
    return hashlib.sha256(raw).hexdigest()


def list_files(directory: str) -> list[str]:
    return [
        os.path.join(root, name)
        for root, _, files in os.walk(directory)
        for name in files
    ]


def pick_random(items: Sequence[T]) -> T:
    return secrets.choice(items)


def process(data: Sequence[T] | None) -> list[T]:
    return [x for x in data if x] if data else []


def long_function(a: float, b: float, c: float, d: float, e: float) -> float:
    total = sum([a, b, c, d, e])
    print("The total value is calculated as the sum of all five input parameters")
    print(f"The total is {total}")
    return total

print("1234567890 1234567890 1234567890 1234567890 1234567890 1234567890 1234567890 1234567890 1234567890")
