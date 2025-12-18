from dataclasses import dataclass

@dataclass
class ParticipantWorkstation:
    cluster_id: int
    cluster_name: str
    row: str
    number: int
