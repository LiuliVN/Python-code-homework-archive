def binary_search(List,TargetVal):
  left = 0
  right = len(List)-1
  while left < right:
    mid = (left+right) // 2
    if List[mid] == TargetVal:
      return mid
    if List[mid] < left:
      left -= 1
    else:
      right +=1

mylist = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
x = 11

result = binary_search(mylist, x)

if result != -1:
  print("Found at index", result)
else:
  print("Not found")
