# === Stage 13: Группировка ===
# Project: CropRotation
def group_by_area(beds, key="площадь"):
    """Группирует грядки по значению поля key и считает количество в каждой группе.

    Возвращает список кортежей (ключ, [грядки], количество).
    """
    groups = {}
    for bed in beds:
        area = bed.get(key)
        groups.setdefault(area, []).append(bed)

    result = []
    for area, beds_in_group in groups.items():
        result.append((area, beds_in_group, len(beds_in_group)))

    return result


def summarize(beds, key="площадь"):
    """Выводит сводку группировки грядок по полю key."""
    for area, beds_in_group, count in group_by_area(beds, key):
        print(f"Площадь {area}: {count} грядок")


if __name__ == "__main__":
    sample = [
        {"название": "Грядка 1", "площадь": 4, "культура": "помидор", "сезон": "лето"},
        {"название": "Грядка 2", "площадь": 4, "культура": "морковь", "сезон": "лето"},
        {"название": "Грядка 3", "площадь": 6, "культура": "укроп", "сезон": "лето"},
        {"название": "Грядка 4", "площадь": 4, "культура": "баклажан", "сезон": "лето"},
    ]
    summarize(sample)
