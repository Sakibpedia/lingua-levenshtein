def distance(left: str, right: str) -> int:
    """Return the Levenshtein edit distance between two strings."""
    previous = list(range(len(right) + 1))
    for i, left_char in enumerate(left, start=1):
        current = [i]
        for j, right_char in enumerate(right, start=1):
            cost = 0 if left_char == right_char else 1
            current.append(min(previous[j] + 1, current[j - 1] + 1,
                               previous[j - 1] + cost))
        previous = current
    return previous[-1]


def similarity(left: str, right: str) -> float:
    """Return a normalized similarity in the range 0..1."""
    longest = max(len(left), len(right))
    if longest == 0:
        return 1.0
    return round(1.0 - distance(left, right) / longest, 4)


def operations(left: str, right: str) -> list[tuple[str, str, str]]:
    """Return the minimal edit script as (operation, left_char, right_char)."""
    rows = len(left) + 1
    columns = len(right) + 1
    matrix = [[0] * columns for _ in range(rows)]
    for i in range(rows):
        matrix[i][0] = i
    for j in range(columns):
        matrix[0][j] = j
    for i in range(1, rows):
        for j in range(1, columns):
            cost = 0 if left[i - 1] == right[j - 1] else 1
            matrix[i][j] = min(matrix[i - 1][j] + 1, matrix[i][j - 1] + 1,
                               matrix[i - 1][j - 1] + cost)
    result: list[tuple[str, str, str]] = []
    i, j = len(left), len(right)
    while i > 0 or j > 0:
        if i and j and matrix[i][j] == matrix[i - 1][j - 1] + (0 if left[i - 1] == right[j - 1] else 1):
            operation = "match" if left[i - 1] == right[j - 1] else "replace"
            result.append((operation, left[i - 1], right[j - 1]))
            i -= 1
            j -= 1
        elif i and matrix[i][j] == matrix[i - 1][j] + 1:
            result.append(("delete", left[i - 1], ""))
            i -= 1
        else:
            result.append(("insert", "", right[j - 1]))
            j -= 1
    return list(reversed(result))
