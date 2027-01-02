import httpx
import reflex as rx
from typing import TypedDict

class UserCreate(TypedDict):
    first_name: str
    last_name: str
    email: str
    password: str
    role: str
    must_reset_password: bool = False