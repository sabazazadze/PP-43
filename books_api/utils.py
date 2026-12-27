def paginate(items: list, page: int, size: int) -> list:
    if page < 1 or size < 1:
        raise ValueError("page და size უნდა იყოს 1 ან მეტი")
    start = (page - 1) * size
    return items[start:start + size]


def count_pages(total: int, size: int) -> int:
    if total < 0 or size < 1:
        raise ValueError("total უნდა იყოს >= 0, size კი >= 1")
    return (total + size - 1) // size
