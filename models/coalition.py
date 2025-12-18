from dataclasses import dataclass
from typing import List

@dataclass
class Coalition:
    coalition_id: int
    name: str

@dataclass
class CoalitionsList:
    coalitions: List[Coalition]
