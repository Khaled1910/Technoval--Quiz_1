def word_freq(s):
    words = s.split()
    freq ={}
    for i in words:
        freq[i]= freq.get(i,0) + 1
    return freq

sentence = input("Enter a sentence: ")
print(word_freq(sentence))