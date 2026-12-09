nums = ()
for i in range(1, 7):
    num = int(input(f"{i}-sonni kiriting" ))
    nums += (num,)

s=0
for num in nums:
    if num % 2 == 0:
        s += num

print(nums)
print(s)