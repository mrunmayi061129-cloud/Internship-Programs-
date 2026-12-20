n = int(input("Enter the number of elements: "))
arr = []


arr = list(map(int, input("enter the elements in sorted order: ").split()))

key = int(input('Enter the element to search= '))

def binary_search(arr, key):
    first = 0
    last =  len(arr) - 1
    while first <= last:
        mid = (first+ last)// 2 
        if arr[mid] == key:
            return mid
        elif key > arr[mid]:
            first = mid + 1
        else:
            last = mid -1 

    return None 

def verify(index):
    if index is not None:
        print("Target found at index:", index)
    else:
        print("Target not found")

result = binary_search(arr, key)
verify(result)
