from dataclasses import dataclass, asdict
from typing import List, Optional

@dataclass
class Patient:
    id: str
    severity: str  # Critical, High, Moderate, Low
    bed_req: int
    staff_req: int
    benefit: int
    patient_type: str  # ICU, General

    def to_dict(self):
        return asdict(self)

@dataclass
class AllocationResult:
    selected_ids: List[str]
    total_benefit: int
    used_beds: int
    used_staff: int
    runtime: float
    algorithm: str
