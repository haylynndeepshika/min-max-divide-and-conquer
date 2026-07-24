import random

# Global counter for Divide & Conquer comparisons
comparison_count = 0


def min_max_dc(arr, low, high):
    global comparison_count

    # Base case: one element
    if low == high:
        return arr[low], arr[low]

    # Base case: two elements
    if high == low + 1:
        comparison_count += 1
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide
    mid = (low + high) // 2

    left_min, left_max = min_max_dc(arr, low, mid)
    right_min, right_max = min_max_dc(arr, mid + 1, high)

    # Conquer
    comparison_count += 1
    overall_min = left_min if left_min < right_min else right_min

    comparison_count += 1
    overall_max = left_max if left_max > right_max else right_max

    return overall_min, overall_max


def min_max_naive(arr):
    mn = arr[0]
    mx = arr[0]
    comparisons = 0

    for x in arr[1:]:
        comparisons += 1
        if x < mn:
            mn = x

        comparisons += 1
        if x > mx:
            mx = x

    return mn, mx, comparisons


# ---------------- Small Example ----------------

arr = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]

comparison_count = 0

mn, mx = min_max_dc(arr, 0, len(arr) - 1)

dc_comps = comparison_count

_, _, naive_comps = min_max_naive(arr)

print("Array:", arr)
print(f"Min: {mn}, Max: {mx}")
print(f"D&C Comparisons: {dc_comps}")
print(f"Naive Comparisons: {naive_comps}")

# ---------------- Performance Analysis ----------------

print()
print(f"{'Size':>8} {'DC Comps':>12} {'Naive Comps':>14} {'Formula 3n/2-2':>18}")
print("-" * 60)

for size in [10, 100, 1000, 10000]:

    arr = list(range(size))
    random.shuffle(arr)

    comparison_count = 0

    min_max_dc(arr, 0, len(arr) - 1)

    dc = comparison_count

    _, _, naive = min_max_naive(arr)

    formula = (3 * size // 2) - 2

    print(f"{size:>8} {dc:>12} {naive:>14} {formula:>18}")