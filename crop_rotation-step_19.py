# === Stage 19: Статусы записей ===
# Project: CropRotation
from enum import Enum


class BedLifecycleStage(Enum):
    EMPTY = "empty"
    PLANTED = "planted"
    HARVESTED = "harvested"
    FALLOW = "fallow"
    WEEDY = "weedy"


# допустимые переходы между статусами жизненного цикла грядки
ALLOWED_TRANSITIONS = {
    BedLifecycleStage.EMPTY: [
        BedLifecycleStage.PLANTED,
        BedLifecycleStage.FALLOW,
        BedLifecycleStage.WEEDY,
    ],
    BedLifecycleStage.PLANTED: [
        BedLifecycleStage.HARVESTED,
        BedLifecycleStage.WEEDY,
        BedLifecycleStage.FALLOW,
    ],
    BedLifecycleStage.HARVESTED: [
        BedLifecycleStage.EMPTY,
        BedLifecycleStage.FALLOW,
        BedLifecycleStage.WEEDY,
    ],
    BedLifecycleStage.FALLOW: [
        BedLifecycleStage.PLANTED,
        BedLifecycleStage.WEEDY,
        BedLifecycleStage.EMPTY,
    ],
    BedLifecycleStage.WEEDY: [
        BedLifecycleStage.EMPTY,
        BedLifecycleStage.PLANTED,
        BedLifecycleStage.HARVESTED,
    ],
}


def can_transition(from_stage, to_stage):
    if from_stage not in ALLOWED_TRANSITIONS:
        return False
    return to_stage in ALLOWED_TRANSITIONS[from_stage]


def transition(from_stage, to_stage):
    if not can_transition(from_stage, to_stage):
        raise ValueError(
            f"переход из {from_stage.name} в {to_stage.name} не разрешён"
        )
    return to_stage
