user_word=input("Enter a word:")
result=""
for char in user_word:
    if not result or char !=result[-1]:
        result +=char
print("filtred word is:",result)