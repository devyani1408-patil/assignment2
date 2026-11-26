1
# Problem:
# Write a function is_even(n) that returns "Even"
# if the number is even, otherwise "Odd".

def is_even(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(is_even(10))
print(is_even(7))
print(is_even(0))
print(is_even(-4))

# Output:
# Even
# Odd
# Even
# Even


2
# Problem:
# Write a function largest(a, b) that returns the larger number.

def largest(a, b):
    if a > b:
        return a
    else:
        return b

print(largest(10, 20))
print(largest(50, 30))
print(largest(15, 15))
print(largest(-5, -2))

# Output:
# 20
# 50
# 15
# -2


3
# Problem:
# Write a function print_numbers(n) that prints numbers
# from 1 to n using a loop.

def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

print_numbers(5)

# Output:
# 1
# 2
# 3
# 4
# 5



4
# Problem:
# Write a function sum_n(n) that returns the sum
# of numbers from 1 to n.

def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total

print(sum_n(5))
print(sum_n(10))
print(sum_n(1))

# Output:
# 15
# 55
# 1



5
# Problem:
# Write a function table(n) that prints the multiplication
# table of n from 1 to 10.

def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

table(2)
table(5)

# Output:
# 2 x 1 = 2
# 2 x 2 = 4
# 2 x 3 = 6
# 2 x 4 = 8
# 2 x 5 = 10
# 2 x 6 = 12
# 2 x 7 = 14
# 2 x 8 = 16
# 2 x 9 = 18
# 2 x 10 = 20
# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15
# 5 x 4 = 20
# 5 x 5 = 25
# 5 x 6 = 30
# 5 x 7 = 35
# 5 x 8 = 40
# 5 x 9 = 45
# 5 x 10 = 50



6
# Problem:
# Write a function that takes a list and returns
# how many even numbers it contains.
# Example: count_even([1, 2, 3, 4, 6])

def count_even(arr):
    count = 0
    for i in arr:
        if i % 2 == 0:
            count = count + 1
    return count

print(count_even([1, 2, 3, 4, 6]))
print(count_even([1, 3, 5, 7]))
print(count_even([2, 4, 6, 8]))
print(count_even([]))

# Output:
# 3
# 0
# 4
# 0


7
# Problem:
# Without using max(), write a function that returns
# the largest number in a list.

def find_max(arr):
    largest = arr[0]
    for i in arr:
        if i > largest:
            largest = i
    return largest

print(find_max([10, 20, 5, 40, 30]))
print(find_max([1, 2, 3, 4]))
print(find_max([-5, -2, -10]))
print(find_max([7]))

# Output:
# 40
# 4
# -2
# 7



11
# Problem:
# Write a function that prints numbers from 1 to 100.
# If divisible by 3, print "Fizz".
# If divisible by 5, print "Buzz".
# If divisible by both, print "FizzBuzz".

def fizzbuzz():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz()

# Output:
# 1
# 2
# Fizz
# 4
# Buzz
# Fizz
# 7
# 8
# Fizz
# Buzz
# 11
# Fizz
# 13
# 14
# FizzBuzz
# 16
# 17
# Fizz
# 19
# Buzz
# ... (continues up to 100)



12
# Problem:
# Write a function that returns True if a string
# is a palindrome.

def palindrome(s):
    if s == s[::-1]:
        return True
    else:
        return False

print(palindrome("madam"))
print(palindrome("hello"))
print(palindrome("level"))
print(palindrome("12321"))
print(palindrome("python"))

# Output:
# True
# False
# True
# True
# False



13
# Problem:
# Write a function that counts the vowels in a string.

def count_vowels(s):
    count = 0
    for i in s:
        if i.lower() in "aeiou":
            count = count + 1
    return count

print(count_vowels("hello world"))
print(count_vowels("education"))
print(count_vowels("python"))
print(count_vowels("AEIOU"))
print(count_vowels("xyz"))

# Output:
# 3
# 5
# 1
# 5
# 0



14# Problem:
# Write a function that returns the second largest
# number in a list without using sort().

def second_largest(arr):
    largest = arr[0]
    second = None

    for i in arr:
        if i > largest:
            second = largest
            largest = i
        elif i != largest and (second is None or i > second):
            second = i

    return second

print(second_largest([10, 20, 30, 40, 50]))
print(second_largest([5, 5, 4, 3]))
print(second_largest([10, 10, 20, 20, 30]))
print(second_largest([-5, -2, -10]))

# Output:
# 40
# 4
# 20
# -5



15
# Problem:
# Generate a random number between 1 and 10.
# Keep asking the user to guess until they get it right.
# Use a loop, conditionals, and functions.

import random

def guessing_game():
    number = random.randint(1, 10)

    while True:
        guess = int(input("Guess a number (1-10): "))

        if guess == number:
            print("Correct Guess!")
            break
        else:
            print("Wrong Guess! Try Again.")

guessing_game()

# Sample Output 1:
# Guess a number (1-10): 5
# Wrong Guess! Try Again.
# Guess a number (1-10): 7
# Correct Guess!

# Sample Output 2:
# Guess a number (1-10): 3
# Correct Guess!



16
# Problem:
# Write a function grade(marks) that:
# Returns "A" for marks >= 90
# Returns "B" for marks >= 80
# Returns "C" for marks >= 70
# Returns "D" for marks >= 60
# Otherwise returns "F"

def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

print(grade(95))
print(grade(85))
print(grade(75))
print(grade(65))
print(grade(40))
print(grade(90))
print(grade(80))
print(grade(70))
print(grade(60))

# Output:
# A
# B
# C
# D
# F
# A
# B
# C
# D
