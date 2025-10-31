def get_second_largest(arr):
    largest = float('-inf')
    second_largest = float('-inf')
    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif num < largest and num > second_largest:
            second_largest = num
    return second_largest

if __name__ == "__main__":
    arr = [12, 35, 1, 10, 34, 1]
    print(get_second_largest(arr))
