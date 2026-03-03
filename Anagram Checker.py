def are_anagrams(s1,s2):
    word_1="".join(sorted(s1.replace(" ","").lower()))
    word_2="".join(sorted(s2.replace(" ","").lower()))
    if word_1 == word_2:
        return "they are anagrams"
    else:
        return "They are not anagrams"



first_word=input("Enter the first word: ")
second_word=input("Enter the second word: ")
print(are_anagrams(first_word,second_word))