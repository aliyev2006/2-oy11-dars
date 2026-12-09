words = ('kitob' , 'maktab' , 'dasturlas' , 'kompuyuter')

unli_harflar = []
for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            unli_harflar.append(letter)

print(unli_harflar)