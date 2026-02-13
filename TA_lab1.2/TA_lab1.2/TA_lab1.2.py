# Лінійний пошук
def linear_search(arr, target):
    k = 0
    for x in arr:
        k += 1
        print(f"Спроба {k}: перевіряємо {x}")
        if x == target:
            print(f"Знайдено, кроків: {k}")
            return True
    print("Не знайдено")
    return False

# Двійковий пошук
def binary_search(arr, target):
    k = 0
    low = 0
    high = len(arr) - 1
    while low <= high:
        k += 1
        mid = (low + high) // 2
        print(f"Спроба {k}: дивлюсь на {arr[mid]}")
        if arr[mid] == target:
            print(f"Знайдено, кроків: {k}")
            return True
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    print("Не знайдено")
    return False

# Сортування бульбашкою
def bubble_sort(arr):
    n = len(arr)
    k = 0
    for i in range(n):
        for j in range(n - 1 - i):
            k += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
            print(f"Дія {k}: {arr}")
    return arr

#Сортування вставками
def insertion_sort(arr):
    n = len(arr)
    k = 0  
    for i in range(1, n):
        k += 1  
        key = arr[i]
        j = i - 1
        
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            
        arr[j + 1] = key
        print(f"Дія {k}: {arr}")
    return arr

#Приклад використання
nums = [64, 25, 12, 22, 11]
target = 100

#Сортуємо
bubble_res = bubble_sort(nums.copy())
print("Результат сортування бульбашкою:", bubble_res)

select_res = insertion_sort(nums.copy())
print("Результат сортування вставками:", select_res)

#Шукаємо
linear_search(nums, target)
binary_search(bubble_res, target)
