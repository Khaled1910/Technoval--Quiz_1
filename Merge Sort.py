def list_split(s):
    if len(s) <= 1:
        return s
    mid = len(s) // 2
    left = s[:mid]
    right = s[mid:]
    sorted_left=list_split(left)
    sorted_right=list_split(right)
    return merge_sort(sorted_left,sorted_right)


def merge_sort(left,right):
    i=j=0
    result = []
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i +=1
        else:
            result.append(right[j])
            j +=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


l = [10,8,2,5,3]
print(list_split(l))