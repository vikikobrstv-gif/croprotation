# === Stage 16: Поиск дубликатов ===
# Project: CropRotation
import re
import unicodedata


def normalize_text(value):
    if value is None:
        return ""
    value = unicodedata.normalize("NFKD", str(value))
    value = re.sub(r"[\s\u00A0]+", " ", value)
    value = re.sub(r"[^\w\s-]", "", value, flags=re.UNICODE)
    return value.strip().lower()


def normalize_area(value):
    if value is None:
        return ""
    text = str(value).strip()
    digits = re.findall(r"\d+(\.\d+)?", text)
    if not digits:
        return ""
    return digits[0]


def normalize_season(value):
    if value is None:
        return ""
    return str(value).strip().lower()


def normalize_crop(value):
    if value is None:
        return ""
    return str(value).strip().lower()


def normalize_row(row):
    return (
        normalize_text(row.get("название")),
        normalize_area(row.get("площадь")),
        normalize_crop(row.get("культура")),
        normalize_season(row.get("сезон")),
    )


def normalize_key(row):
    return normalize_row(row)


def find_duplicate_rows(rows):
    groups = {}
    for row in rows:
        key = normalize_key(row)
        if key == ("", "", "", ""):
            continue
        groups.setdefault(key, []).append(row)
    duplicates = {key: rows for key, rows in groups.items() if len(rows) > 1}
    return duplicates


def find_duplicate_field_names(rows):
    seen = set()
    duplicates = []
    for row in rows:
        name = normalize_row(row)[0]
        if name in seen:
            duplicates.append(row)
        else:
            seen.add(name)
    return duplicates


def find_duplicate_crops(rows):
    seen = set()
    duplicates = []
    for row in rows:
        crop = normalize_row(row)[2]
        if crop in seen:
            duplicates.append(row)
        else:
            seen.add(crop)
    return duplicates


def find_duplicate_seasons(rows):
    seen = set()
    duplicates = []
    for row in rows:
        season = normalize_row(row)[3]
        if season in seen:
            duplicates.append(row)
        else:
            seen.add(season)
    return duplicates


def find_duplicate_areas(rows):
    seen = set()
    duplicates = []
    for row in rows:
        area = normalize_row(row)[1]
        if area in seen:
            duplicates.append(row)
        else:
            seen.add(area)
    return duplicates
