# === Stage 14: Постраничный вывод ===
# Project: CropRotation
from typing import List, Dict, Any, Iterator


class Page(object):
    """Результат пагинации списка грядок."""

    def __init__(self, items: List[Any], page_number: int, page_size: int):
        self.items = items
        self.page_number = page_number
        self.page_size = page_size

    def __iter__(self) -> Iterator[Any]:
        return iter(self.items)

    def __len__(self) -> int:
        return len(self.items)

    def __getitem__(self, index: int) -> Any:
        return self.items[index]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "items": self.items,
            "page_number": self.page_number,
            "page_size": self.page_size,
        }

    def __repr__(self) -> str:
        return "Page(%s)" % (self.to_dict(),)


def paginate(items: List[Any], page_number: int, page_size: int) -> Page:
    """Реализация пагинации списка."""
    if page_size <= 0:
        raise ValueError("Размер страницы должен быть положительным")
    if page_number < 1:
        raise ValueError("Номер страницы должен быть не меньше 1")

    start = (page_number - 1) * page_size
    return Page(items[start:start + page_size], page_number, page_size)


def get_page_count(items: List[Any], page_size: int) -> int:
    """Количество страниц для заданного размера страницы."""
    return (len(items) + page_size - 1) // page_size
