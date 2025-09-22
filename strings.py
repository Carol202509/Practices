if __name__ == "__main__":
 
 
 # String
 # The in operator
    word = input("Enter a word: ")   
    def in_both(word1, word2):
        for letter in word1:
            if letter in word2:
                print(letter)

in_both("apples", "banana")


# String comparisons
word = input("Enter a word: ")
if word < "banana":
    print("Your word, " + word + ", comes before banana.")
elif word > "banana":
    print("Your word, " + word + ", comes after banana.")
else:
    print("All right, banana.")
    
    
 
 # Reversed words   
word1 = input("Enter a word: ")
word2 = input("Enter another word: ")

def is_reversed(word1, word2):
    if len(word1) != len(word2):
        return False
    
    i = 0
    j = len(word2) - 1
    
    while i < len(word1):
        if word1[i] != word2[j]:
            return False
        i = i + 1
        j = j - 1
        
    return True

print(is_reversed(word1, word2))



# lists []
# Elements/ items can be of any type

# Lists are mutable
numbers = [1,35,67,23]
numbers[2] = 25
print(numbers)