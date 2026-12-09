nums = (14, 7, 22, 9, 31, 16, 5, 40, 11)    
count_juft = 0
count_toq = 0
juft = 0
toq = 0

for num in nums:
    if num % 2 == 0:
        count_juft += 1
        juft += num
    else:
        count_toq += 1
        toq += num

print("Juft sonlr soni: " , count_juft)
print("Toq sonlr soni: " , count_toq)
print("juft sonlar yigindisi:" , juft)
print("toq sonlar yigindisi:" , toq)
