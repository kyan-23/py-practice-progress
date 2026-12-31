def count_occurrences(word, character):
    count = 0
    for letter in word:
        if letter == character:
            count += 1
        
    return count