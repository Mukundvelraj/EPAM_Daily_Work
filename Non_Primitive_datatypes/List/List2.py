"""Given a list of words, create a new list containing only palindromes.
"""

def palindrome(sentences):
    new_list = []
    for sentence in sentences:
        if sentence == sentence[::-1]:
            new_list.append(sentence)
    print(f"The new list  ={new_list}")

#words_list = ["madam", "python", "level", "hello", "racecar"]
words = "madam python level hello racecar"
words_list = words.split()
palindrome(words_list)
        

