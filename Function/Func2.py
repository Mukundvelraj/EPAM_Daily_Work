"""Create a function that accepts a string and returns the longest word and its length."""
def longest_word(word):
    result = ""
    long_word = 0
    count = 0
    max_length = 0

    for char in word + " ":
        if char != " ":
            result += char
            count += 1
        else:
            if count > max_length:
                max_length = count
                long_word = result
            result = "" 
            count = 0
    return long_word,max_length

text = "Python is a powerful programming language"
sentence, length = longest_word(text)
print("Longest word:", sentence)
print("Length:", length)


             

