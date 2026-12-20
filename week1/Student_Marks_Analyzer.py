n = int(input("Enter number of subjects: "))
arr = []

arr = list(map(int, input('Enter the marks of each subject: ').split()))

def merge_sort(arr):
  if len(arr) > 1:
    med = len(arr)//2

    left = arr[:med]
    right = arr[med:]

    merge_sort(left)
    merge_sort(right)

    i = 0
    j = 0
    k = 0

    while i < len(left) and j < len(right):
      if left[i] < right[j]:
        arr[k] = left[i]
        i += 1
      else :
        arr[k] = right[j]  
        j += 1
      k += 1

    while i < len(left):
      arr[k] = left [i]
      i += 1
      k += 1

    while j < len(right):
      arr[k] = right[j]
      j += 1
      k += 1
      
merge_sort(arr)

print("Sorted marks: ", arr)

print("Top three marks: ")
total = 0
for i in range(len(arr)-3, len(arr)):
  print(arr[i])
  total += arr[i]

average = (total)/3
print("Average: ",average)
  
  
  
  






        
