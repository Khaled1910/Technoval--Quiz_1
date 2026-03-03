def check_repeating_char(w):
    freq ={}
    for i in w:
        freq[i]= freq.get(i,0)+1
    for x in range(len(w)):
        if freq[w[x]] == 1:
            return x      
    return -1    
word = input("Enter a word: ")
print(check_repeating_char(word))
