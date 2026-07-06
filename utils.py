import random
from typing import List
from models import Patient

def generate_random_patients(n: int) -> List[Patient]:
    """Generates a list of random patients with realistic severity-based requirements."""
    patients = []
    severities = ["Critical", "High", "Moderate", "Low"]
    
    for i in range(1, n + 1):
        sev = random.choices(severities, weights=[15, 25, 35, 25])[0]
        ptype = "ICU" if sev in ["Critical", "High"] else "General"
        
        if sev == "Critical":
            bed_req = random.randint(1, 2)
            staff_req = random.randint(3, 6)
            benefit_base = 80
        elif sev == "High":
            bed_req = 1
            staff_req = random.randint(2, 4)
            benefit_base = 60
        elif sev == "Moderate":
            bed_req = 1
            staff_req = random.randint(1, 2)
            benefit_base = 35
        else:
            bed_req = 1
            staff_req = 1
            benefit_base = 15
            
        benefit = benefit_base + random.randint(-5, 15)
        
        patients.append(Patient(
            id=f"P-{i:03d}",
            severity=sev,
            bed_req=max(1, bed_req),
            staff_req=max(1, staff_req),
            benefit=max(1, benefit),
            patient_type=ptype
        ))
    return patients

def export_to_csv(patients: List[Dict[str, Any]], filename: str):
    import pandas as pd
    df = pd.DataFrame(patients)
    df.to_csv(filename, index=False)
    return filename
