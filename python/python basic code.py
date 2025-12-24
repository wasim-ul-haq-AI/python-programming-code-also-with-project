# 1. Hello World
print("Hello, World!")



# 2. Add two numbers
a = 5
b = 3
print(a + b)



# 3. Input and output
name = input("Enter your name: ")
print("Hello", name)



# 4. Even or Odd
n = int(input("Enter number: "))
print("Even" if n % 2 == 0 else "Odd")



# 5. Largest of two numbers
a, b = 10, 20
print(max(a, b))



# 6. Largest of three numbers
a, b, c = 10, 25, 15
print(max(a, b, c))



# 7. Simple interest
p, r, t = 1000, 5, 2
si = (p * r * t) / 100
print(si)



# 8. Area of circle
r = 5
print(3.14 * r * r)



# 9. Swap two variables
a, b = 3, 4
a, b = b, a
print(a, b)



# 10. Check positive or negative
n = int(input())
print("Positive" if n > 0 else "Negative")



# 11. Sum of first n numbers
n = 5
print(n * (n + 1) // 2)



# 12. Factorial
n = 5
fact = 1
for i in range(1, n+1):
    fact *= i
print(fact)



# 13. Fibonacci series
n = 10
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()



# 14. Reverse a number
n = 123
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print(rev)



# 15. Palindrome number
n = 121
temp = n
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print(temp == rev)



# 16. Prime number
n = 7
flag = True
for i in range(2, n):
    if n % i == 0:
        flag = False
print(flag)



# 17. Count digits
n = 12345
count = 0
while n > 0:
    count += 1
    n //= 10
print(count)



# 18. Sum of digits
n = 123
s = 0
while n > 0:
    s += n % 10
    n //= 10
print(s)



# 19. Multiplication table
n = 5
for i in range(1, 11):
    print(n, "x", i, "=", n*i)



# 20. Print pattern
for i in range(1, 6):
    print("*" * i)



# 21. List sum
lst = [1, 2, 3, 4]
print(sum(lst))



# 22. Find max in list
lst = [10, 5, 20]
print(max(lst))



# 23. Find min in list
lst = [10, 5, 20]
print(min(lst))



# 24. Count elements
lst = [1, 2, 2, 3]
print(lst.count(2))



# 25. Reverse list
lst = [1, 2, 3]
lst.reverse()
print(lst)



# 26. Sort list
lst = [4, 1, 3]
lst.sort()
print(lst)



# 27. Remove duplicates
lst = [1, 2, 2, 3]
print(list(set(lst)))



# 28. String length
s = "Python"
print(len(s))



# 29. Reverse string
s = "Python"
print(s[::-1])



# 30. Count vowels
s = "education"
count = 0
for ch in s:
    if ch in "aeiou":
        count += 1
print(count)



# 31. Check palindrome string
s = "madam"
print(s == s[::-1])



# 32. String to uppercase
s = "python"
print(s.upper())



# 33. Replace word
s = "I love Java"
print(s.replace("Java", "Python"))



# 34. Dictionary example
d = {"a": 1, "b": 2}
print(d["a"])



# 35. Add item to dictionary
d = {}
d["x"] = 10
print(d)



# 36. Loop dictionary
d = {"a":1, "b":2}
for k, v in d.items():
    print(k, v)



# 37. Set example
s = {1, 2, 3}
s.add(4)
print(s)



# 38. Tuple example
t = (1, 2, 3)
print(t[0])



# 39. Check number in list
lst = [1, 2, 3]
print(2 in lst)



# 40. Lambda function
square = lambda x: x * x
print(square(5))



# 41. Map function
lst = [1, 2, 3]
print(list(map(lambda x: x*2, lst)))



# 42. Filter function
lst = [1, 2, 3, 4]
print(list(filter(lambda x: x%2==0, lst)))



# 43. Reduce function
from functools import reduce
lst = [1, 2, 3, 4]
print(reduce(lambda a,b: a+b, lst))



# 44. File write
f = open("test.txt", "w")
f.write("Hello File")
f.close()



# 45. File read
f = open("test.txt", "r")
print(f.read())
f.close()



# 46. Exception handling
try:
    print(10/0)
except:
    print("Error")



# 47. Random number
import random
print(random.randint(1, 10))



# 48. Date and time
import datetime
print(datetime.datetime.now())



# 49. Check leap year
year = 2024
print(year % 4 == 0 and year % 100 != 0 or year % 400 == 0)



# 50. Simple calculator
a, b = 10, 5
print(a+b, a-b, a*b, a/b)
