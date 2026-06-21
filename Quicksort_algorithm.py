def quick_sort(array):
    if array == []:
        return array
    pivot = array[0]
    less = []
    equal = []
    more = []
    for el in array:
        if el < pivot:
            less.append(el)
        elif el == pivot:
            equal.append(el)
        elif el > pivot:
            more.append(el)
    sorted_ar = quick_sort(less) + equal + quick_sort(more)
    quick_sort(less)
    quick_sort(more)
    return sorted_ar
array = [6, 3, 8, 2, 6, 1]