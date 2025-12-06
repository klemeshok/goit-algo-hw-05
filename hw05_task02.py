# Лемешок Костянтин. Домашнє завдання 5 курсу "Алгоритми та структури даних"

# Завдання 2

# Реалізуйте двійковий пошук для відсортованого масиву з дробовими числами. Написана функція для двійкового пошуку повинна повертати кортеж, де першим елементом є кількість ітерацій, потрібних для знаходження елемента. Другим елементом має бути "верхня межа" — це найменший елемент, який є більшим або рівним заданому значенню.

# Критерії прийняття:
# Виконання коду повертає кортеж, де першим елементом є кількість ітерацій, потрібних для знаходження елемента. Другим елементом є "верхня межа" (найменший елемент, який є більшим або рівним заданому значенню).


def binary_search_upper_bound(arr, target):
    """
    Performs binary search on a sorted array of floating point numbers.
    Returns a tuple: (iterations, upper_bound).
    upper_bound is the smallest element >= target.
    """
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2

        if arr[mid] < target:
            low = mid + 1
        else:
            upper_bound = arr[mid]
            high = mid - 1

    return (iterations, upper_bound)

if __name__ == "__main__":
    # Sorted array of fractional numbers
    data = [0.5, 1.2, 2.4, 3.8, 4.2, 5.6, 7.1, 8.9, 10.5]
    
    # Test cases
    test_targets = [
        3.8,   # Exact match
        4.0,   # Not in array, should return 4.2
        0.1,   # Smaller than all, should return 0.5
        11.0,  # Larger than all, should return None
        7.1    # Exact match later in array
    ]

    print(f"Sorted Array: {data}")
    print("-" * 50)
    print(f"{'Target':<10} | {'Iterations':<10} | {'Upper Bound':<10}")
    print("-" * 50)

    for target in test_targets:
        iterations, bound = binary_search_upper_bound(data, target)
        print(f"{target:<10} | {iterations:<10} | {bound}")