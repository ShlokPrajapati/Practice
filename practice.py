def is_palindrome(s: str) -> bool:
    ns= "".join(i.lower() for i in s if i.isalnum())
    pal=ns[::-1]
    print(ns, pal)
    return ns == pal

print(is_palindrome("hello"))
print(is_palindrome("ababa"))
