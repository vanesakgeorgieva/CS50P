user_input = input("Input: ")
omitted_vowels = ""
vowels = ["a", "e", "i", "o", "u"]

for letter in user_input:
    if letter.lower() not in vowels:
        omitted_vowels += letter

print(omitted_vowels)