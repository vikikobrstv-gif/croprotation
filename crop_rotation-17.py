# === Stage 17: Массовое обновление ===
# Project: CropRotation
from dataclasses import dataclass, field
from typing import List, Callable, Optional


@dataclass
class Bed:
    name: str
    area: float
    crop: str
    season: str


def preview_changes(
    beds: List[Bed],
    predicate: Callable[[Bed], bool],
    mutators: List[Callable[[Bed], None]],
) -> List[dict]:
    """Формирует список предлагаемых изменений для грядок,
    соответствующих условию, без применения мутаторов."""
    changes: List[dict] = []
    for bed in beds:
        if predicate(bed):
            before = dict(crop=bed.crop, season=bed.season)
            for mutator in mutators:
                mutator(bed)
            after = dict(crop=bed.crop, season=bed.season)
            if before == after:
                continue
            changes.append({"name": bed.name, "before": before, "after": after})
    return changes


def apply_changes(
    beds: List[Bed],
    predicate: Callable[[Bed], bool],
    mutators: List[Callable[[Bed], None]],
) -> int:
    """Применяет выбранные мутаторы к грядкам, соответствующим условию."""
    applied = 0
    for bed in beds:
        if predicate(bed):
            for mutator in mutators:
                mutator(bed)
            applied += 1
    return applied


def build_selector(
    beds: List[Bed],
    predicate: Callable[[Bed], bool],
    crop: Optional[str] = None,
    season: Optional[str] = None,
    exclude_crop: Optional[str] = None,
) -> Callable[[Bed], bool]:
    """Создаёт составной предикат на основе простых условий."""
    conditions: List[Callable[[Bed], bool]] = []
    if crop is not None:
        conditions.append(lambda b, c=crop: b.crop == c)
    if season is not None:
        conditions.append(lambda b, s=season: b.season == s)
    if exclude_crop is not None:
        conditions.append(lambda b, e=exclude_crop: b.crop != e)
    if not conditions:
        return lambda b: True
    return lambda b: all(c(b) for c in conditions)


def mass_update(
    beds: List[Bed],
    crop: Optional[str] = None,
    season: Optional[str] = None,
    exclude_crop: Optional[str] = None,
    new_crop: Optional[str] = None,
    new_season: Optional[str] = None,
) -> dict:
    """Реализует массовое обновление выбранных грядок с предварительным
    просмотром и применением изменений."""
    selector = build_selector(
        beds,
        predicate=lambda b: True,
        crop=crop,
        season=season,
        exclude_crop=exclude_crop,
    )

    def set_crop(bed: Bed) -> None:
        if new_crop is not None:
            bed.crop = new_crop

    def set_season(bed: Bed) -> None:
        if new_season is not None:
            bed.season = new_season

    mutators: List[Callable[[Bed], None]] = [set_crop, set_season]

    changes = preview_changes(beds, selector, mutators)
    if changes:
        apply_changes(beds, selector, mutators)
    return {"changed": len(changes), "changes": changes}


if __name__ == "__main__":
    sample = [
        Bed("Грядка 1", 1.5, "томат", "лето"),
        Bed("Грядка 2", 1.2, "картофель", "лето"),
        Bed("Грядка 3", 2.0, "морковь", "весна"),
    ]

    update = mass_update(
        sample,
        season="лето",
        new_crop="баклажан",
    )
    for bed in sample:
        print(f"{bed.name}: {bed.crop} ({bed.season})")
    print(f"Изменено грядок: {update['changed']}")
    for change in update["changes"]:
        print(change)
