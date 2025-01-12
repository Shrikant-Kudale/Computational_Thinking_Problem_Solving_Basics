"""Day 12: Transpose, spiral walk and rotation."""


def transpose(matrix):
    """Rows become columns."""
    return [list(column) for column in zip(*matrix)]


def spiral(matrix):
    """Read a matrix clockwise from the outer layer inward."""
    if not matrix or not matrix[0]:
        return []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result = []
    while top <= bottom and left <= right:
        for c in range(left, right + 1):          # top row
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):          # right column
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:                         # bottom row
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:                         # left column
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
    return result


def rotate_clockwise(matrix):
    """Reverse the row order, then transpose."""
    return transpose(matrix[::-1])


if __name__ == "__main__":
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(transpose(grid))         # [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    print(spiral(grid))            # [1, 2, 3, 6, 9, 8, 7, 4, 5]
    print(rotate_clockwise(grid))  # [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    print(spiral([[1, 2, 3, 4]]))  # [1, 2, 3, 4]
