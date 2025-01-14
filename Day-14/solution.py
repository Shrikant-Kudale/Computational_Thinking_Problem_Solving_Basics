"""Day 14: Bubble, selection and insertion sort."""


def bubble_sort(values):
    """Largest items bubble to the end. Stops early if sorted."""
    a = list(values)                 # do not modify the caller's list
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break
    return a


def selection_sort(values):
    """Place the smallest remaining item at position i."""
    a = list(values)
    for i in range(len(a)):
        smallest = i
        for j in range(i + 1, len(a)):
            if a[j] < a[smallest]:
                smallest = j
        a[i], a[smallest] = a[smallest], a[i]
    return a


def insertion_sort(values):
    """Grow a sorted prefix, like arranging playing cards."""
    a = list(values)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]          # shift right
            j -= 1
        a[j + 1] = key
    return a


if __name__ == "__main__":
    sample = [29, 10, 14, 37, 13]
    for sorter in (bubble_sort, selection_sort, insertion_sort):
        print(sorter.__name__, sorter(sample))
    # Each prints: [10, 13, 14, 29, 37]
    print("original:", sample)   # unchanged
