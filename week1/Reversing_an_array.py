n = int(input('Enter the numbers of elements: '))
arr =[]
arr = list(map(int, input('Enter elements in the array: ').split()))

first = 0
last = len(arr)-1

while first < last:
  temp = arr[first]
  arr[first] = arr[last]
  arr[last] = temp

  first = first + 1
  last =  last - 1

print("Reversed array: ",arr)
