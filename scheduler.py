from datetime import datetime
from models import get_vaccines, get_records

def due_vaccines(child_dob, child_id):
    from datetime import datetime
from models import get_vaccines, get_records

def due_vaccines(child_dob, child_id):
    dob = datetime.fromisoformat(child_dob)
    today = datetime.now()
    age_years = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    age_months = (today.year - dob.year) * 12 + today.month - dob.month

    if age_years >= 10:
        return []  # No vaccines needed after age 10

    done = {v_id for v_id, _ in get_records(child_id)}
    due = []
    for v_id, name, min_age, max_age in get_vaccines():
        if v_id in done:
            continue
        if min_age <= age_months and (max_age == 0 or age_years <= max_age):
            due.append(name)
    return due



