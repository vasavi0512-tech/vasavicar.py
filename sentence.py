sentence = input("Enter a sentence: ")
words = sentence.split()
print("Word count:", len(words))
count = 0
for i in sentence:
    if i != " ":
        count += 1
print("Character count:", count)
vowels = 0
for i in sentence:
    if i in "aeiouAEIOU":
        vowels += 1
print("Vowel count:", vowels)
print("Reversed string:", sentence[::-1])