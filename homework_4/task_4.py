def merge_lists(first, second, reverse=False):
    merged = []
    i = 0
    j = 0

    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            merged.append(first[i])
            i += 1
        else:
            merged.append(second[j])
            j += 1

    merged.extend(first[i:])
    merged.extend(second[j:])

    if reverse:
        merged.reverse()

    return merged


if __name__ == "__main__":
    first = [1, 3, 10]
    second = [0, 4, 7, 9]
    print(merge_lists(first, second))
    print(merge_lists(first, second, reverse=True))
