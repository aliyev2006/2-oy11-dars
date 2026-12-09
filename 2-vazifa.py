nums = (12,7,24,9,15,30,4,18)

new_nums = ()
for num in nums:
    if num>10 :
        new_nums = new_nums + (num,)

print(new_nums)