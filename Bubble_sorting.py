n = int(input('Enter the number of elements: '))

arr = list(map(int, input('Enter the elements: ').split()))

count = 0

for i in range(n):
  for j in range(0, n-i-1):
    if arr[j] > arr[j+1]:
      temp = arr[j]
      arr[j] = arr[j+1]
      arr[j+1] = temp

      count += 1

print("Sorted array: ", arr)
print("Number of swap counts : ", count)
