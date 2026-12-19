"""FR-01: призначення майстра на нову заявку за зоною виїзду."""


def assign_master(request: dict, master: dict) -> tuple[bool, str]:
    """Призначає майстра або повертає причину відмови без зміни заявки."""
    if request.get("status") != "new":
        return False, "Заявка не має статусу new."

    if request.get("technician_id") not in (None, ""):
        return False, "Для заявки вже призначено майстра."

    if not master.get("active", False):
        return False, "Майстер неактивний."

    zone = request.get("zone")
    zones = master.get("zones", [])
    if zone not in zones:
        return False, "Майстер не обслуговує зону заявки."

    # Змінюємо заявку лише після успішної перевірки всіх умов.
    request["technician_id"] = master["id"]
    request["status"] = "in_progress"
    return True, "Майстра успішно призначено."


def demo() -> None:
    """Демонстрація критеріїв приймання AC-01, AC-02 та AC-03."""
    cases = [
        (
            "AC-01",
            {"id": 7, "active": True, "zones": [1, 2]},
            {"id": 101, "zone": 2, "status": "new", "technician_id": None},
            True,
        ),
        (
            "AC-02",
            {"id": 7, "active": True, "zones": [1, 2]},
            {"id": 102, "zone": 3, "status": "new", "technician_id": None},
            False,
        ),
        (
            "AC-03",
            {"id": 7, "active": False, "zones": [1, 2]},
            {"id": 103, "zone": 2, "status": "new", "technician_id": None},
            False,
        ),
    ]

    for code, master, request, expected in cases:
        before = request.copy()
        assigned, message = assign_master(request, master)
        assert assigned is expected, f"{code}: неочікуваний результат"
        if not expected:
            assert request == before, f"{code}: заявка не повинна змінюватися"
        print(f"{code}: {'PASS' if assigned is expected else 'FAIL'} — {message}")


if __name__ == "__main__":
    demo()
