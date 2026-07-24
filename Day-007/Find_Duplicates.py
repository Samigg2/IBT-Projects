def find_duplicates(lst):
    seen = set()
    duplicates = set()

    for num in lst:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)


# Examples
print(find_duplicates([1, 2, 3, 2, 4, 3, 5]))
print(find_duplicates([1, 2, 3]))
print(find_duplicates([5, 5, 5]))
