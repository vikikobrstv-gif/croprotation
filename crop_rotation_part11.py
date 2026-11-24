# === Stage 11: Поиск по нескольким словам ===
# Project: CropRotation
import re


def _parse_exclusions(pattern):
    exclusions = []
    for token in pattern.split():
        if token.startswith('-'):
            exclusions.append(token[1:].lower())
    return exclusions


def _tokenize(pattern):
    tokens = []
    for chunk in re.findall(r'\w+|[^\w\s]+', pattern):
        if chunk:
            tokens.append(chunk)
    return tokens


def _words_present(tokens, text):
    words = set()
    for token in tokens:
        if token.startswith('-'):
            continue
        if token in text:
            words.add(token)
    return words


def search_bed(pattern, beds):
    exclusions = _parse_exclusions(pattern)
    tokens = _tokenize(pattern)
    words = _words_present(tokens, pattern)

    if not words:
        return []

    result = []
    for bed in beds:
        text = ' '.join([
            bed.get('name', ''),
            bed.get('crop', ''),
            bed.get('season', ''),
        ]).lower()

        if not _words_present(words, text):
            continue

        if any(exclusion in text for exclusion in exclusions):
            continue

        result.append(bed)

    return result


if __name__ == '__main__':
    beds = [
        {'name': 'Северная грядка', 'area': 1.5, 'crop': 'помидоры', 'season': 'лето'},
        {'name': 'Южная грядка', 'area': 1.0, 'crop': 'морковь', 'season': 'лето'},
        {'name': 'Западная грядка', 'area': 0.8, 'crop': 'огурцы', 'season': 'весна'},
        {'name': 'Восточная грядка', 'area': 1.2, 'crop': 'картофель', 'season': 'весна'},
    ]

    matches = search_bed('грядка картофель весна - картофель', beds)
    for bed in matches:
        print(bed['name'], bed['crop'], bed['season'])
