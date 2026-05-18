def palindrome_checker(s):
    
    if s == s[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")
text = input("Enter a word: ")
palindrome_checker(text)