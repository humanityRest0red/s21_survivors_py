import json
from dataclasses import dataclass

@dataclass
class Participant:
	login: str
    class_name: str
    parallel_name: str
    exp_value: int 
    level: int 
    exp_to_next_level: int 
    campus: Campus
    status: str

@dataclass
class ParticipantsList:
	participants: list[Participant]
