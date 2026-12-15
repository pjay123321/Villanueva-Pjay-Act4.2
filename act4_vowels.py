sentence = input("Sentence: ")
vowel_count = 0

for character in sentence:
    if character in "aeiouAEIOU":
        vowel_count += 1

print(f"Vowels: {vowel_count}")
