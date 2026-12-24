numbers = [42, 7, 19, 85, 3, 64, 28, 91, 14, 53, 36, 70]

def insertion_sort(list):
    n = len(list)
    for i in range(1, n):
        key = list[i]
        j = i - 1
        while j >= 0 and list[j] > key:
            list[j + 1] = list[j]
            j = j - 1

        list[j + 1] = key

insertion_sort(numbers)
print(numbers)



def binary_search(list,num):
    length = len(list)
    left = 0
    right = length - 1
    

    while left <= right:
        mid = (left + right) // 2
        if list[mid] ==num :
            return num,mid 
        if list[mid] < num:
            left = mid + 1
        else:
            right = mid - 1
    return None , mid

print(binary_search(numbers,76))

TABLES = {
    "nội thành": ([500, 1000, 2000, 5000], [22000, 27000, 33000, 45000, 60000]),
    "ngoại thành": ([500, 1000, 3000], [30000, 35000, 42000, 65000]),
    "liên tỉnh": ([500, 1000, 2000, 3000, 5000], [32000, 37000, 45000, 52000, 68000, 90000]),
}


zone = "nội thành"
litmits,fees = TABLES[zone]
print(litmits, fees)