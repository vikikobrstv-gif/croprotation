# === Stage 10: Текстовый поиск ===
# Project: CropRotation
def find_by_name(beds, query):
    """Поиск грядок по текстовому полю «название» без учёта регистра.

    Возвращает список грядок, чьё название содержит запрос (в нижнем
    регистре). Для вывода каждый результат дополняется маркером
    подсветки: символы, совпадающие с запросом, заключаются в квадратные
    скобки.

    Параметры
    ---------
    beds : list
        Список объектов, у которых доступны атрибуты name и text для
        подсветки совпадений.
    query : str
        Строка-запрос, ищемая в названиях без учёта регистра.

    Возвращает
    ---------
    list
        Подсвеченные строки вида '{название}{подсветка} ({text})'.
    """
    if query is None:
        query = ""
    query = query.strip().lower()
    if not query:
        return []

    results = []
    for bed in beds:
        name = getattr(bed, "name", "") or ""
        if query not in name.lower():
            continue
        results.append(highlight(bed, query))
    return results


def highlight(bed, query):
    """Формирует строку вывода с подсветкой совпадений в названии.

    Совпадающие символы в названии грядки (без учёта регистра)
    заключаются в квадратные скобки, чтобы визуально выделить их в
    строке вывода.

    Параметры
    ---------
    bed : object
        Грядка с атрибутами name и text.
    query : str
        Строка-запрос для подсветки.

    Возвращает
    ---------
    str
        Строка вида '{название} ({text})' с выделенными совпадениями.
    """
    name = str(getattr(bed, "name", "") or "")
    text = str(getattr(bed, "text", "") or "")
    matched = highlight_text(name, query)
    return f"{matched} ({text})"


def highlight_text(text, query):
    """Подсвечивает в строке все вхождения запроса.

    Каждый символ строки проверяется на совпадение с запросом (без
    учёта регистра). Совпадающие символы оборачиваются в квадратные
    скобки, остальные остаются без изменений.

    Параметры
    ---------
    text : str
        Исходная строка для обработки.
    query : str
        Строка-запрос, ищемая в тексте без учёта регистра.

    Возвращает
    ---------
    str
        Строка с выделенными совпадениями.
    """
    if not query:
        return text
    lower = text.lower()
    low_query = query.lower()
    result = []
    i = 0
    while i < len(text):
        if lower[i : i + len(low_query)] == low_query:
            result.append("[" + text[i : i + len(low_query)] + "]")
            i += len(low_query)
