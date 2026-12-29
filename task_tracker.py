
def calculate_progress(completed, total):
    if total <= 0:
        raise ValueError("Total must be greater than zero")

    if completed < 0:
        raise ValueError("Completed cannot be negative")

    if completed > total:
        raise ValueError("Completed cannot exceed total")

    return round((completed / total) * 100, 2)
