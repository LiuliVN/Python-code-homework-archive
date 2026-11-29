nums = [1,2,2,4]
dup = 0
missing = 0
for i in range(len(nums)):
    count = 0
    for j in nums:
        if j == i:
            count += 1 
        if count == 2:
            dup = i
        elif count == 0:
            missing = i 
print(dup,missing)