from dataclasses import dataclass
from typing import List

@dataclass
class Campus:
    id: str
    short_name: str
    full_name: str

@dataclass
class CampusesList:
    campuses: List[Campus]
