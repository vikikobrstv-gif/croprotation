# === Stage 15: Быстрые фильтры ===
# Project: CropRotation
from __future__ import annotations

from datetime import date, datetime, timedelta
from typing import Iterable

DAY = timedelta(days=1)


def _parse(value) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return datetime.fromisoformat(value.strip()).date()
        except ValueError:
            return None
    return None


def today_plots(plots: Iterable["Bedding"]) -> list["Bedding"]:
    target = date.today()
    return [p for p in plots if _parse(p.season_end) == target]


def week_plots(plots: Iterable["Bedding"]) -> list["Bedding"]:
    target = date.today()
    end = target + timedelta(weeks=1)
    return [
        p
        for p in plots
        if _parse(p.season_end) is not None and target <= _parse(p.season_end) <= end
    ]


def overdue_plots(plots: Iterable["Bedding"]) -> list["Bedding"]:
    target = date.today()
    return [
        p
        for p in plots
        if _parse(p.season_end) is not None and _parse(p.season_end) < target
    ]
