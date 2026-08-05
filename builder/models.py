from dataclasses import dataclass
from typing import Optional


@dataclass
class Exercise:

    id: int

    name: str

    sheet: str

    image: str

    primary: str

    secondary: str

    reps: str

    sets: int = 3

    notes: str = ""


@dataclass
class MainLift:

    name: str

    one_rm: float

    training_max: float = 0

    week1: list = None

    week2: list = None

    week3: list = None

    deload: list = None