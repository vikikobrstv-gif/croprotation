# === Stage 12: Теги ===
# Project: CropRotation
from typing import Dict, List, Optional


class Tag:
    def __init__(self, name: str, category: str = "default"):
        self.name = name
        self.category = category

    def __repr__(self) -> str:
        return f"Tag(name={self.name!r}, category={self.category!r})"


class GardenBed:
    def __init__(self, name: str, area: float, culture: str, season: str):
        self.name = name
        self.area = area
        self.culture = culture
        self.season = season
        self.tags: List[Tag] = []

    def add_tag(self, name: str, category: Optional[str] = None) -> Tag:
        tag = Tag(name, category)
        if tag not in self.tags:
            self.tags.append(tag)
        return tag

    def remove_tag(self, name: str) -> bool:
        for index, tag in enumerate(self.tags):
            if tag.name == name:
                del self.tags[index]
                return True
        return False

    def get_tags(self, category: Optional[str] = None) -> List[Tag]:
        if category is None:
            return list(self.tags)
        return [tag for tag in self.tags if tag.category == category]

    def find_tag(self, name: str) -> Optional[Tag]:
        for tag in self.tags:
            if tag.name == name:
                return tag
        return None

    def __repr__(self) -> str:
        tags_repr = ", ".join(t.name for t in self.tags) or "none"
        return (f"GardenBed(name={self.name!r}, area={self.area}, "
                f"culture={self.culture!r}, season={self.season!r}, "
                f"tags=[{tags_repr}])")


def search_by_tag(bed: GardenBed, name: str) -> Optional[Tag]:
    return bed.find_tag(name)


def add_tag_to_bed(bed: GardenBed, name: str, category: Optional[str] = None) -> Tag:
    return bed.add_tag(name, category)


def remove_tag_from_bed(bed: GardenBed, name: str) -> bool:
    return bed.remove_tag(name)


def get_tags_by_category(bed: GardenBed, category: str) -> List[Tag]:
    return bed.get_tags(category)


if __name__ == "__main__":
    bed = GardenBed("Рассада", 1.5, "томат", "весна")
    add_tag_to_bed(bed, "теплолюбивое")
    add_tag_to_bed(bed, "плодово-ягодное", category="тип")
    print(bed)
    print(search_by_tag(bed, "теплолюбивое"))
    print(remove_tag_from_bed(bed, "теплолюбивое"))
    print(bed)
    print(get_tags_by_category(bed, "тип"))
