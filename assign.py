# 1. Add Two Numbers
def add(a,b):
    return a+b
print("1.",add(10,20))

# 2. Square of a Number
def square(n):
    return n*n
print("2.",square(6))

# 3. Even or Odd
def even_odd(n):
    return "Even" if n%2==0 else "Odd"
print("3.",even_odd(15))

# 4. Maximum of Two Numbers
def maximum(a,b):
    return a if a>b else b
print("4.",maximum(25,40))

# 5. Factorial
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
print("5.",factorial(5))

# 6. Prime Number
def prime(n):
    if n<2:
        return "Not Prime"
    for i in range(2,n):
        if n%i==0:
            return "Not Prime"
    return "Prime"
print("6.",prime(17))

# 7. Reverse a String
def reverse(s):
    return s[::-1]
print("7.",reverse("Python"))

# 8. Count Vowels
def vowels(s):
    count=0
    for ch in s.lower():
        if ch in "aeiou":
            count+=1
    return count
print("8.",vowels("Hello"))

# 9. Sum of List Elements
def list_sum(lst):
    return sum(lst)
print("9.",list_sum([10,20,30,40]))

# 10. Palindrome
def palindrome(s):
    return "Palindrome" if s==s[::-1] else "Not Palindrome"
print("10.",palindrome("madam"))