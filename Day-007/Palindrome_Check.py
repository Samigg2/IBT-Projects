def is_palindrome(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]


# Examples
print(is_palindrome("racecar"))
print(is_palindrome("A man a plan a canal Panama"))
print(is_palindrome("hello"))
