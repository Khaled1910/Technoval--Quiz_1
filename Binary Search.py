def binary_search(s,t):
    sorted_list = sorted(s)
    left = 0
    right = len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == t:
            return mid
        elif sorted_list[mid] < t:
            left = mid + 1
        else:
            right = mid - 1

unsorted_list = [2,10,5,3,1,9]
target = 9
print(binary_search(unsorted_list,target))